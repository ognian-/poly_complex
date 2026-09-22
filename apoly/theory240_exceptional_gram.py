#!/usr/bin/env python3
"""Exact exceptional-plane intersection lattice on the semistable component."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory240_common import ROOT, finalize_panel, load, seal, write_json


def rank(matrix):
    work = [[Fraction(x) for x in row] for row in matrix]
    r, rows, cols = 0, len(work), len(work[0]) if work else 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if work[i][c]), None)
        if pivot is None: continue
        work[r], work[pivot] = work[pivot], work[r]
        p = work[r][c]; work[r] = [x / p for x in work[r]]
        for i in range(rows):
            if i != r and work[i][c]:
                q = work[i][c]; work[i] = [x - q * y for x, y in zip(work[i], work[r])]
        r += 1
    return r


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def kron(left, right):
    return [[left[i // len(right)][j // len(right[0])] * right[i % len(right)][j % len(right[0])]
             for j in range(len(left[0]) * len(right[0]))]
            for i in range(len(left) * len(right))]


def augmentation_basis(n=8):
    return [[int(i == j) - int(i == n - 1) for j in range(n - 1)] for i in range(n)]


def raw_pair(first, second):
    shared = int(first[0] == second[0]) + int(first[1] == second[1])
    return {0: 2, 1: -14, 2: 98}[shared]


def build(write=False):
    semistable = load("theory240-semistable.json")
    collision = load("theory240-collision-mathematics.json")
    indices = [(b, c) for b in range(8) for c in range(8)]
    raw = [[raw_pair(i, j) for j in indices] for i in indices]
    b8 = augmentation_basis()
    basis = kron(b8, b8)
    gram = multiply(transpose(basis), multiply(raw, basis))
    i_plus_j = [[int(i == j) + 1 for j in range(7)] for i in range(7)]
    target = [[128 * x for x in row] for row in kron(i_plus_j, i_plus_j)]

    # Geometry behind the three raw entries.  Distinct labels in both factors
    # meet at one transverse T != 0 point for each equal sign and are empty for
    # opposite signs, hence 2.  With one shared label, the two same-sign excess
    # intersections are -3 and the two opposite-sign intersections have length
    # four, hence -3-3-4-4=-14.  The complete-intersection identities
    # sum_b D_bc=sum_c D_bc=0 force the diagonal to be -7(-14)=98.
    result = seal({
        "schema": "Theory240-exceptional-plane-Gram-theorem-v1",
        "parents": {"semistable": semistable["digest"], "collision": collision["digest"]},
        "carrier": "D1={x^2+F1+F2-T^8=0} in P(4,1,1,1,1,1)",
        "generators": "D_bc=[Q_plus,b,c]-[Q_minus,b,c], 0<=b,c<8",
        "complete_intersection_relations": {
            "row": "sum_b D_bc=0 because each signed sum is [x plus/minus T^4=0] dot [ell_2c=0]=4h^2",
            "column": "sum_c D_bc=0 by the symmetric identity",
            "independent_relation_count": 15,
            "quotient_rank": 49,
        },
        "raw_intersections": {
            "no_shared_root": 2,
            "one_shared_root": -14,
            "same_pair": 98,
            "derivation": {
                "no_shared": "two transverse same-sign points and no opposite-sign point",
                "one_shared": "two same-sign excess intersections of degree -3 and two opposite-sign length-four intersections",
                "diagonal": "forced by either row or column complete-intersection relation",
            },
            "matrix_formula": "2(8I_8-J_8) tensor (8I_8-J_8)",
        },
        "augmentation_Gram": {
            "basis": "(e_b-e_7) tensor (e_c-e_7), 0<=b,c<7",
            "formula": "128(I_7+J_7) tensor (I_7+J_7)",
            "rank": rank(gram),
            "determinant": "2^385",
            "agrees_with_generic_anti_plane_block": gram == target,
        },
        "strict_transform_trace": {
            "base_change": "t=r^8, so the labelled roots are u0 plus/minus r^4 v0",
            "exceptional_intersection": "the weighted strict transforms meet D1 in Q_plus/minus (up to the global sign convention)",
            "D2_component": "both labelled planes limit to the same P_0bc, so their difference is zero on D2",
            "double_locus": "the Q_plus and Q_minus restrictions agree, so the component packet is prelog compatible",
        },
        "theorem": "the 49 exceptional differences are nonzero and independent in rational cohomology (hence in rational Chow modulo homological equivalence), and their specialization Gram is exactly the generic rank-49 anti-plane Gram",
        "comparison_authority": "intersection lattice finite-exact; identification as the cycle-class specialization of the labelled generic closures uses standard source-scoped specialization compatibility on the constructed regular model",
        "input_delta": {
            "RelativeChowSpecialization": "filled on the selected integral rank-49 labelled sublattice, rationally after the semistable comparison",
            "SameCollisionLMHSInstantiation": "already filled; now linked to a nondegenerate exceptional algebraic packet",
        },
        "remaining": [
            "integral saturation and possible torsion beyond the displayed lattice",
            "extension from the selected rank-49 sublattice to arbitrary codimension-two cycles",
            "a wall-crossing producer reaching nonsplit generic octics",
        ],
        "hard_discharges": [], "automatic_promotions": 0,
    })
    row_sums = [sum(row) for row in raw]
    checks = {
        "parent_digests": len(result["parents"]["semistable"]) == len(result["parents"]["collision"]) == 64,
        "raw_64_by_64": len(raw) == 64 and all(len(row) == 64 for row in raw),
        "row_relations": row_sums == [0] * 64,
        "raw_rank49": rank(raw) == 49,
        "basis_64_by_49": len(basis) == 64 and len(basis[0]) == 49,
        "Gram_formula_exact": gram == target,
        "Gram_rank49": result["augmentation_Gram"]["rank"] == 49,
        "diagonal_512": gram[0][0] == 512,
        "generic_Gram_matches": collision["cycle_monodromy"]["anti_block_Gram"] == "128(I_7+J_7)^tensor2",
        "determinant_exponent_385": collision["cycle_monodromy"]["anti_block_Gram_determinant_exponent"] == 385,
        "three_remaining_guards": len(result["remaining"]) == 3,
        "no_hard_discharge": not result["hard_discharges"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory240-exceptional-Gram-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory240-exceptional-gram.json", result)
        write_json(ROOT / "theory240-exceptional-gram-computation-panel.json", panel)
        (ROOT / "theory240-exceptional-gram.md").write_text(
            "# Theory 240 exceptional-plane Gram theorem\n\n"
            "On the exceptional component, the 64 signed surface differences have 15 row/column "
            "relations and an exact rank-49 intersection lattice. Distinct pairs give the raw "
            "intersection table `2,-14,98` according as they share zero, one, or two root labels. "
            "Consequently the augmentation Gram is exactly `128(I7+J7)^tensor2`, with determinant "
            "`2^385`: the same matrix as the generic anti-plane block. The strict-transform chart "
            "identifies these surfaces as the specialization of the labelled generic differences. "
            "This fills relative Chow specialization on the selected rank-49 sublattice, not for "
            "arbitrary Hodge classes or across the nonsplit wall.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "raw_rank": result["augmentation_Gram"]["rank"],
                      "formula": result["augmentation_Gram"]["formula"],
                      "matches": result["augmentation_Gram"]["agrees_with_generic_anti_plane_block"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
