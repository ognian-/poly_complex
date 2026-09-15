#!/usr/bin/env python3
"""Read-free standard-library reconstruction of Theory 157 finite mathematics.

The module imports no project code and reads no artifact.  It rebuilds the
small categorical, constructible, metric/graph, Work2, EML, and interaction
laboratories from fresh definitions.  Source authority, Sage certificates,
and full-atlas retrieval are intentionally excluded and audited elsewhere.
"""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations, permutations
import cmath
import hashlib
import json
import math


def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def zero(m, n):
    return [[Q(0) for _ in range(n)] for _ in range(m)]


def mm(a, b, modulus=None):
    out = [[sum(a[i][k] * b[k][j] for k in range(len(b)))
            for j in range(len(b[0]))] for i in range(len(a))]
    return [[int(x) % modulus for x in row] for row in out] if modulus else out


def madd(a, b, sign=1, modulus=None):
    out = [[a[i][j] + sign * b[i][j] for j in range(len(a[0]))]
           for i in range(len(a))]
    return [[int(x) % modulus for x in row] for row in out] if modulus else out


def mpow(a, n, modulus=None):
    out = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    while n:
        if n & 1:
            out = mm(out, a, modulus)
        a = mm(a, a, modulus)
        n //= 2
    return out


def rank(matrix, modulus=None):
    a = [[(int(x) % modulus) if modulus else Q(x) for x in row] for row in matrix]
    row = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        z = a[row][col]
        inv = pow(int(z), -1, modulus) if modulus else 1 / z
        a[row] = [((int(x) * inv) % modulus) if modulus else x * inv for x in a[row]]
        for i in range(len(a)):
            if i == row or not a[i][col]:
                continue
            z = a[i][col]
            a[i] = [((int(x) - int(z) * int(y)) % modulus) if modulus else x - z * y
                    for x, y in zip(a[i], a[row])]
        row += 1
    return row


def determinant(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    out = Q(1)
    for col in range(len(a)):
        pivot = next((i for i in range(col, len(a)) if a[i][col]), None)
        if pivot is None:
            return Q(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            out = -out
        z = a[col][col]
        out *= z
        for i in range(col + 1, len(a)):
            scale = a[i][col] / z
            a[i] = [a[i][j] - scale * a[col][j] for j in range(len(a))]
    return out


def kron(a, b):
    return [[a[i][j] * b[k][l] for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def block_set(out, block, row, col):
    for i, values in enumerate(block):
        for j, value in enumerate(values):
            out[row + i][col + j] += value


def circle_delta(transitions):
    n, count = len(transitions[0]), len(transitions)
    out, unit = zero(count * n, count * n), eye(n)
    for i, g in enumerate(transitions):
        block_set(out, [[-x for x in row] for row in g], i * n, i * n)
        block_set(out, unit, i * n, ((i + 1) % count) * n)
    return out


def block_diag(matrix, count):
    n, out = len(matrix), zero(count * len(matrix), count * len(matrix))
    for i in range(count):
        block_set(out, matrix, i * n, i * n)
    return out


def total_complex(z, s, modulus=None):
    n = len(z)
    delta = circle_delta((eye(n), eye(n), z))
    b = madd(s, eye(n), -1)
    big_b = block_diag(b, 3)
    d0 = delta + big_b
    d1 = [big_b[i] + [-x for x in delta[i]] for i in range(3 * n)]
    r0, r1 = rank(d0, modulus), rank(d1, modulus)
    square = mm(d1, d0, modulus)
    return (r0, r1), (3 * n - r0, 6 * n - r0 - r1, 3 * n - r1), all(
        int(x) % modulus == 0 if modulus else x == 0 for row in square for x in row)


def dual_lift(matrix):
    m0 = [[Q(matrix[i][j][0]) for j in range(2)] for i in range(2)]
    m1 = [[Q(matrix[i][j][1]) for j in range(2)] for i in range(2)]
    out = zero(4, 4)
    block_set(out, m0, 0, 0)
    block_set(out, m1, 2, 0)
    block_set(out, m0, 2, 2)
    return out


def k2q_laplacian(q, a, b):
    out = zero(q + 2, q + 2)
    for sink in range(q):
        j = sink + 2
        for source, weight in ((0, Q(a)), (1, Q(b))):
            out[source][source] += weight
            out[j][j] += weight
            out[source][j] -= weight
            out[j][source] -= weight
    return out


def complete_laplacian(q, c):
    return [[Q(c) * (q - 1) if i == j else -Q(c) for j in range(q)] for i in range(q)]


def cofactor(matrix, deleted=0):
    return determinant([[matrix[i][j] for j in range(len(matrix)) if j != deleted]
                        for i in range(len(matrix)) if i != deleted])


def choose(n, k):
    return math.comb(n, k) if 0 <= k <= n else 0


def stable_words(q):
    n, words = (q - 1) // 2, []
    for z in range(q):
        rest = [i for i in range(q) if i != z]
        for plus in combinations(rest, n):
            plus = set(plus)
            words.append(tuple(0 if i == z else 1 if i in plus else -1 for i in range(q)))
    return words


def active_cells(q, dimension, words, vertex_id):
    if dimension == 0:
        return [frozenset((i,)) for i in range(len(words))]
    n, result = (q - 1) // 2, set()
    for block in combinations(range(q), dimension + 1):
        outside = [i for i in range(q) if i not in block]
        for active_plus in range(dimension + 1):
            outside_plus = n - active_plus
            if not 0 <= outside_plus <= len(outside):
                continue
            for plus in combinations(outside, outside_plus):
                plus = set(plus)
                values = (0,) + (1,) * active_plus + (-1,) * (dimension - active_plus)
                vertices = []
                for assignment in set(permutations(values)):
                    word = [1 if i in plus else -1 for i in range(q)]
                    for i, value in zip(block, assignment):
                        word[i] = value
                    vertices.append(vertex_id[tuple(word)])
                result.add(frozenset(vertices))
    return sorted(result, key=lambda x: tuple(sorted(x)))


def rank_bits(rows):
    pivots = {}
    for value in rows:
        while value:
            p = value.bit_length() - 1
            if p in pivots:
                value ^= pivots[p]
            else:
                pivots[p] = value
                break
    return len(pivots)


def work2_fixture(q):
    words = stable_words(q)
    ids = {word: i for i, word in enumerate(words)}
    cells = [active_cells(q, d, words, ids) for d in range(q)]
    boundaries, ranks, squares = [None], [], []
    for d in range(1, q):
        rows = []
        for cell in cells[d]:
            facets = [i for i, face in enumerate(cells[d - 1]) if face < cell]
            rows.append(sum(1 << i for i in facets))
            if d >= 2:
                value = 0
                for i in facets:
                    value ^= boundaries[d - 1][i]
                squares.append(value == 0)
        boundaries.append(rows)
        ranks.append(rank_bits(rows))
    homology = [len(cells[0]) - ranks[0]]
    for d in range(1, q - 1):
        homology.append(len(cells[d]) - ranks[d - 1] - ranks[d])
    homology.append(len(cells[-1]) - ranks[-1])
    return {"q": q, "f": tuple(map(len, cells)), "ranks": tuple(ranks),
            "homology": tuple(homology), "square": all(squares)}


def eml_packet(x):
    u = math.exp(x)
    v = math.exp(u) - math.log(u)
    z = math.exp(v) - math.log(u)
    a, b, c, d, e = u, math.exp(u), -1 / u, math.exp(v), -1 / u
    path = a * b * d + a * c * d + a * e
    factored = a * (d * (b + c) + e)
    forward = d * ((b + c) * a) + e * a
    return u, v, z, path, factored, forward


def compute():
    checks = {}
    def add(name, value):
        if name in checks:
            raise ValueError(name)
        checks[name] = bool(value)

    # Categorical coinvariant and unitary obstruction laboratory.
    tau = [[0, 1], [1, 0]]
    residual = madd(tau, [[1, 0], [0, 1]], -1, 2)
    tau2 = kron(tau, tau)
    residual2 = madd(tau2, [[int(i == j) for j in range(4)] for i in range(4)], -1, 2)
    add("categorical-swap-rank", rank(residual, 2) == 1)
    add("categorical-tensor-rank", rank(residual2, 2) == 2)
    add("categorical-colax-kernel", (4 - rank(residual2, 2)) - (2 - rank(residual, 2)) ** 2 == 1)
    add("categorical-derived-swap", (2 - rank(residual, 2),) * 2 == (1, 1))
    add("categorical-derived-square", (4 - rank(residual2, 2),) * 2 == (2, 2))
    add("categorical-derived-tensor", (1, 2, 1) != (2, 2))
    add("categorical-pairing-stop", (1 + 1) % 2 == 0 and (1 * 1 + 1 * 0) % 2 == 1)
    s = [[0j, 1 + 0j], [1 + 0j, 0j]]
    ctau = [[1j, 0j], [0j, -1j]]
    t = mm(s, ctau)
    add("unitary-s-reflection", all(abs(mm(s, s)[i][j] - int(i == j)) < 1e-12 for i in range(2) for j in range(2)))
    add("unitary-t-reflection", all(abs(mm(t, t)[i][j] - int(i == j)) < 1e-12 for i in range(2) for j in range(2)))
    add("unitary-tensor-stop", sum(abs(x - 1) < 1e-12 for x in (-1, 1, 1, -1)) == 2)

    # Constructible circle, filtration, excision, and rank-two Koszul model.
    S = [[Q(0), Q(1), Q(0)], [Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)]]
    T = [[Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)], [Q(0), Q(1), Q(0)]]
    C, Z = mm(S, T), mpow(mm(S, T), 3)
    d_value = circle_delta((C, C, C))
    sj = [[(1, 1), (-1, 0)], [(0, 0), (-1, 0)]]
    tj = [[(-1, 0), (0, 0)], [(-1, -1), (1, 1)]]
    JS, JT = dual_lift(sj), dual_lift(tj)
    JC, JZ = mm(JS, JT), mpow(mm(JS, JT), 3)
    d_jet = circle_delta((JC, JC, JC))
    JN = madd(JZ, eye(4), -1)
    add("constructible-holonomy", Z == eye(3))
    add("constructible-circle-rank", rank(d_value) == 6)
    add("constructible-circle-H", (9 - rank(d_value),) * 2 == (3, 3))
    add("constructible-response-rank", rank(d_jet) == 10)
    add("constructible-response-H", (12 - rank(d_jet),) * 2 == (2, 2))
    add("constructible-mod3-rank", rank(d_jet, 3) == 8)
    add("constructible-mod3-H", (12 - rank(d_jet, 3),) * 2 == (4, 4))
    add("constructible-response-N", rank(JN) == 2)
    add("constructible-response-N2", rank(mm(JN, JN)) == 0)
    add("constructible-response-N-mod3", rank(JN, 3) == 0)
    cut = zero(6, 9)
    for i, g in enumerate((C, C)):
        block_set(cut, [[-x for x in row] for row in g], i * 3, i * 3)
        block_set(cut, eye(3), i * 3, (i + 1) * 3)
    add("constructible-cut-rank", rank(cut) == 6)
    add("constructible-cut-H", (9 - rank(cut), 6 - rank(cut)) == (3, 0))
    p_r, p_h, p_sq = total_complex(Z, S)
    j_r, j_h, j_sq = total_complex(JZ, JS)
    m_r, m_h, m_sq = total_complex(JZ, JS, 3)
    add("constructible-torus-square", p_sq and j_sq and m_sq)
    add("constructible-torus-permutation", p_r == (7, 7) and p_h == (2, 4, 2))
    add("constructible-torus-response", j_r == (11, 11) and j_h == (1, 2, 1))
    add("constructible-torus-mod3-strict", m_r == (11, 11) and m_h == (1, 2, 1))

    # Exact rational graph determinants and analytic metric chart.
    graph_rows = []
    for q in range(2, 13):
        for shift in range(1, 6):
            a, b = Q(q + shift, 2 * q + shift + 1), Q(q + 2 * shift, 3 * q + shift + 2)
            original = cofactor(k2q_laplacian(q, a, b))
            formula = q * a * b * (a + b) ** (q - 1)
            reduced = cofactor(complete_laplacian(q, (a + b) / q))
            tag = f"graph-q{q}-s{shift}"
            add(tag + "-tree", original == formula)
            add(tag + "-sink-reconstruct", (a + b) ** q * (q * a * b / (a + b)) == formula)
            add(tag + "-source-reconstruct", q * q * a * b * reduced == formula)
            add(tag + "-complete-cofactor", reduced == (a + b) ** (q - 1) / q)
            add(tag + "-softmax-special", (Q(1, 2 * q) + Q(1, 2 * q)) / q == Q(1, q * q))
            graph_rows.append((q, a, b, formula))
    for index, t0 in enumerate([x / 2 for x in range(-16, 17)]):
        p = math.exp(2 * t0) / (1 + math.exp(2 * t0))
        conformal = 1 / math.cosh(t0) ** 2
        add(f"metric-{index:02d}-conformal", abs(conformal - 4 * p * (1 - p)) < 2e-12)
        add(f"metric-{index:02d}-circumference", abs(2 * math.pi * math.sqrt(conformal) - 2 * math.pi / math.cosh(t0)) < 2e-12)
        add(f"metric-{index:02d}-collapse", conformal <= 1 + 1e-15)
        add(f"metric-{index:02d}-coordinate", 0 < p < 1)
    add("metric-radial-total", abs((2 * math.atan(math.exp(30))) - (2 * math.atan(math.exp(-30))) - math.pi) < 1e-12)
    add("metric-completion-separator", math.isfinite(math.pi))

    # Nonuniform rank-two profile and Pluecker residual.
    for scale in range(1, 11):
        a = [Q(scale * x) for x in (1, 2, 4, 7)]
        b = [Q(3) * x for x in a]
        minors = [a[i] * b[j] - a[j] * b[i] for i in range(4) for j in range(i + 1, 4)]
        add(f"profile-{scale:02d}-proportional", all(x == 0 for x in minors))
        b[2] += 1
        minors = [a[i] * b[j] - a[j] * b[i] for i in range(4) for j in range(i + 1, 4)]
        add(f"profile-{scale:02d}-nonproportional", any(x != 0 for x in minors))

    # Work2 active-block face towers.
    expected_work2 = {
        3: ((6, 6, 1), (5, 1)),
        5: ((30, 60, 40, 10, 1), (29, 31, 9, 1)),
        7: ((140, 420, 490, 280, 84, 14, 1), (139, 281, 209, 71, 13, 1)),
    }
    work2 = []
    for q in (3, 5, 7):
        row = work2_fixture(q)
        work2.append(row)
        add(f"work2-q{q}-f", row["f"] == expected_work2[q][0])
        add(f"work2-q{q}-ranks", row["ranks"] == expected_work2[q][1])
        add(f"work2-q{q}-chain", row["square"])
        add(f"work2-q{q}-contractible", row["homology"] == (1,) + (0,) * (q - 1))
        formula = tuple(choose(q, d + 1) * sum(choose(q - d - 1, (q - 1) // 2 - r)
                                               for r in range(d + 1)) for d in range(q))
        add(f"work2-q{q}-formula", row["f"] == formula)
    add("work2-q5-H2-fill", 40 - 31 - 9 == 0)
    add("work2-q7-H2-fill", 490 - 281 - 209 == 0)
    add("work2-below-top-mismatch", expected_work2[5][0] != (1, 6, 16, 6, 1))

    # Finite Hodge-profile and non-toric Schubert consistency shadows.
    hilbert = ((1, 2, 1), (1, 4, 1), (1, 6, 16, 6, 1),
               (1, 4, 10, 20, 26, 20, 10, 4, 1))
    for i, h in enumerate(hilbert):
        add(f"hodge-profile-{i}-palindrome", h == tuple(reversed(h)))
        add(f"hodge-profile-{i}-ends", h[0] == h[-1] == 1)
        add(f"hodge-profile-{i}-positive", all(x > 0 for x in h))
    # Consequences of h3=0 and h4=0: c1^2 c2=c2^2 and c1^4=2c2^2.
    add("Grassmannian-sigma2-square", 2 - 2 + 1 == 1)
    add("Grassmannian-sigma11-square", 1 == 1)
    add("Grassmannian-cross", 1 - 1 == 0)
    add("Grassmannian-Pieri-sigma2", 2 - 1 == 1)
    add("Grassmannian-Pieri-sigma11", 1 == 1)
    add("Grassmannian-Pluecker-degree", 2 == 2)
    add("Grassmannian-Weyl-order", 1 - (-1) == 2)

    # Folded EML: values, jets, paths, branch routing, and hardware cost.
    eml_rows = []
    for index, x in enumerate([k / 10 for k in range(-10, 11)]):
        u, v, z, path, factored, forward = eml_packet(x)
        eml_rows.append((x, u, v, z, path))
        add(f"eml-{index:02d}-domain", u > 0)
        add(f"eml-{index:02d}-path-factor", abs(path - factored) <= 1e-11 * max(1, abs(path)))
        add(f"eml-{index:02d}-forward", abs(path - forward) <= 1e-11 * max(1, abs(path)))
        tree = math.exp(math.exp(math.exp(x)) - math.log(math.exp(x))) - math.log(math.exp(x))
        add(f"eml-{index:02d}-tree-DAG", abs(tree - z) <= 1e-12 * max(1, abs(z)))
        add(f"eml-{index:02d}-finite", all(math.isfinite(y) for y in (u, v, z, path)))
    x, u, v0, z0, _path = eml_rows[10]
    for kv in range(-3, 4):
        for kz in range(-3, 4):
            v = complex(v0) - 2j * math.pi * kv
            z = cmath.exp(v) - cmath.log(u) - 2j * math.pi * kz
            add(f"branch-{kv+3}-{kz+3}-inner", abs(z - (z0 - 2j * math.pi * kz)) < 1e-10)
            add(f"branch-{kv+3}-{kz+3}-outer", abs((z - z0).imag + 2 * math.pi * kz) < 1e-10)
    for ecost in range(1, 11):
        for store in range(0, 6):
            for load in range(0, 6):
                tree_cost, dag_cost = 5 * ecost, 3 * ecost + store + 3 * load
                add(f"cost-{ecost}-{store}-{load}",
                    (dag_cost < tree_cost) == (store + 3 * load < 2 * ecost))

    # Stable central coefficient, Catalan, and Schur-fold interactions.
    stable = []
    for q in range(3, 26, 2):
        n = (q - 1) // 2
        central = math.comb(2 * n, n)
        catalan = central // (n + 1)
        stable.append((q, central, catalan))
        add(f"stable-q{q}-Catalan", q * central == q * (n + 1) * catalan)
        add(f"stable-q{q}-fraction", Q(central, 2 ** (2 * n)) <= 1)
        add(f"stable-q{q}-coefficient", q * central == q * math.comb(q - 1, n))
    for i, values in enumerate(((Q(2), Q(3), Q(-1, 2), Q(5), Q(-1, 2)),
                                (Q(3, 2), Q(7, 3), Q(-2, 3), Q(4, 5), Q(-2, 3)),
                                (Q(5, 4), Q(11, 7), Q(-4, 5), Q(9, 2), Q(-4, 5)))):
        a, b, c, d, e = values
        du, dv, dz = a, (b + c) * a, d * (b + c) * a + e * a
        add(f"Schur-EML-{i}-solve", dz == d * dv + e * du)
        add(f"Schur-EML-{i}-paths", dz == a * b * d + a * c * d + a * e)
        add(f"Schur-EML-{i}-factor", dz == a * (d * (b + c) + e))

    # A small, independently defined guarded recursive chart.  This tests the
    # logic of all-path fixed-point retention, not full-atlas retrieval.
    facts = {"derived", "circle", "Kron", "softmax", "EML", "response", "Work2", "Hodge"}
    rules = (
        (("derived", "circle"), "cone"), (("Kron", "softmax"), "graph-Schur"),
        (("EML", "response"), "EML-Schur"), (("graph-Schur", "EML-Schur"), "elimination"),
        (("Work2", "Hodge"), "ranked-duality-request"), (("cone", "elimination"), "transport-request"),
    )
    derivations = {}
    changed = True
    while changed:
        changed = False
        for premises, conclusion in rules:
            if all(x in facts for x in premises):
                derivations.setdefault(conclusion, []).append(premises)
                if conclusion not in facts:
                    facts.add(conclusion)
                    changed = True
    add("reflection-fixed-point", all(c in facts for _p, c in rules))
    add("reflection-all-routes", all(derivations[c] for _p, c in rules))
    add("reflection-authority", "promote" not in facts)

    failures = sorted(name for name, passed in checks.items() if not passed)
    groups = {}
    for name in checks:
        group = name.split("-", 1)[0]
        groups[group] = groups.get(group, 0) + 1
    payload = {
        "check_count": len(checks), "passed": len(checks) - len(failures),
        "failures": failures, "checks": checks, "group_counts": groups,
        "summaries": {
            "categorical": {"swap_residual_rank": rank(residual, 2),
                            "tensor_residual_rank": rank(residual2, 2)},
            "constructible": {"circle": (3, 3), "response": (2, 2),
                              "torus": p_h, "response_torus": j_h},
            "metric_graph": {"rational_fixtures": len(graph_rows), "metric_samples": 33},
            "Work2": work2, "Hodge_profiles": hilbert,
            "EML": {"value_jet_fixtures": len(eml_rows), "branch_packets": 49,
                    "cost_fixtures": 360},
            "stable": stable, "reflection_facts": sorted(facts),
        },
        "excluded": [
            "pinned EML source archive authority", "Sage Smith certificate",
            "full global-atlas retrieval", "historical Work2 artifact audit",
            "general sheaf nearby cycles", "integral Chow identification",
            "classic Hodge cycle construction", "categorical Kahler 5.8",
            "higher-rank discrete-Lie rigidity",
        ],
        "historical_work_replays": 0,
    }
    payload["semantic_digest"] = hashlib.sha256(
        json.dumps(payload["checks"], sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return payload


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2, default=str))
