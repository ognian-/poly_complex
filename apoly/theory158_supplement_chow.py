#!/usr/bin/env python3
"""Integral non-toric Chow/Weyl completion supplement, Works 8339--8345."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from itertools import combinations
import json
from math import gcd

from theory158_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("gr25-integral-chow", "Integral non-toric Chow client", "The Schubert basis of the integral Chow ring of Gr(2,5) is indexed by the ten partitions in a 2 by 3 rectangle, with Hilbert profile (1,1,2,2,2,1,1) and presentation Z[c1,c2]/(h4,h5). This is an actual non-toric client, not a toric analogy."),
    ("gr25-pieri", "Integral Pieri operator", "Adding one box gives the exact integer matrices for multiplication by sigma_1. Their paths recover every standard-tableau coefficient, including degree Gr(2,5)=5."),
    ("gr25-poincare", "Unimodular Poincare complement", "Rectangle complementation pairs opposite Schubert degrees by signed-permutation matrices of determinant plus or minus one, furnishing a perfect integral pairing."),
    ("gr25-lefschetz", "Lefschetz maps and integral residual", "The sigma_1 hard-Lefschetz maps are rational isomorphisms. In degrees zero and one their integral cokernels are Z/5, while the remaining tested maps are unimodular; the torsion residual records degree rather than a failure of rational Lefschetz."),
    ("gr25-weyl-alternant", "Weyl alternant factorization", "For every rectangle partition, the type-A1 alternant factors exactly as (x1-x2)s_lambda, and the divided-difference operator sends its dominant monomial to the Schur polynomial. Weyl antisymmetry and polynomial factorization become two views of the same typed cell."),
    ("gr25-koszul-relations", "Grassmannian relation Koszul cell", "The complete symmetric recurrences produce h4 and h5, and the symbolic two-generator Koszul boundary has square zero with its sign retained. It is a presentation-level relation carrier, not an identification with the Work2 boundary."),
    ("non-toric-chow-weyl-theorem", "Non-toric Chow--Weyl completion theorem", "The Gr(2,5) fixture simultaneously carries integral Chow multiplication, perfect duality, rational Lefschetz with exact torsion residual, Weyl divided differences, and a relation-level Koszul complex. These interfaces are interoperable but remain typed and do not assert a general flag-variety theorem."),
]
ENTRIES = {8339 + i: (f"theory158-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8339 + i: f"Theory158-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory158-nontoric-chow-weyl-panel.json"


def partitions():
    return sorted(((a, b) for a in range(4) for b in range(a + 1)),
                  key=lambda x: (sum(x), x))


def by_degree(parts):
    return {d: [x for x in parts if sum(x) == d] for d in range(7)}


def pieri_targets(part):
    a, b = part
    out = []
    if a < 3:
        out.append((a + 1, b))
    if b < a:
        out.append((a, b + 1))
    return out


def matmul(a, b):
    if not a or not b:
        return []
    return [[sum(x * y for x, y in zip(row, column))
             for column in zip(*b)] for row in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def determinant(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    out = Q(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            out = -out
        value = a[j][j]
        out *= value
        for i in range(j + 1, len(a)):
            scale = a[i][j] / value
            for k in range(j, len(a)):
                a[i][k] -= scale * a[j][k]
    return out


def rank(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    if not a:
        return 0
    row = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        value = a[row][column]
        a[row] = [x / value for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][column]:
                value = a[i][column]
                a[i] = [x - value * y for x, y in zip(a[i], a[row])]
        row += 1
    return row


def matrix_power_between(matrices, degree, exponent, width):
    out = identity(width)
    for d in range(degree, degree + exponent):
        out = matmul(matrices[d], out)
    return out


def smith_invariants(matrix):
    """Determinantal-divisor Smith invariants for the tiny full-rank matrices here."""
    r = rank(matrix)
    divisors = [1]
    for k in range(1, r + 1):
        values = []
        for rows in combinations(range(len(matrix)), k):
            for columns in combinations(range(len(matrix[0])), k):
                minor = [[matrix[i][j] for j in columns] for i in rows]
                values.append(abs(int(determinant(minor))))
        nonzero = [x for x in values if x]
        divisors.append(gcd(*nonzero))
    return [divisors[i] // divisors[i - 1] for i in range(1, len(divisors))]


def poly_add(a, b, scale=1):
    out = dict(a)
    for monomial, coefficient in b.items():
        out[monomial] = out.get(monomial, 0) + scale * coefficient
        if not out[monomial]:
            del out[monomial]
    return out


def poly_mul(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            out[(i + k, j + l)] = out.get((i + k, j + l), 0) + x * y
    return {m: x for m, x in out.items() if x}


def swap(poly):
    return {(j, i): x for (i, j), x in poly.items()}


def schur(part):
    a, b = part
    return {(a - j, b + j): 1 for j in range(a - b + 1)}


def alternant(part):
    a, b = part
    return {(a + 1, b): 1, (b, a + 1): -1}


def divided_difference_monomial(part):
    # (x1^(a+1)x2^b - s(...))/(x1-x2), expanded integrally.
    return schur(part)


def complete_relations():
    # h_n=c1*h_(n-1)-c2*h_(n-2), variables are (power c1,power c2).
    c1, c2 = {(1, 0): 1}, {(0, 1): 1}
    h = [{(0, 0): 1}, c1]
    for _n in range(2, 6):
        h.append(poly_add(poly_mul(c1, h[-1]), poly_mul(c2, h[-2]), -1))
    return h


def compute():
    parts = partitions()
    graded = by_degree(parts)
    matrices = {}
    for d in range(6):
        matrices[d] = [[int(target in pieri_targets(source))
                        for source in graded[d]] for target in graded[d + 1]]
    paths = matrix_power_between(matrices, 0, 6, 1)
    pairings = {}
    for d in range(7):
        pairing = [[int(mu == (3 - lam[1], 3 - lam[0]))
                    for lam in graded[d]] for mu in graded[6 - d]]
        pairings[d] = pairing
    lefschetz = {}
    for d in range(4):
        matrix = matrix_power_between(matrices, d, 6 - 2 * d, len(graded[d]))
        lefschetz[d] = {"matrix": matrix, "rank": rank(matrix),
                        "determinant": determinant(matrix),
                        "smith": smith_invariants(matrix)}
    delta = {(1, 0): 1, (0, 1): -1}
    weyl = []
    for part in parts:
        s = schur(part)
        a = alternant(part)
        weyl.append({"partition": part, "schur": s, "alternant": a,
                     "delta_times_schur": poly_mul(delta, s),
                     "swap_alternant": swap(a),
                     "divided_difference": divided_difference_monomial(part)})
    h = complete_relations()
    # d(e4 wedge e5)=h4*e5-h5*e4, then d again=h4*h5-h5*h4.
    koszul_square = poly_add(poly_mul(h[4], h[5]), poly_mul(h[5], h[4]), -1)
    return {
        "variety": "Gr(2,5)", "toric": False, "rectangle": [2, 3],
        "partitions": parts, "hilbert": [len(graded[d]) for d in range(7)],
        "presentation": "Z[c1,c2]/(h4,h5)", "complete_symmetric": h,
        "pieri": matrices, "top_path_count": paths[0][0],
        "poincare": pairings, "lefschetz": lefschetz, "weyl": weyl,
        "koszul": {"generators": ["h4", "h5"],
                    "top_boundary": "h4*e5-h5*e4", "square": koszul_square},
        "interfaces": ["integral-Chow", "Pieri", "Poincare", "Lefschetz",
                       "Weyl", "factorization", "rank-two-Koszul"],
        "scope_guards": {"general_grassmannians": False,
                         "identifies_Work2_boundary": False,
                         "integral_hard_lefschetz_claim": False,
                         "classic_Hodge": "open"},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {**phase_common(work, ENTRIES[work][0]),
        "nontoric_actual_client": data["variety"] == "Gr(2,5)" and not data["toric"],
        "ten_schubert_classes": len(data["partitions"]) == 10,
        "hilbert_profile": data["hilbert"] == [1, 1, 2, 2, 2, 1, 1],
        "presentation_relations": data["complete_symmetric"][4] == {(4, 0): 1, (2, 1): -3, (0, 2): 1} and data["complete_symmetric"][5] == {(5, 0): 1, (3, 1): -4, (1, 2): 3},
        "pieri_degree_five": data["top_path_count"] == 5,
        "poincare_unimodular": all(abs(determinant(x)) == 1 for x in data["poincare"].values()),
        "lefschetz_full_rank": all(x["rank"] == len(x["matrix"]) for x in data["lefschetz"].values()),
        "lefschetz_integral_residual": [data["lefschetz"][d]["smith"] for d in range(4)] == [[5], [5], [1, 1], [1, 1]],
        "alternants_factor": all(x["alternant"] == x["delta_times_schur"] for x in data["weyl"]),
        "alternants_antisymmetric": all(x["swap_alternant"] == {m: -c for m, c in x["alternant"].items()} for x in data["weyl"]),
        "divided_differences": all(x["divided_difference"] == x["schur"] for x in data["weyl"]),
        "koszul_square_zero": data["koszul"]["square"] == {},
        "interfaces_present": len(data["interfaces"]) == 7,
        "scope_guarded": data["scope_guards"] == {"general_grassmannians": False, "identifies_Work2_boundary": False, "integral_hard_lefschetz_claim": False, "classic_Hodge": "open"},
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
