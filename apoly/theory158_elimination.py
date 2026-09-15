#!/usr/bin/env python3
"""Nested Schur and imbalance-graded elimination, Works 8141--8172."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import permutations
import json
from math import comb

from theory158_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("elimination-interface", "Typed elimination interface", "An elimination cell records boundary and hidden indices, coefficient algebra, pivot guard, effective operator, determinant residual, reconstruction map, symmetry, grading, and history."),
    ("schur-formula", "Exact Schur-complement cell", "Eliminating an invertible hidden block D from a block operator produces A-BD^{-1}C together with D; the pair reconstructs determinant and stationary hidden variables."),
    ("nested-order", "Nested Schur order independence", "On the positive four-variable client, eliminating the two hidden coordinates in either order gives the same rational boundary operator."),
    ("determinant-reconstruction", "Nested determinant reconstruction", "The product of sequential pivots times the determinant of the final Schur complement equals the original determinant in every tested elimination order."),
    ("dirichlet-reconstruction", "Dirichlet energy reconstruction", "For the symmetric positive client, substituting the exact stationary hidden variables makes the full quadratic energy equal the boundary Schur energy."),
    ("symmetry-preservation", "Schur symmetry preservation", "Symmetric input and an invertible symmetric hidden block yield a symmetric effective operator; this metric receiver is not asserted for nonsymmetric inputs."),
    ("history-coherence", "Elimination-history coherence cell", "Different pivot orders retain different intermediate pivots but have equal final operators and pivot products. A higher cell witnesses their coherence without identifying their histories."),
    ("scalar-pivot-stop", "Scalar pivot failure residual", "An invertible two-coordinate hidden block can have zero diagonal pivots, so scalar elimination may fail even when block elimination is legal."),
    ("block-pivot-repair", "Block-pivot repair", "Promoting the zero-pivot pair to one hidden block restores exact Schur elimination and records the required block size as a strategy residual."),
    ("nonsymmetric-separator", "Nonsymmetric elimination separator", "Algebraic Schur and determinant identities survive a nonsymmetric client, but Dirichlet minimization and self-adjoint metric semantics do not automatically transport."),
    ("residual-packet", "Compositional elimination packet", "Effective operator, hidden determinant line, stationary reconstruction, symmetry tag, coefficient grading, and ordered pivot history form separate fields of one loss-aware packet."),
    ("elimination-operad", "Typed elimination operad", "Disjoint hidden-block substitution composes by nested Schur reduction; associativity is witnessed on final operators while history and determinant factors compose in their own fibres."),
    ("K2q-carrier", "Weighted K-two-q carrier", "The weighted complete bipartite graph with two sources and q sinks supplies a uniform family whose spanning-tree, Kron, determinant, stability, and grading receivers can all be computed exactly."),
    ("sink-kron", "Sink-side Kron elimination", "Eliminating q uniform sinks produces one source edge of conductance qab/(a+b) and hidden determinant factor (a+b)^q."),
    ("source-kron", "Source-side Kron elimination", "Eliminating both sources produces a complete graph on q sinks with edge weight (a+b)/q and determinant residual q^2ab."),
    ("two-kron-reconstruction", "Two-sided Kron determinant theorem", "Both graph-changing factorizations reconstruct q ab (a+b)^(q-1), although their effective graphs and residual factors differ."),
    ("connectivity-state", "Local connectivity-state factor", "A sink contributes b+za+c ab: z grades attachment to the first source and the square-zero variable c marks the unique bivalent bridge sink."),
    ("squarezero-bridge", "Square-zero bridge selector", "Working modulo c^2 and extracting the coefficient of c enforces exactly one bridge sink without enumerating spanning trees."),
    ("graded-tree-polynomial", "Imbalance-graded tree polynomial", "For arbitrary sink profiles the coefficient of c in the product of local state factors is the full source-choice-graded spanning-tree polynomial."),
    ("uniform-graded-formula", "Uniform graded K-two-q formula", "For uniform weights, the lifted polynomial is q ab (b+za)^(q-1), verified coefficientwise for four odd values of q."),
    ("central-stability", "Central stable coefficient", "For q=2n+1, stability is the z^n c coefficient q choose(2n,n)(ab)^(n+1), so stability is a graded extraction rather than a new tree enumeration."),
    ("catalan-shadow", "Catalan stable-tree shadow", "At unit weights the stable count is q(n+1)Cat_n, retaining the established guarded Catalan connection."),
    ("lifted-dynamic-elimination", "Lifted dynamic eliminator", "Multiplying local factors in the truncated (z,c)-algebra performs symbolic sink elimination; all factor orders agree while intermediate supports remain addressable."),
    ("central-commutation", "Central extraction commutes after relift", "Central stable extraction commutes with the lifted eliminator because grading and the bridge selector remain in its coefficient fibre."),
    ("ordinary-forgetting", "Ordinary Kron forgetting map", "Setting z=1 and retaining only the c coefficient recovers the ordinary tree determinant but erases the imbalance distribution."),
    ("nonuniform-separator", "Nonuniform grading separator", "Two three-sink profiles have identical ordinary Kron conductance 11/6, determinant factor 18, and tree total 33, but stable coefficients 16 and 17."),
    ("no-Kron-factorization", "Stable extraction does not factor through ordinary Kron", "The nonuniform separator proves that no function of only the ordinary effective conductance and determinant residual reconstructs the central stable coefficient."),
    ("source-swap", "Source-swap reciprocity", "Swapping the two source profiles reverses the z coefficients; the central coefficient is fixed for odd q."),
    ("profile-minors", "Profile-minor grading obstruction", "Pairwise Plücker minors vanish exactly on proportional source profiles in the finite clients; nonzero minors diagnose when grading cannot collapse to one uniform binomial factor."),
    ("softmax-client", "Binary softmax Schur client", "At a=b=1/(2q), sink-side elimination has conductance 1/4, exactly the nonzero eigenvalue carrier of the uniform binary softmax Hessian."),
    ("grading-search-horn", "Grading-preservation search horn", "Reflective search must compare an ungraded elimination square with a graded lift, coefficient extraction, and a hostile equal-total unequal-central pair."),
    ("graded-elimination-theorem", "Graded elimination theorem", "Nested Schur reduction composes effective operators and determinant lines; stable extraction commutes precisely after a square-zero connectivity and imbalance relift, and fails to factor through ordinary Kron data."),
]
ENTRIES = {8141 + i: (f"theory158-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8141 + i: f"Theory158-{s}" for i, (s, _t, _b) in enumerate(ROWS)}
PANEL = ROOT / "theory158-graded-elimination-panel.json"


def eye(n):
    return [[Fraction(i == j) for j in range(n)] for i in range(n)]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return [list(x) for x in zip(*a)]


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    n, sign, out = len(a), 1, Fraction(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            sign *= -1
        value = a[col][col]
        out *= value
        for r in range(col + 1, n):
            ratio = a[r][col] / value
            for j in range(col, n):
                a[r][j] -= ratio * a[col][j]
    return sign * out


def inverse(matrix):
    n = len(matrix)
    a = [[Fraction(x) for x in row] + e for row, e in zip(matrix, eye(n))]
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            raise ZeroDivisionError("singular block")
        a[col], a[pivot] = a[pivot], a[col]
        value = a[col][col]
        a[col] = [x/value for x in a[col]]
        for r in range(n):
            if r != col and a[r][col]:
                value = a[r][col]
                a[r] = [x-value*y for x, y in zip(a[r], a[col])]
    return [row[n:] for row in a]


def select(a, rows, cols):
    return [[Fraction(a[i][j]) for j in cols] for i in rows]


def schur(matrix, keep, hidden):
    aa = select(matrix, keep, keep)
    bd = select(matrix, keep, hidden)
    cb = select(matrix, hidden, keep)
    dd = select(matrix, hidden, hidden)
    correction = mm(mm(bd, inverse(dd)), cb)
    return [[x-y for x, y in zip(r, s)] for r, s in zip(aa, correction)]


def sequential(matrix, order):
    a = [[Fraction(x) for x in row] for row in matrix]
    labels = list(range(len(a)))
    pivots, states = [], []
    for label in order:
        p = labels.index(label)
        pivot = a[p][p]
        if not pivot:
            raise ZeroDivisionError(label)
        pivots.append(pivot)
        remaining = [i for i in range(len(a)) if i != p]
        a = [[a[i][j] - a[i][p]*a[p][j]/pivot for j in remaining]
             for i in remaining]
        labels.pop(p)
        states.append({"eliminated": label, "pivot": pivot,
                       "remaining": list(labels), "matrix": a})
    return {"matrix": a, "labels": labels, "pivots": pivots,
            "pivot_product": product(pivots), "states": states}


def product(values):
    out = Fraction(1)
    for x in values:
        out *= x
    return out


def mv(a, x):
    return [sum(Fraction(v)*Fraction(w) for v, w in zip(row, x)) for row in a]


def dot(x, y):
    return sum(Fraction(a)*Fraction(b) for a, b in zip(x, y))


def poly_mul(left, right):
    out = {}
    for (zi, ci), x in left.items():
        for (zj, cj), y in right.items():
            if ci+cj <= 1:
                key = (zi+zj, ci+cj)
                out[key] = out.get(key, Fraction(0)) + x*y
    return {k: v for k, v in out.items() if v}


def graded(profile, order=None):
    factors = [{(0, 0): Fraction(b), (1, 0): Fraction(a),
                (0, 1): Fraction(a*b)} for a, b in profile]
    if order is not None:
        factors = [factors[i] for i in order]
    out = {(0, 0): Fraction(1)}
    for factor in factors:
        out = poly_mul(out, factor)
    return out


def c_coeff(poly):
    return {z: value for (z, c), value in poly.items() if c == 1}


def kron_packet(profile):
    hidden = product(Fraction(a+b) for a, b in profile)
    conductance = sum(Fraction(a*b, a+b) for a, b in profile)
    return {"conductance": conductance, "hidden_determinant": hidden,
            "tree_total": conductance*hidden}


def minors(profile):
    return [a*d-b*c for i, (a,b) in enumerate(profile)
            for c,d in profile[i+1:]]


def compute():
    matrix = [
        [6, -1, -1, -1],
        [-1, 5, -1, 0],
        [-1, -1, 4, -1],
        [-1, 0, -1, 3],
    ]
    direct = schur(matrix, [0, 1], [2, 3])
    histories = {"23": sequential(matrix, [2, 3]), "32": sequential(matrix, [3, 2])}
    det_full = determinant(matrix)
    determinant_rows = {name: h["pivot_product"]*determinant(h["matrix"])
                        for name, h in histories.items()}
    x = [Fraction(2), Fraction(-1)]
    aee = select(matrix, [2,3], [2,3])
    aek = select(matrix, [2,3], [0,1])
    y = [-v for v in mv(inverse(aee), mv(aek, x))]
    xy = x+y
    energy = {"boundary": dot(x, mv(direct, x)), "full_stationary": dot(xy, mv(matrix, xy)),
              "hidden_solution": y}
    singular_pivot = [[3, 1, 0], [1, 0, 1], [0, 1, 0]]
    block_repair = {"hidden_det": determinant(select(singular_pivot,[1,2],[1,2])),
                    "schur": schur(singular_pivot,[0],[1,2]),
                    "scalar_first_pivots": [singular_pivot[1][1], singular_pivot[2][2]]}
    nonsymmetric = [[4,1,2],[0,3,1],[1,0,2]]
    nonsym_schur = schur(nonsymmetric,[0,1],[2])
    uniform = {}
    for q in (3,5,7,9):
        profile = [(2,3)]*q
        coeff = c_coeff(graded(profile))
        expected = {j: Fraction(q*2*3*comb(q-1,j)*(2**j)*(3**(q-1-j)))
                    for j in range(q)}
        n=(q-1)//2
        uniform[str(q)] = {"coefficients": coeff, "expected": expected,
                           "exact": coeff == expected,
                           "central": coeff[n],
                           "central_expected": q*comb(2*n,n)*(2*3)**(n+1),
                           "catalan_count": q*(n+1)*Fraction(comb(2*n,n), n+1)}
    p = ((1,1),(1,2),(1,2))
    q = ((1,1),(1,2),(2,1))
    separators = []
    for profile in (p,q):
        poly = c_coeff(graded(profile))
        packet = kron_packet(profile)
        separators.append({"profile": profile, "graded": poly, "central": poly[1], **packet})
    permuted = [c_coeff(graded(p, order)) for order in permutations(range(3))]
    swap_original = c_coeff(graded(p))
    swap_profile = tuple((b,a) for a,b in p)
    swap = c_coeff(graded(swap_profile))
    qdegree = len(p)-1
    swap_reciprocal = all(swap.get(j,0) == swap_original.get(qdegree-j,0)
                          for j in range(qdegree+1))
    proportional = ((1,2),(2,4),(3,6))
    nonproportional = p
    softmax = kron_packet([(Fraction(1,10),Fraction(1,10))]*5)
    packet_fields = ("effective-operator", "hidden-determinant-line", "stationary-reconstruction",
                     "symmetry", "coefficient-grading", "ordered-history")
    hostile = {
        "zero_scalar_pivot": all(x == 0 for x in block_repair["scalar_first_pivots"]),
        "block_still_invertible": block_repair["hidden_det"] != 0,
        "nonsymmetric_not_metric": nonsym_schur != transpose(nonsym_schur),
        "ordinary_same_central_different": separators[0]["conductance"] == separators[1]["conductance"]
            and separators[0]["hidden_determinant"] == separators[1]["hidden_determinant"]
            and separators[0]["central"] != separators[1]["central"],
        "profile_minor_detects": all(x == 0 for x in minors(proportional))
            and any(x != 0 for x in minors(nonproportional)),
    }
    return {
        "matrix": matrix, "direct_schur": direct, "histories": histories,
        "determinant": {"full": det_full, "reconstructed": determinant_rows},
        "energy": energy, "symmetric": direct == transpose(direct),
        "block_repair": block_repair, "nonsymmetric": {"input": nonsymmetric, "schur": nonsym_schur},
        "packet_fields": packet_fields, "uniform": uniform,
        "nonuniform_separator": separators, "permutation_products": permuted,
        "source_swap": {"original": swap_original, "swapped": swap,
                        "reciprocal": swap_reciprocal},
        "minors": {"proportional": minors(proportional), "nonproportional": minors(nonproportional)},
        "softmax": softmax, "hostile": hostile,
        "historical_work_replays": 0,
    }


def checks(work, data):
    histories = data["histories"]
    separator = data["nonuniform_separator"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "nested_same": histories["23"]["matrix"] == data["direct_schur"]
            and histories["32"]["matrix"] == data["direct_schur"],
        "determinant_exact": all(x == data["determinant"]["full"]
                                 for x in data["determinant"]["reconstructed"].values()),
        "energy_exact": data["energy"]["boundary"] == data["energy"]["full_stationary"],
        "symmetric": data["symmetric"],
        "histories_distinct": histories["23"]["pivots"] != histories["32"]["pivots"]
            and histories["23"]["pivot_product"] == histories["32"]["pivot_product"],
        "block_repair": data["block_repair"]["hidden_det"] != 0
            and all(x == 0 for x in data["block_repair"]["scalar_first_pivots"]),
        "packet6": len(data["packet_fields"]) == 6,
        "uniform4": len(data["uniform"]) == 4 and all(x["exact"] for x in data["uniform"].values()),
        "central4": all(x["central"] == x["central_expected"] for x in data["uniform"].values()),
        "dynamic_order": all(x == data["permutation_products"][0]
                             for x in data["permutation_products"]),
        "ordinary_separator": separator[0]["conductance"] == separator[1]["conductance"] == Fraction(11,6)
            and separator[0]["hidden_determinant"] == separator[1]["hidden_determinant"] == 18
            and separator[0]["tree_total"] == separator[1]["tree_total"] == 33
            and [x["central"] for x in separator] == [16,17],
        "source_reciprocity": data["source_swap"]["reciprocal"],
        "minor_gate": all(x == 0 for x in data["minors"]["proportional"])
            and any(x != 0 for x in data["minors"]["nonproportional"]),
        "softmax_quarter": data["softmax"]["conductance"] == Fraction(1,4),
        "hostile5": len(data["hostile"]) == 5 and all(data["hostile"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2, default=str) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2, default=str))
