#!/usr/bin/env python3
"""Low-dimensional toric completion supplement, Works 8331--8338."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from itertools import combinations, permutations, product
import json
from math import comb

from theory158_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("supplement-charter", "Theory 158 completion-supplement charter", "The post-closure goal audit reopens only promised but uninstantiated controls: low-dimensional toric clients, an integral non-toric Chow/Weyl extension, branch-aware hardware cost, and current-root federation. The Work 8330 theorem remains valid for its stated prefix."),
    ("P1-klyachko-client", "Projective-line Klyachko client", "The anticanonical interval of P1 has active-rank strata (1,2) and polyvector dimensions (1,3); all filtration intersections agree with the active-normal formula."),
    ("P2-klyachko-client", "Projective-plane Klyachko client", "The anticanonical triangle of P2 has active-rank strata (1,6,3) and polyvector dimensions (1,8,10), with every exterior filtration intersection checked exactly."),
    ("P1xP1-klyachko-client", "Product-surface Klyachko client", "The anticanonical square of P1 times P1 has active-rank strata (1,4,4) and polyvector dimensions (1,6,9); its incidence differs from P2 despite the common surface rank."),
    ("dimension-uniform-klyachko", "Dimension-uniform Klyachko audit", "One exterior-algebra implementation reconstructs P1, P2, P1xP1, P3, and the toric point blow-up using q^i(1+q)^(n-i), preserving fan dimension and active-ray addresses."),
    ("pole-cancellation-cells", "Active-normal pole-cancellation cells", "For every enumerated weight and exterior degree, stacking wedge-with-active-normal maps gives a constraint cell whose kernel dimension is binomial(n-i,k-i). These are the finite linear pole-cancellation conditions behind the source theorem."),
    ("minimal-rational-restriction", "Minimal rational-curve restriction", "On a coordinate line in P^n, restricted infinitesimal projective vector fields and all their exterior wedges span H0 of wedge^k(O(2) plus O(1)^(n-1)) for n=1,2,3, giving profiles (1,3), (1,5,4), and (1,7,11,5)."),
    ("low-dimensional-toric-theorem", "Low-dimensional toric completion theorem", "Five smooth complete toric clients now share an exact active-normal ETP and pole-cancellation grammar, while fan incidence and minimal-curve receivers remain typed; no singular or arbitrary-fan theorem is added."),
]
ENTRIES = {8331 + i: (f"theory158-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8331 + i: f"Theory158-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory158-low-dimensional-toric-panel.json"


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


def subsets(n, k):
    return list(combinations(range(n), k))


def wedge_vector(normal, basis, n):
    targets = subsets(n, len(basis) + 1)
    out = {target: Q(0) for target in targets}
    for i, coefficient in enumerate(normal):
        if i in basis:
            continue
        sign = -1 if sum(i > j for j in basis) % 2 else 1
        out[tuple(sorted((i,) + basis))] += sign * coefficient
    return [out[target] for target in targets]


def intersection_dimension(normals, degree, n):
    domain, codomain = subsets(n, degree), subsets(n, degree + 1)
    equations = []
    for normal in normals:
        columns = [wedge_vector(normal, basis, n) for basis in domain]
        equations.extend([column[i] for column in columns]
                         for i in range(len(codomain)))
    return len(domain) - rank(equations)


def enumerate_polytope(rays, n):
    points = {}
    for u in product(range(-3, 4), repeat=n):
        pairings = {name: sum(x * y for x, y in zip(u, ray))
                    for name, ray in rays.items()}
        if min(pairings.values()) >= -1:
            active = tuple(name for name, value in pairings.items() if value == -1)
            points[u] = {"pairings": pairings, "active": active,
                         "rank": rank([rays[name] for name in active])}
    return points


def local_factor(n, active_rank):
    return [0] * active_rank + [comb(n - active_rank, j)
                                       for j in range(n + 1 - active_rank)]


def fan_packet(name, rays, expected_strata, expected_dimensions):
    n = len(next(iter(rays.values())))
    points = enumerate_polytope(rays, n)
    strata = [sum(item["rank"] == i for item in points.values()) for i in range(n + 1)]
    dimensions = [sum(local_factor(n, item["rank"])[k] for item in points.values())
                  for k in range(n + 1)]
    intersection = []
    cancellation_cells = []
    for u, item in sorted(points.items()):
        normals = [rays[x] for x in item["active"]]
        for k in range(n + 1):
            got = intersection_dimension(normals, k, n)
            expected = comb(n - item["rank"], k - item["rank"]) if item["rank"] <= k else 0
            row = {"weight": u, "degree": k, "active_rank": item["rank"],
                   "constraint_kernel": got, "expected": expected}
            intersection.append(row)
            if item["active"]:
                cancellation_cells.append(row)
    return {"name": name, "dimension": n, "rays": rays,
            "points": [{"weight": u, **item} for u, item in sorted(points.items())],
            "strata": strata, "dimensions": dimensions,
            "expected_strata": expected_strata, "expected_dimensions": expected_dimensions,
            "intersection": intersection, "pole_cancellation_cells": cancellation_cells}


def poly_mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def perm_sign(p):
    return -1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2 else 1


def polynomial_determinant(matrix):
    n = len(matrix)
    if n == 0:
        return [Q(1)]
    out = []
    for p in permutations(range(n)):
        term = [Q(1)]
        for i in range(n):
            term = poly_mul(term, matrix[i][p[i]])
        if len(out) < len(term):
            out += [Q(0)] * (len(term) - len(out))
        sign = perm_sign(p)
        out = [x + sign * y for x, y in zip(out, term)]
    return out


def sl_basis(size):
    out = []
    for i in range(size):
        for j in range(size):
            if i != j:
                a = [[Q(0) for _ in range(size)] for _ in range(size)]
                a[i][j] = 1
                out.append(a)
    for i in range(size - 1):
        a = [[Q(0) for _ in range(size)] for _ in range(size)]
        a[i][i], a[-1][-1] = 1, -1
        out.append(a)
    return out


def restrict_vector(matrix, n):
    tangent = [matrix[1][0], matrix[1][1] - matrix[0][0], -matrix[0][1]]
    normals = [[matrix[j][0], matrix[j][1]] for j in range(2, n + 1)]
    return [tangent, *normals]


def wedge_restricted(vectors, chosen, n):
    rows = []
    for components in subsets(n, len(chosen)):
        block = [[vectors[j][component] for j in chosen] for component in components]
        rows.extend(polynomial_determinant(block))
    return rows


def restriction_packet(n):
    vectors = [restrict_vector(x, n) for x in sl_basis(n + 1)]
    ranks, expected = [], []
    for k in range(n + 1):
        if k == 0:
            rows = [[Q(1)]]
        else:
            rows = [wedge_restricted(vectors, chosen, n)
                    for chosen in combinations(range(len(vectors)), k)]
        target = ((k + 1) * comb(n - 1, k) if k <= n - 1 else 0)
        target += ((k + 2) * comb(n - 1, k - 1) if k >= 1 else 0)
        ranks.append(rank(rows))
        expected.append(target)
    return {"projective_dimension": n, "global_vector_fields": len(vectors),
            "restriction_ranks": ranks, "target_H0": expected,
            "surjective": ranks == expected,
            "splitting": ["O(2)"] + ["O(1)"] * (n - 1)}


def compute():
    fans = [
        fan_packet("P1", {"plus": (1,), "minus": (-1,)}, [1, 2], [1, 3]),
        fan_packet("P2", {"e1": (1, 0), "e2": (0, 1), "minus": (-1, -1)},
                   [1, 6, 3], [1, 8, 10]),
        fan_packet("P1xP1", {"e1": (1, 0), "-e1": (-1, 0),
                              "e2": (0, 1), "-e2": (0, -1)},
                   [1, 4, 4], [1, 6, 9]),
        fan_packet("P3", {"e1": (1, 0, 0), "e2": (0, 1, 0), "e3": (0, 0, 1),
                          "minus": (-1, -1, -1)}, [1, 12, 18, 4], [1, 15, 45, 35]),
        fan_packet("Bl_p_P3", {"e1": (1, 0, 0), "e2": (0, 1, 0), "e3": (0, 0, 1),
                               "minus": (-1, -1, -1), "exceptional": (1, 1, 1)},
                   [1, 9, 15, 6], [1, 12, 36, 31]),
    ]
    restrictions = [restriction_packet(n) for n in (1, 2, 3)]
    return {"fans": fans, "restrictions": restrictions,
            "uniform_formula": "q^i(1+q)^(n-i)",
            "ETP": "intersection of wedge-with-active-normal kernels",
            "pole_interpretation": "finite Klyachko linear cancellation cell; source theorem supplies geometric regularity",
            "scope_guards": {"smooth_complete_only": True, "singular": False,
                             "arbitrary_fan": False, "full_derived_HKR": False},
            "historical_work_replays": 0}


def checks(work, data):
    fans = data["fans"]
    return {**phase_common(work, ENTRIES[work][0]),
        "five_fans": len(fans) == 5,
        "all_profiles": all(x["strata"] == x["expected_strata"] and
                            x["dimensions"] == x["expected_dimensions"] for x in fans),
        "all_intersections": all(row["constraint_kernel"] == row["expected"]
                                 for x in fans for row in x["intersection"]),
        "pole_cells_nonempty": all(x["pole_cancellation_cells"] for x in fans),
        "low_dimensions": [x["dimensions"] for x in fans[:3]] == [[1, 3], [1, 8, 10], [1, 6, 9]],
        "surface_incidence_separates": fans[1]["strata"] != fans[2]["strata"],
        "P3_profiles": fans[3]["strata"] == [1, 12, 18, 4] and fans[3]["dimensions"] == [1, 15, 45, 35],
        "blowup_profiles": fans[4]["strata"] == [1, 9, 15, 6] and fans[4]["dimensions"] == [1, 12, 36, 31],
        "restriction_profiles": [x["target_H0"] for x in data["restrictions"]] == [[1, 3], [1, 5, 4], [1, 7, 11, 5]],
        "restrictions_surjective": all(x["surjective"] for x in data["restrictions"]),
        "scope_guarded": data["scope_guards"] == {"smooth_complete_only": True,
            "singular": False, "arbitrary_fan": False, "full_derived_HKR": False},
        "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], serial(data), checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
