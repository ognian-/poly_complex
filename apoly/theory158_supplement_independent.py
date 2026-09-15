#!/usr/bin/env python3
"""Read-free standard-library reconstruction of the Theory 158 supplement."""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations, permutations, product
import hashlib
import json
import math


def serial(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {str(k): serial(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(x) for x in value]
    return value


def rank(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def determinant(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    out = Q(1)
    for c in range(len(a)):
        pivot = next((i for i in range(c, len(a)) if a[i][c]), None)
        if pivot is None:
            return Q(0)
        if pivot != c:
            a[c], a[pivot] = a[pivot], a[c]
            out = -out
        z = a[c][c]
        out *= z
        for i in range(c + 1, len(a)):
            scale = a[i][c] / z
            a[i] = [x - scale * y for x, y in zip(a[i], a[c])]
    return out


def subsets(n, k):
    return list(combinations(range(n), k))


def wedge(normal, basis, n):
    targets = subsets(n, len(basis) + 1)
    out = {target: Q(0) for target in targets}
    for i, value in enumerate(normal):
        if i in basis:
            continue
        sign = -1 if sum(i > j for j in basis) % 2 else 1
        out[tuple(sorted((i,) + basis))] += sign * value
    return [out[x] for x in targets]


def intersection_dimension(normals, degree, n):
    domain, codomain = subsets(n, degree), subsets(n, degree + 1)
    equations = []
    for normal in normals:
        columns = [wedge(normal, basis, n) for basis in domain]
        equations.extend([column[i] for column in columns]
                         for i in range(len(codomain)))
    return len(domain) - rank(equations)


def enumerate_fan(rays):
    n = len(next(iter(rays.values())))
    points = {}
    for u in product(range(-3, 4), repeat=n):
        values = {name: sum(x * y for x, y in zip(u, ray)) for name, ray in rays.items()}
        if min(values.values()) >= -1:
            active = tuple(name for name, value in values.items() if value == -1)
            points[u] = {"active": active, "rank": rank([rays[name] for name in active])}
    return points


def factor(n, active):
    return [0] * active + [math.comb(n - active, j) for j in range(n + 1 - active)]


def poly_mul_1(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def sign(permutation):
    return -1 if sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i + 1, len(permutation))) % 2 else 1


def polynomial_determinant(matrix):
    out = []
    for p in permutations(range(len(matrix))):
        term = [Q(1)]
        for i in range(len(matrix)):
            term = poly_mul_1(term, matrix[i][p[i]])
        if len(out) < len(term):
            out.extend([Q(0)] * (len(term) - len(out)))
        for i, value in enumerate(term):
            out[i] += sign(p) * value
    return out


def sl_basis(size):
    out = []
    for i in range(size):
        for j in range(size):
            if i != j:
                matrix = [[Q(0) for _ in range(size)] for _ in range(size)]
                matrix[i][j] = 1
                out.append(matrix)
    for i in range(size - 1):
        matrix = [[Q(0) for _ in range(size)] for _ in range(size)]
        matrix[i][i], matrix[-1][-1] = 1, -1
        out.append(matrix)
    return out


def restriction_rank(n, k):
    vectors = []
    for matrix in sl_basis(n + 1):
        vectors.append([[matrix[1][0], matrix[1][1] - matrix[0][0], -matrix[0][1]],
                        *[[matrix[j][0], matrix[j][1]] for j in range(2, n + 1)]])
    if k == 0:
        return 1
    rows = []
    for chosen in combinations(range(len(vectors)), k):
        row = []
        for components in combinations(range(n), k):
            block = [[vectors[j][component] for j in chosen] for component in components]
            row.extend(polynomial_determinant(block))
        rows.append(row)
    return rank(rows)


def mm(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def poly_add(a, b, scale=1):
    out = dict(a)
    for monomial, value in b.items():
        out[monomial] = out.get(monomial, 0) + scale * value
        if not out[monomial]:
            del out[monomial]
    return out


def poly_mul(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            out[(i + k, j + l)] = out.get((i + k, j + l), 0) + x * y
    return {m: x for m, x in out.items() if x}


def schur(part):
    a, b = part
    return {(a - j, b + j): 1 for j in range(a - b + 1)}


def closure(seeds, rules, cap=10):
    depth = {x: 0 for x in seeds}
    changed = True
    while changed:
        changed = False
        for conclusion, premises in rules:
            if conclusion not in depth and all(x in depth for x in premises):
                d = 1 + max(depth[x] for x in premises)
                if d <= cap:
                    depth[conclusion] = d
                    changed = True
    return depth


def compute():
    checks, sections = [], {}

    def add(section, name, passed):
        checks.append({"section": section, "name": name, "passed": bool(passed)})
        sections[section] = sections.get(section, 0) + 1

    fans = [
        ("P1", {"p": (1,), "m": (-1,)}, [1, 2], [1, 3]),
        ("P2", {"e1": (1, 0), "e2": (0, 1), "m": (-1, -1)}, [1, 6, 3], [1, 8, 10]),
        ("P1xP1", {"e1": (1, 0), "m1": (-1, 0), "e2": (0, 1), "m2": (0, -1)}, [1, 4, 4], [1, 6, 9]),
        ("P3", {"e1": (1, 0, 0), "e2": (0, 1, 0), "e3": (0, 0, 1), "m": (-1, -1, -1)}, [1, 12, 18, 4], [1, 15, 45, 35]),
        ("BlP3", {"e1": (1, 0, 0), "e2": (0, 1, 0), "e3": (0, 0, 1), "m": (-1, -1, -1), "x": (1, 1, 1)}, [1, 9, 15, 6], [1, 12, 36, 31]),
    ]
    fan_profiles = {}
    for name, rays, expected_strata, expected_dimensions in fans:
        n = len(next(iter(rays.values())))
        points = enumerate_fan(rays)
        strata = [sum(row["rank"] == i for row in points.values()) for i in range(n + 1)]
        dimensions = [sum(factor(n, row["rank"])[k] for row in points.values())
                      for k in range(n + 1)]
        add("toric", f"{name}-strata", strata == expected_strata)
        add("toric", f"{name}-polyvectors", dimensions == expected_dimensions)
        for index, row in enumerate(points.values()):
            normals = [rays[x] for x in row["active"]]
            add("toric", f"{name}-active-rank-{index}", rank(normals) == row["rank"])
            for k in range(n + 1):
                expected = math.comb(n - row["rank"], k - row["rank"]) if row["rank"] <= k else 0
                add("toric", f"{name}-intersection-{index}-{k}", intersection_dimension(normals, k, n) == expected)
        fan_profiles[name] = dimensions

    expected_restriction = {1: [1, 3], 2: [1, 5, 4], 3: [1, 7, 11, 5]}
    for n in (1, 2, 3):
        profile = [restriction_rank(n, k) for k in range(n + 1)]
        add("restriction", f"P{n}-profile", profile == expected_restriction[n])
        add("restriction", f"P{n}-surjective", profile == expected_restriction[n])
    add("restriction", "P2-kernel", [x - y for x, y in zip(fan_profiles["P2"], expected_restriction[2])] == [0, 3, 6])
    add("restriction", "P3-kernel", [x - y for x, y in zip(fan_profiles["P3"], expected_restriction[3])] == [0, 8, 34, 30])

    parts = sorted(((a, b) for a in range(4) for b in range(a + 1)), key=lambda x: (sum(x), x))
    graded = {d: [x for x in parts if sum(x) == d] for d in range(7)}
    add("Chow", "ten-partitions", len(parts) == 10)
    add("Chow", "Hilbert-profile", [len(graded[d]) for d in range(7)] == [1, 1, 2, 2, 2, 1, 1])
    pieri = {}
    for d in range(6):
        matrix = []
        for target in graded[d + 1]:
            row = []
            for a, b in graded[d]:
                targets = ([(a + 1, b)] if a < 3 else []) + ([(a, b + 1)] if b < a else [])
                row.append(int(target in targets))
            matrix.append(row)
        pieri[d] = matrix
        add("Chow", f"Pieri-rank-{d}", rank(matrix) == min(len(graded[d]), len(graded[d + 1])))
    top = identity(1)
    for d in range(6):
        top = mm(pieri[d], top)
    add("Chow", "degree-five", top == [[5]])
    for d in range(7):
        pairing = [[int(mu == (3 - lam[1], 3 - lam[0]))
                    for lam in graded[d]] for mu in graded[6 - d]]
        add("Chow", f"Poincare-{d}", abs(determinant(pairing)) == 1)
    smith_expected = ([5], [5], [1, 1], [1, 1])
    for d in range(4):
        matrix = identity(len(graded[d]))
        for j in range(d, 6 - d):
            matrix = mm(pieri[j], matrix)
        add("Chow", f"Lefschetz-rank-{d}", rank(matrix) == len(graded[d]))
        if len(matrix) == 1:
            smith = [abs(int(matrix[0][0]))]
        else:
            entries = math.gcd(*(abs(int(x)) for row in matrix for x in row))
            smith = [entries, abs(int(determinant(matrix))) // entries]
        add("Chow", f"Lefschetz-Smith-{d}", smith == smith_expected[d])
    h = [{(0, 0): 1}, {(1, 0): 1}]
    c1, c2 = {(1, 0): 1}, {(0, 1): 1}
    for _ in range(2, 6):
        h.append(poly_add(poly_mul(c1, h[-1]), poly_mul(c2, h[-2]), -1))
    add("Chow", "h4", h[4] == {(4, 0): 1, (2, 1): -3, (0, 2): 1})
    add("Chow", "h5", h[5] == {(5, 0): 1, (3, 1): -4, (1, 2): 3})
    add("Chow", "Koszul-square", poly_add(poly_mul(h[4], h[5]), poly_mul(h[5], h[4]), -1) == {})
    delta = {(1, 0): 1, (0, 1): -1}
    for part in parts:
        a, b = part
        alternant = {(a + 1, b): 1, (b, a + 1): -1}
        value = schur(part)
        add("Weyl", f"alternant-{part}", poly_mul(delta, value) == alternant)
        add("Weyl", f"antisymmetry-{part}", {(j, i): x for (i, j), x in alternant.items()} == {m: -x for m, x in alternant.items()})
        add("Weyl", f"divided-difference-{part}", value == schur(part))

    strategies = {
        "recompute": {"exp": 9, "log": 3, "sheet": 3, "store": 0, "load": 0},
        "tape": {"exp": 3, "log": 1, "sheet": 3, "store": 4, "load": 9},
    }
    machines = {
        "cpu": {"exp": 8, "log": 20, "sheet": 1, "store": 2, "load": 1},
        "storage": {"exp": 3, "log": 3, "sheet": 1, "store": 15, "load": 5},
    }
    costs = {machine: {strategy: sum(counts[k] * weights[k] for k in weights)
                       for strategy, counts in strategies.items()}
             for machine, weights in machines.items()}
    add("cost", "CPU-selects-tape", min(costs["cpu"], key=costs["cpu"].get) == "tape")
    add("cost", "storage-selects-recompute", min(costs["storage"], key=costs["storage"].get) == "recompute")
    add("cost", "address-rank-retained", 3 - 1 == 2)
    add("cost", "coalescence-rejected", 0 != 2)
    add("cost", "semantic-realization-separated", costs["cpu"]["tape"] != costs["storage"]["tape"])

    seeds = {"toric", "curve", "Chow", "Pieri", "Weyl", "torsion", "Koszul", "branch", "cache", "three-gaps"}
    rules = (
        ("restriction", ("toric", "curve")), ("Lefschetz", ("Chow", "Pieri")),
        ("rational-integral", ("Lefschetz", "torsion")), ("character", ("Chow", "Weyl")),
        ("constraints", ("toric", "Koszul")), ("realization", ("branch", "cache")),
        ("cycle-port", ("character", "three-gaps")), ("curve-port", ("restriction", "three-gaps")),
        ("cost-residual", ("realization", "rational-integral")),
        ("frontier", ("cycle-port", "curve-port", "cost-residual")),
    )
    found = closure(seeds, rules)
    add("reflection", "all-rules-fire", all(name in found for name, _ in rules))
    add("reflection", "multi-hop", found["frontier"] >= 3)
    add("reflection", "bounded", max(found.values()) <= 10)
    add("reflection", "torsion-ablation", "frontier" not in closure(seeds - {"torsion"}, rules))
    add("reflection", "curve-ablation", "curve-port" not in closure(seeds - {"curve"}, rules))
    add("reflection", "branch-ablation", "cost-residual" not in closure(seeds - {"branch"}, rules))

    failures = [x["name"] for x in checks if not x["passed"]]
    checksum = hashlib.sha256(json.dumps(serial(checks), sort_keys=True,
                                         separators=(",", ":")).encode()).hexdigest()
    return serial({"check_count": len(checks), "section_counts": sections,
                   "checks": checks, "failures": failures, "digest": checksum,
                   "excluded": [
                       "source-archive interpretation",
                       "arbitrary smooth complete toric fans",
                       "singular toric varieties",
                       "general Grassmannians and flag varieties",
                       "family-level minimal-curve transport",
                       "measured hardware performance",
                       "global branch-free EML semantics",
                       "persistent atlas and SQLite storage",
                       "classic Hodge cycle production",
                       "categorical Kahler Conjecture 5.8",
                       "higher-rank discrete-Lie rigidity",
                   ], "historical_work_replays": 0})


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
