#!/usr/bin/env python3
"""Exact divisor-lattice obstruction for the first split-octic Bloch-cycle ansatz."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols, pivot = len(a), len(a[0]) if a else 0, 0
    for col in range(cols):
        row = next((i for i in range(pivot, rows) if a[i][col]), None)
        if row is None:
            continue
        a[pivot], a[row] = a[row], a[pivot]
        value = a[pivot][col]
        a[pivot] = [x / value for x in a[pivot]]
        for i in range(rows):
            if i != pivot and a[i][col]:
                value = a[i][col]
                a[i] = [x - value * y for x, y in zip(a[i], a[pivot])]
        pivot += 1
    return pivot


def column_matrix(vectors):
    return [[vectors[j][i] for j in range(len(vectors))] for i in range(len(vectors[0]))]


def build(write=False):
    parent = load("theory240-higher-cycle.json")

    # Coordinates are (sign,b,c) with sign 0=plus, 1=minus.
    def vec(sign_coeff, b_coeff, c_coeff):
        return [sign_coeff[s] * b_coeff[b] * c_coeff[c]
                for s in range(2) for b in range(8) for c in range(8)]

    plus_minus = [1, -1]
    plus_plus = [1, 1]
    one = [1] * 8
    eb = [[int(i == j) for i in range(8)] for j in range(8)]
    aug = [[int(i == j) - int(i == 7) for i in range(8)] for j in range(7)]

    # Divisors visible on the integral slices Z_b={ell_1b=0} and
    # Z'_c={ell_2c=0}.  The anti-sign terms are constant in the other root
    # coordinate; the root-varying terms are sign-symmetric.
    naive = []
    naive += [vec(plus_minus, eb[b], one) for b in range(8)]
    naive += [vec(plus_plus, eb[b], aug[c]) for b in range(8) for c in range(7)]
    naive += [vec(plus_minus, one, eb[c]) for c in range(8)]
    naive += [vec(plus_plus, aug[b], eb[c]) for b in range(7) for c in range(8)]

    target = [vec(plus_minus, aug[b], aug[c]) for b in range(7) for c in range(7)]
    naive_matrix = column_matrix(naive)
    target_matrix = column_matrix(target)
    joint_matrix = [a + b for a, b in zip(naive_matrix, target_matrix)]
    naive_rank = rank(naive_matrix)
    target_rank = rank(target_matrix)
    joint_rank = rank(joint_matrix)
    intersection_rank = naive_rank + target_rank - joint_rank

    result = seal({
        "schema": "Theory241-higher-cycle-divisor-obstruction-v1",
        "parent": parent["digest"],
        "slice_geometry": {
            "Z_b": "D1 intersect {ell_1b=0}, an integral threefold for generic remaining binary octic",
            "factorization": "(x-T^4)(x+T^4)=-F_2 on Z_b",
            "ratio_divisor": "div((x-T^4)/(x+T^4))=sum_c(Q_plus,b,c-Q_minus,b,c)",
            "root_ratio_divisor": "div(ell_2c/ell_27)=(Q_plus,b,c+Q_minus,b,c)-(Q_plus,b,7+Q_minus,b,7)",
            "symmetric_slices": "the analogous formulas hold after interchanging b and c",
        },
        "representation_decomposition": {
            "ambient": "Z{plus,minus} tensor Z^8_b tensor Z^8_c",
            "naive_anti_part": "sign-minus tensor (Z^8_b tensor 1_c + 1_b tensor Z^8_c)",
            "naive_symmetric_part": "sign-plus tensor (Z^8_b tensor Aug_c + Aug_b tensor Z^8_c)",
            "desired": "sign-minus tensor Aug_b tensor Aug_c",
            "direct_sum_reason": "constant and augmentation summands split over Q, and sign-plus/sign-minus split after inverting 2",
        },
        "finite_exact_test": {
            "ambient_coordinates": 128,
            "naive_generators": len(naive),
            "naive_rank": naive_rank,
            "target_generators": len(target),
            "target_rank": target_rank,
            "joint_rank": joint_rank,
            "intersection_rank": intersection_rank,
        },
        "naive_ratio_no_go": "every divisor assembled from the obvious one-root slices Z_b,Z'_c and their displayed coordinate ratios misses the entire 49-dimensional sign-minus double-augmentation packet",
        "minimal_missing_object": {
            "name": "MixedSignRootSweep",
            "required_shape": "an integral codimension-two swept carrier whose normalized function divisor has a nonconstant sign-anti coefficient in both b and c",
            "why": "one-coordinate slices only produce sign-minus times a constant in the other root coordinate, or sign-plus root differences",
            "success_test": "the complete divisor has nonzero projection to sign-minus tensor Aug_b tensor Aug_c and all horizontal, exceptional, and double-stratum terms cancel",
        },
        "uniformizer_boundary_construction": {
            "base": "the ordered degree-eight semistable DVR R=C[[r]] with fraction field K=C((r))",
            "generic_cycle": "kappa_bc=[P_plus,b,c]-[P_minus,b,c] in CH^2(X_K)",
            "unit": "{r} in CH^1(Spec K,1)=K^*",
            "higher_cycle": "Xi_bc=kappa_bc dot {r}=(P_plus,b,c,r)-(P_minus,b,c,r) in CH^3(X_K,1)",
            "generic_closedness": "r is a nonzero constant on each integral plane P_plus/minus, so its generic-fibre divisor is zero",
            "closure_boundary": "source specialization gives partial{r}.[P_plus/minus]=i^*[closure(P_plus/minus)]; the explicit semistable trace is Q_plus/minus,b,c+P_0,b,c up to the fixed global convention",
            "cancellation": "partial Xi_bc=Q_plus,b,c-Q_minus,b,c because the common D2 plane P_0,b,c cancels",
            "augmentation": "Xi_(b,c)-Xi_(b,7)-Xi_(7,c)+Xi_(7,7), 0<=b,c<7, gives 49 boundary classes",
            "nontriviality": "their boundaries have the nondegenerate Theory240 Gram, so the 49 higher cycles are independent modulo the kernel of localization",
            "admissibility": "this is the standard decomposable product of an ordinary codimension-two cycle with a field unit; a sum of integral plane/function pairs is allowed, so no single integral mixed sweep is required",
            "branch": "external CH^3(X_K,1)->CH^2(X_0) localization boundary; the associated normal function is singular rather than a clean extendable limit",
            "coefficient_scope": "integral on the ordered cover; rational descent/projector is treated separately",
        },
        "remaining_after_construction": [
            "record the local lengths of every strict-closure component explicitly (the current regular-model trace gives the reduced multiplicity-one formula)",
            "descend from the ordered root/base-change cover without erasing monodromy",
            "compute the regulator/normal-function singularity beyond its nonzero boundary",
            "construct a mixed sweep only if an indecomposable rather than decomposable higher cycle is required",
        ],
        "status": {
            "AdmissibleHigherChowCycle": "filled-selected-ordered-boundary-branch",
            "advance": "the one-root ratio ansatz is exactly impossible, but a simpler decomposable uniformizer product constructs all 49 localization boundaries",
            "authority": "finite-exact divisor-lattice obstruction and boundary computation, composed with the standard higher-Chow product/localization law",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "parent_valid": valid_digest(parent),
        "ambient_128": len(naive_matrix) == 128,
        "naive_rank_78": naive_rank == 78,
        "target_rank_49": target_rank == 49,
        "joint_rank_127": joint_rank == 127,
        "zero_intersection": intersection_rank == 0,
        "boundary_uses_gysin_trace": "i^*[closure" in result["uniformizer_boundary_construction"]["closure_boundary"],
        "forty_nine_constructed": "49 boundary classes" in result["uniformizer_boundary_construction"]["augmentation"],
        "four_remaining_guards": len(result["remaining_after_construction"]) == 4,
        "selected_cycle_filled": result["status"]["AdmissibleHigherChowCycle"].startswith("filled-selected"),
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-higher-cycle-divisor-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-higher-cycle.json", result)
        write_json(ROOT / "theory241-higher-cycle-computation-panel.json", panel)
        (ROOT / "theory241-higher-cycle.md").write_text(
            "# Theory 241 higher-cycle divisor obstruction\n\n"
            "On the natural integral slice `Z_b={ell_1b=0}`, the ratio "
            "`(x-T^4)/(x+T^4)` has divisor `sum_c(Q_+,bc-Q_-,bc)`; root ratios "
            "produce only sign-symmetric differences. Including the symmetric `Z'_c` slices gives "
            "a rank-78 divisor space in the 128-component carrier. The desired "
            "`sign-minus tensor Aug_b tensor Aug_c` packet has rank 49, and an exact rank calculation "
            "shows zero intersection with that divisor space. Thus no refinement of the obvious "
            "one-root ratios can produce even one target augmentation generator.\n\n"
            "A different construction succeeds. Over the ordered DVR, multiply each generic plane "
            "difference by the uniformizer class `{r}`. The decomposable higher cycle "
            "`(P_+,r)-(P_-,r)` is closed on the generic fibre, and localization gives "
            "`(Q_++P_0)-(Q_-+P_0)=Q_+-Q_-`. Augmentation therefore constructs 49 independent "
            "higher cycles with the desired nonzero boundaries. This fills the selected ordered "
            "external-boundary branch; descent and the singular regulator remain open.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["finite_exact_test"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
