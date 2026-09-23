#!/usr/bin/env python3
"""Exact finite checker for the Theory 244 C8 edge-pair/Chow packet.

The geometry that makes each D_mn an algebraic cycle and its row/column
relations integral is inherited from Theory 240.  This checker proves only
the finite incidence, lattice, Green-form, and Gram consequences.  It does
not identify a local vanishing cycle with a Chow class.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory241_common import ROOT, seal, write_json


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def tr(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    bt = tr(b)
    return [[sum((x * y for x, y in zip(row, col)), Q()) for col in bt]
            for row in a]


def kron(a, b):
    return [[x * y for x in ar for y in br]
            for ar in a for br in b]


def scale(a, x):
    return [[x * value for value in row] for row in a]


def sub(a, b):
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def inverse(a):
    n = len(a)
    rows = [list(a[i]) + eye(n)[i] for i in range(n)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if rows[i][col]), None)
        assert pivot is not None, ("singular", col)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        q = rows[col][col]
        rows[col] = [v / q for v in rows[col]]
        for i in range(n):
            if i == col:
                continue
            q = rows[i][col]
            if q:
                rows[i] = [x - q * y for x, y in zip(rows[i], rows[col])]
    return [row[n:] for row in rows]


def boundary_cycle(n=8):
    # Column m is the oriented edge e_m -> e_(m+1).
    return [[Q((i == m) - (i == (m + 1) % n)) for m in range(n)]
            for i in range(n)]


def select_first(n, count):
    return [[Q(i == j) for j in range(count)] for i in range(n)]


def root_basis(n=8):
    return [[Q((i == j) - (i == n - 1)) for j in range(n - 1)]
            for i in range(n)]


def build(write=False):
    n = 8
    one = [[Q(1) for _ in range(n)] for _ in range(n)]
    ident = eye(n)
    p = sub(ident, scale(one, Q(1, n)))
    b = boundary_cycle(n)
    l = mm(b, tr(b))
    green = sub(inverse([[l[i][j] + Q(1, n)
                          for j in range(n)] for i in range(n)]),
                scale(one, Q(1, n)))
    e = kron(b, b)
    raw = scale(kron(p, p), 128)
    edge_gram = mm(mm(tr(e), raw), e)
    laplace_tensor = scale(kron(l, l), 128)
    green_pullback = mm(mm(tr(e), kron(green, green)), e)
    first = select_first(n, n - 1)
    roots = root_basis(n)
    a = [[Q((i == j) + 1) for j in range(7)] for i in range(7)]
    raw_basis = kron(first, first)
    root_basis_tensor = kron(roots, roots)
    raw_basis_gram = mm(mm(tr(raw_basis), raw), raw_basis)
    root_basis_gram = mm(mm(tr(root_basis_tensor), raw), root_basis_tensor)
    expected_raw = scale(kron([[Q(8 * (i == j) - 1)
                                for j in range(7)] for i in range(7)],
                               [[Q(8 * (i == j) - 1)
                                 for j in range(7)] for i in range(7)]), 2)
    expected_root = scale(kron(a, a), 128)
    tree_edges = kron(select_first(n, 7), select_first(n, 7))
    tree_gram = mm(mm(tr(tree_edges), edge_gram), tree_edges)
    # In the root basis, the first seven consecutive edges are triangular.
    edge_to_root = [[Q((i == j) - (i == j + 1))
                     for j in range(7)] for i in range(7)]
    expected_tree = mm(mm(tr(kron(edge_to_root, edge_to_root)),
                          expected_root), kron(edge_to_root, edge_to_root))
    flipped = [row[:] for row in b]
    for row in flipped:
        row[0] = -row[0]
    changed_edge_gram = scale(kron(mm(tr(flipped), flipped), l), 128)
    checks = {
        "cycle_boundary_sums_zero": all(sum(row) == 0 for row in b)
        and all(sum(row) == 0 for row in tr(b)),
        "cycle_laplacian": l == mm(b, tr(b)),
        "green_support": mm(l, green) == p and mm(green, l) == p,
        "green_edge_pullback": mm(mm(tr(b), green), b) == p,
        "green_tensor_pullback": green_pullback == kron(p, p),
        "actual_edge_pair_gram": edge_gram == laplace_tensor,
        "raw_d_gram_integral": all(v.denominator == 1 for row in raw for v in row),
        "raw_basis_gram": raw_basis_gram == expected_raw,
        "root_basis_gram": root_basis_gram == expected_root,
        "tree_edge_gram": tree_gram == expected_tree,
        "one_edge_orientation_visible": changed_edge_gram != edge_gram,
        "global_orientation_hidden_by_gram":
            scale(kron(mm(tr(scale(b, -1)), scale(b, -1)), l), 128)
            == edge_gram,
        "not_raw_tight_frame": edge_gram != raw,
        "one_shared_edge_intersection": edge_gram[0][1] == -256,
        "both_adjacent_intersection": edge_gram[0][9] == 128,
        "edge_self_intersection": edge_gram[0][0] == 512,
    }
    assert all(checks.values()), checks
    result = seal({
        "schema": "Theory244-edgepair-C8-Chow-lattice-v1",
        "parent": "theory243-period-frame.json",
        "carrier": "64 actual exceptional Chow differences D_mn on weighted semistable D1",
        "edge_pair_cycle": "E_mn=D_mn-D_(m+1),n-D_m,(n+1)+D_(m+1),(n+1), indices mod 8",
        "mixed_corner_operator": "B tensor B on C1(C8) tensor C1(C8); not the total cellular boundary",
        "green_identity": "B^T L^+ B=P; 128(P tensor P)=128(B tensor B)^T(L^+ tensor L^+)(B tensor B)",
        "chow_edge_gram": "Gram(E)=128(L_C8 tensor L_C8)",
        "period_gram_shape": "J J*=pi^4/9216*(L_C8 tensor L_C8)",
        "rank": 49,
        "relation_rank": 15,
        "raw_D_span": {
            "presentation": "(Z^8/Z.1) tensor (Z^8/Z.1)",
            "basis_gram": "2(8I7-J7) tensor (8I7-J7)",
            "determinant_exponent_two": 301,
            "smith": {"2": 1, "16": 12, "128": 36},
        },
        "edge_pair_span": {
            "presentation": "Aug(Z^8) tensor Aug(Z^8)",
            "basis_gram": "128(I7+J7) tensor (I7+J7)",
            "determinant_exponent_two": 385,
            "smith": {"128": 36, "1024": 12, "8192": 1},
        },
        "inclusion": {
            "index": "2^42",
            "quotient": "(Z/8)^12 direct-sum Z/64",
            "conditional_guard": "raw D row/column complete-intersection relations hold integrally in the same Chow receiver",
        },
        "hostile_guards": [
            "the mixed corner is not the ordinary total chain boundary",
            "abstract labelled period/Chow packet isometry is not geometric Gauss-Manin map",
            "Hermitian period Gram is not Chow bilinear polarization",
            "root half-step phase, Tate twist and 2-primary ambient saturation remain",
        ],
        "authority": "finite exact with inherited actual Chow cycles and integral complete-intersection relations",
        "automatic_promotions": 0,
        "checks": checks,
    })
    if write:
        write_json(ROOT / "theory244-edgepair.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    packet = build(args.write)
    print(json.dumps({"digest": packet["digest"], "checks": packet["checks"],
                      "index": packet["inclusion"]["index"]}, indent=2))
