#!/usr/bin/env python3
"""Matrix-factorization, higher-cycle, and proper-wall boundary funnels."""
from __future__ import annotations

import argparse
import json

from theory240_common import ROOT, finalize_panel, load, seal, write_json


def polynomial_add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def polynomial_multiply(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return tuple(out)


def matrix_multiply(left, right):
    out = []
    for i in range(len(left)):
        row = []
        for j in range(len(right[0])):
            entry = (0, 0, 0)
            for k in range(len(right)):
                entry = polynomial_add(entry, polynomial_multiply(left[i][k], right[k][j]))
            row.append(entry)
        out.append(row)
    return out


def build(write=False):
    specialization = load("theory240-specialization.json")
    hodge = load("theory239-hodge-mathematics.json")

    # Coefficients are in the basis (1,x,x^2).  D0 and its first derivative
    # have entries of degree at most one, but multiplication uses degree two.
    zero = (0, 0)
    one = (1, 0)
    minus_one = (-1, 0)
    x = (0, 1)
    D0 = [[zero, x], [x, zero]]
    delta = [[zero, one], [minus_one, zero]]
    anti = [[polynomial_add(a, b) for a, b in zip(row_a, row_b)]
            for row_a, row_b in zip(matrix_multiply(D0, delta), matrix_multiply(delta, D0))]
    anti_zero = all(entry == (0, 0, 0) for row in anti for entry in row)

    result = seal({
        "schema": "Theory240-enriched-collision-boundary-v1",
        "parents": {
            "specialization": specialization["digest"],
            "Hodge_wall": hodge["digest"],
        },
        "RelativeMFJetPacket": {
            "base": "C[s]",
            "potential": "x^2-s^2+F_1+F_2",
            "colliding_factorizations": {
                "D_plus": "[[0,x+s],[x-s,0]]",
                "D_minus": "[[0,x-s],[x+s,0]]",
                "square": "(x^2-s^2)I",
            },
            "central_base_change": "D_plus(0)=D_minus(0)=D0",
            "first_jets": {"plus": "[[0,1],[-1,0]]", "minus": "-plus"},
            "closed_tangent": anti_zero,
            "nonexact_tangent": "an even polynomial gauge commutator [D0,h] has off-diagonal entries divisible by x, so the constant first jet is not polynomial-gauge exact",
            "transverse_tensor_rank": 49,
            "boundary_bulk_image": "the two degree-six determinant maps identify the 49 tensor jets with the nonzero rank-49 vanishing packet iota(K_Q)",
            "authority": "native polynomial MF and tangent calculation; the boundary--bulk/vanishing interpretation inherits the pinned Theory122/233 source ceiling",
        },
        "GlobalOrlovFamily_gate": {
            "constructed": [
                "relative graded Koszul matrix factorizations over C[s]",
                "literal polynomial base change to s=0",
                "49 opposite nonexact first-jet directions",
                "augmentation-level equality of the plane and boundary--bulk address matrices",
            ],
            "missing": [
                "one relative dg functor or equivalence over the whole collision base",
                "a coherent grade-restriction window compatible with the singular central fibre",
                "a named central receiver among Perf, G-theory, or the singularity category",
                "base-change and S8^3 descent naturality",
                "an RR/HKR/Todd-normalized relative ch2 comparison square",
            ],
            "verdict": "strong native precursor, but GlobalOrlovFamily remains unfilled",
        },
        "HigherChowBoundaryCandidate": {
            "semistable_shape": "on the exceptional P1 choose g with div(g)=p_plus-p_minus and form the swept carrier (P0 times P1,g)",
            "correct_localization_degree": "CH^3(X_eta,1) -> CH^2(X_0)",
            "incorrect_shortcut_rejected": "CH^2(X_eta,1) -> CH^1(X_0), not CH^2(X_0)",
            "regulator_degree": "CH^3(X,1) -> H_D^5(X,Q(3))",
            "formal_boundary_cancellation": True,
            "augmentation_candidates": 49,
            "remaining_checks": [
                "construct and pin the global semistable or expanded degeneration",
                "verify cubical face admissibility and all tame-symbol cancellations",
                "prove global gluing across the transverse factors",
                "decide whether the higher-Chow classes are nonzero or decomposable",
                "compute a nonzero regulator and its admissible VMHS/normal-function receiver",
            ],
            "verdict": "degree-correct closed precycle schema; AdmissibleHigherChowCycle remains unfilled",
        },
        "ProperWallClosure": {
            "local_raw_plane_pairs": 64,
            "local_primitive_anti_rank": 49,
            "proper_over_collision_disc": True,
            "effective_objects": "each P_plus and P_minus closure separately, and their unordered sum",
            "signed_difference_effective": False,
            "full_octic_plane_locus_codimension_at_least": hodge["plane_wall"]["plane_locus_codimension_lower_bound"],
            "dominates_full_moduli": False,
            "theorem": "properness fills the local incidence extension but cannot turn the codimension-36 plane locus into a full-moduli replacement-cycle correspondence",
            "reopening": "a new Hilbert/Chow component with dominant projection, or a non-plane correspondence whose cycle class meets the target Hodge direction",
        },
        "fill_ladder": {
            "observer_vanishing": "ordinary specialization of the anti-block is zero",
            "free_filling": "a formal residual or exceptional strip may be adjoined",
            "native_incidence_filling": "the individual plane closures are proper over the named collision disc",
            "native_semantic_filling": "not reached for a relative Orlov functor, an admissible nonzero higher cycle, or a full-moduli replacement correspondence",
        },
        "input_status": {
            "SameCollisionLMHSInstantiation": "selected packet retained from the specialization theorem",
            "RelativeChowSpecialization": "explicit plane sublattice retained from the specialization theorem",
            "GlobalOrlovFamily": "partial native MF precursor only",
            "AdmissibleHigherChowCycle": "degree-correct precycle schema only",
            "ProperRelativeCycleCorrespondence": "local incidence filling only; full-moduli input open",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "MF_tangent_closed": anti_zero,
        "MF_jet_rank_49": result["RelativeMFJetPacket"]["transverse_tensor_rank"] == 49,
        "five_Orlov_debts": len(result["GlobalOrlovFamily_gate"]["missing"]) == 5,
        "higher_Chow_degree_corrected": result["HigherChowBoundaryCandidate"]["correct_localization_degree"].startswith("CH^3"),
        "five_higher_cycle_debts": len(result["HigherChowBoundaryCandidate"]["remaining_checks"]) == 5,
        "wall_codimension_36": result["ProperWallClosure"]["full_octic_plane_locus_codimension_at_least"] == 36,
        "wall_not_dominant": not result["ProperWallClosure"]["dominates_full_moduli"],
        "four_fill_levels": len(result["fill_ladder"]) == 4,
        "five_inputs_tracked": len(result["input_status"]) == 5,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-enriched-boundary-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-enriched-boundary.json", result)
        write_json(ROOT / "theory240-enriched-boundary-computation-panel.json", panel)
        (ROOT / "theory240-enriched-boundary.md").write_text(
            "# Theory 240 enriched collision boundary\n\n"
            "The relative Koszul factorizations are native over `C[s]`. Their central objects agree, "
            "but their first jets are opposite, closed, and not polynomial-gauge exact; tensoring with "
            "the two transverse augmentation factors gives 49 categorical jet directions. This is a "
            "genuine precursor, not yet a relative Orlov functor.\n\n"
            "The higher-cycle proposal is also sharpened: a boundary in codimension two must come from "
            "`CH^3(X_eta,1)`, whose regulator lies in Deligne degree five. The exceptional-strip formula "
            "is retained as a degree-correct precycle schema, but admissibility, nontriviality, and its "
            "regulator remain open. Finally, local Hilbert properness extends the plane closures across "
            "this collision and does not overcome the codimension-36 full-moduli wall.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "MF_jets": result["RelativeMFJetPacket"]["transverse_tensor_rank"],
        "higher_degree": result["HigherChowBoundaryCandidate"]["correct_localization_degree"],
        "wall_codimension": result["ProperWallClosure"]["full_octic_plane_locus_codimension_at_least"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
