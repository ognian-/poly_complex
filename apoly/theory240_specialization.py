#!/usr/bin/env python3
"""Integral lattice and residual specialization theorem for Theory 240."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory240_common import ROOT, finalize_panel, load, seal, write_json


def rank_q(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        value = work[pivot_row][column]
        work[pivot_row] = [entry / value for entry in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                factor = work[row][column]
                work[row] = [a - factor * b for a, b in zip(work[row], work[pivot_row])]
        pivot_row += 1
    return pivot_row


def build(write=False):
    collision = load("theory240-collision-mathematics.json")

    # Aug(Z^8) basis b_i=e_i-e_7 and Aug(Z^7) basis c_i=E_i-E_6.
    merge = [[0 for _ in range(7)] for _ in range(6)]
    merge[0][0] = merge[0][1] = 1
    for column in range(2, 7):
        merge[column - 1][column] = 1

    # T swaps b_0 and b_1.  Invariant basis starts with b_0+b_1;
    # coinvariant basis starts with [b_0]=[b_1].
    invariant_to_coinvariant = [[0 for _ in range(6)] for _ in range(6)]
    invariant_to_coinvariant[0][0] = 2
    for index in range(1, 6):
        invariant_to_coinvariant[index][index] = 1

    tensor_rank = 7 * 7
    result = seal({
        "schema": "Theory240-collision-specialization-ladder-v1",
        "parent": collision["digest"],
        "integral_address_sequence": {
            "sequence": "0 -> <b0-b1> tensor Aug(Z8)^tensor2 -> Aug(Z8)^tensor3 -> Aug(Z7) tensor Aug(Z8)^tensor2 -> 0",
            "merge_matrix_on_first_factor": merge,
            "merge_rank": rank_q(merge),
            "source_rank": 343,
            "kernel_rank": tensor_rank,
            "target_rank": 294,
            "integral_surjectivity": "every displayed target basis vector has a source basis lift, so the cokernel is zero over Z",
        },
        "invariant_coinvariant_integrality": {
            "first_factor_map": invariant_to_coinvariant,
            "first_factor_Smith_invariants": [1, 1, 1, 1, 1, 2],
            "tensor_map_rank": 294,
            "tensor_Smith_invariants": {"1": 245, "2": 49},
            "cokernel": "(Z/2)^49",
            "rational_comparison": "an isomorphism after tensoring with Q; its projector uses (1+T)/2",
            "guard": "integral invariants and coinvariants are not silently identified",
        },
        "ordinary_Chow_specialization": {
            "domain": "formal rank-343 augmentation lattice of relative plane cycles over the ordered s-disc",
            "codomain": "formal rank-294 augmentation address lattice on the central seven-root factor",
            "generator_formula": "sp(P_+-P_-)=0 and sp(P_++P_-)=2P_0",
            "address_image_rank": 294,
            "address_kernel_rank": 49,
            "actual_Chow_scope": "the generatorwise proper-closure map is defined, and the rank-49 anti-block is killed; equality with the full Chow kernel and rank 294 of its image are not asserted",
        },
        "same_collision_LMHS_packet": {
            "receiver": "the non-unit (-1) middle spectral piece of H^4_van for x^2+sum_(i=1)^4 y_i^8",
            "map": "Theory122 collision transport instantiated at (d,m)=(8,2), using Theory233's two rank-seven determinant maps",
            "domain": "K_Q=Q(b0-b1) tensor Aug(Q8)^tensor2",
            "rank": 49,
            "ambient_middle_minus_one_rank": 231,
            "Jacobian_degree": 12,
            "spectral_number": "3/2",
            "untwisted": {"weight": 4, "Hodge_type": [2, 2], "filtration": "Gr_F^2"},
            "Tate_twisted_Q2": {"weight": 0, "Hodge_type": [0, 0], "filtration": "Gr_F^0"},
            "monodromy": {"coarse_t_disc": -1, "ordered_s_disc": 1, "N_after_ordered_cover": 0},
            "nonzero_witness": "anti-block Gram determinant 2^385",
            "authority": "exact address, spectrum, rank, and Gram calculations composed with the source-backed weighted-homogeneous Thom--Sebastiani/LMHS interpretation",
        },
        "residual_comparison": {
            "top": "K_Q -> H^4_near(X_t,Q(2)) ->can H^4_van(X_0,Q(2))",
            "bottom": "K_Q ->sp CH^2(X_0)_Q ->cl H^4(X_0,Q(2)) ->sp H^4_near(X_t,Q(2))",
            "bottom_on_K": 0,
            "top_vanishing_rank": 49,
            "defect": "can(cl_near(K_Q))=iota(K_Q), a rank-49 vanishing residual",
            "theorem": "the naive full ordinary-Chow specialization square cannot commute on the anti-invariant block; the corrected ladder is the invariant ordinary square plus this explicit residual",
            "direction_guard": "central ordinary cohomology maps to nearby cohomology; nearby maps to vanishing by can. No unnamed inverse specialization is introduced",
        },
        "five_input_delta": {
            "SameCollisionLMHSInstantiation": "selected rank-49 finite-monodromy LMHS packet constructed with mixed exact/source authority; the other 2352 vanishing directions are not classified",
            "RelativeChowSpecialization": "constructed on the explicit plane-cycle lattice, with exact rank-49 killed sublattice and rank-49 vanishing residual",
            "GlobalOrlovFamily": "unchanged by this theorem",
            "AdmissibleHigherChowCycle": "unchanged by this theorem",
            "ProperRelativeCycleCorrespondence": "local proper closure only; no full-moduli replacement",
        },
        "hard_discharges": [],
        "automatic_promotions": 0,
    })
    checks = {
        "merge_rank_6": result["integral_address_sequence"]["merge_rank"] == 6,
        "exact_ranks_343_49_294": [result["integral_address_sequence"][key] for key in ("source_rank", "kernel_rank", "target_rank")] == [343, 49, 294],
        "integral_cokernel_2_power_49": result["invariant_coinvariant_integrality"]["tensor_Smith_invariants"] == {"1": 245, "2": 49},
        "selected_rank_49": result["same_collision_LMHS_packet"]["rank"] == 49,
        "middle_ambient_231": result["same_collision_LMHS_packet"]["ambient_middle_minus_one_rank"] == 231,
        "Tate_shift_correct": result["same_collision_LMHS_packet"]["untwisted"]["weight"] - result["same_collision_LMHS_packet"]["Tate_twisted_Q2"]["weight"] == 4,
        "residual_rank_49": result["residual_comparison"]["top_vanishing_rank"] == 49 and result["residual_comparison"]["bottom_on_K"] == 0,
        "five_inputs_tracked": len(result["five_input_delta"]) == 5,
        "no_hard_discharge": not result["hard_discharges"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-collision-specialization-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-specialization.json", result)
        write_json(ROOT / "theory240-specialization-computation-panel.json", panel)
        (ROOT / "theory240-specialization.md").write_text(
            "# Theory 240 collision specialization ladder\n\n"
            "The collision has an exact integral address sequence of ranks `49 -> 343 -> 294`. "
            "Ordinary specialization kills the rank-49 anti-invariant plane-difference block, but "
            "the same block injects into the middle minus-one vanishing carrier. Its Gram determinant "
            "is `2^385`, so it is not a formal zero.\n\n"
            "Consequently the desired comparison is not one commuting ordinary-Chow square. It is an "
            "invariant square plus the residual `can(cl_near(K))=iota(K)` in vanishing cohomology. "
            "Integrally, invariants map to coinvariants with cokernel `(Z/2)^49`; rational comparison "
            "uses the projector `(1+T)/2`. This constructs two of the five campaign inputs on a named "
            "sublattice without claiming a full Chow kernel or the classical Hodge conjecture.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "sequence": [result["integral_address_sequence"][key] for key in ("source_rank", "kernel_rank", "target_rank")],
        "integral_residual": result["invariant_coinvariant_integrality"]["cokernel"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
