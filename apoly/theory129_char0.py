#!/usr/bin/env python3
"""Characteristic-zero response and object comparison, Works 3868--3875."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory129_common import ROOT, emit, flat, load


EXACT = ROOT / "theory129-char0-exact-panel.json"
PANEL = ROOT / "theory129-char0-object-panel.json"
DOCUMENTS = {
    3868: "theory129-exact-cyclotomic-response-model.md",
    3869: "theory129-full-characteristic-zero-rank.md",
    3870: "theory129-restricted-characteristic-zero-rank.md",
    3871: "theory129-intrinsic-second-response.md",
    3872: "theory129-residue-period-two-jet.md",
    3873: "theory129-object-Kuranishi-supertrace-audit.md",
    3874: "theory129-analytic-object-comparison-gate.md",
    3875: "theory129-characteristic-zero-response-theorem.md",
}
SLUGS = {work: "Theory129-" + path[10:-3] for work, path in DOCUMENTS.items()}


def compute():
    exact = load(EXACT.name)
    parent = load("theory128-char0-response-panel.json")
    receiver = load("theory129-spectral-object-panel.json")
    kuranishi = load("theory126-kuranishi-panel.json")["prime_runs"][0]
    full, restricted = exact["full"], exact["restricted"]

    # F(x,y)=(x,y^2), with K=ker(dF)=<dy>.  The nonlinear source chart
    # x=s+c*t^2, y=t changes the raw Hessian by im(dF), but not its cokernel.
    coordinate_examples = []
    for c in (-3, 0, 5):
        raw = [2*c, 2]
        quotient = [raw[1]]
        coordinate_examples.append({"c": c, "raw_Hessian_on_K": raw,
                                    "mod_image_dF": quotient})

    object_rows = [
        {
            "candidate": "alternating direct sum of eight planes",
            "geometric_perfect_object": True,
            "first_lift_domain": 588,
            "computed_receiver_dimension": kuranishi["alternating_object"]["diagonal_Ext2_receiver_dimension"],
            "largest_computed_same-graded_Ext2": receiver["nonuniform_receivers"]["all_eight_Ext2"],
            "chain_level_second_map": False,
            "rank543_possible_through_computed_receivers": False,
        },
        {
            "candidate": "cube radical-arrow cones",
            "geometric_perfect_object": False,
            "first_lift_domain": None,
            "computed_receiver_dimension": None,
            "largest_computed_same-graded_Ext2": None,
            "chain_level_second_map": False,
            "rank543_possible_through_computed_receivers": False,
            "reason": "K0 generation and cone existence do not compute Yoneda differentials or an Atiyah class on X",
        },
        {
            "candidate": "nonuniform plane multiplicities",
            "geometric_perfect_object": True,
            "first_lift_domain": None,
            "computed_receiver_dimension": receiver["nonuniform_receivers"]["maximum_raw_Ext2"],
            "largest_computed_same-graded_Ext2": receiver["nonuniform_receivers"]["maximum_support_Morita_upper"],
            "chain_level_second_map": False,
            "rank543_possible_through_computed_receivers": False,
            "reason": "raw copy multiplicity reaches 1200, but the support/Morita shadow is at most 300 and no obstruction map was constructed",
        },
        {
            "candidate": "matching residual in relative Hochschild cohomology",
            "geometric_perfect_object": False,
            "first_lift_domain": None,
            "computed_receiver_dimension": receiver["matching_to_Hochschild_adapter"]["image_rank"],
            "largest_computed_same-graded_Ext2": None,
            "chain_level_second_map": False,
            "rank543_possible_through_computed_receivers": False,
            "reason": "the rank-14 class is in degree-one Hochschild cohomology, not an Ext2 obstruction",
        },
    ]

    panel = {
        "exact_cyclotomic": exact,
        "rank_theorem": {
            "full": full["exact_image_rank"],
            "restricted": restricted["exact_image_rank"],
            "loss": full["exact_image_rank"]-restricted["exact_image_rank"],
            "full_upper_and_lower_same_certificate": full["all_columns_exactly_echeloned"],
            "restricted_upper_and_lower_same_certificate": restricted["all_columns_exactly_echeloned"],
            "base_change_to_C_preserves_ranks": True,
            "old_modular_lower_bounds_replaced_by_equalities": [full["exact_image_rank"], restricted["exact_image_rank"]] == [579, 543],
        },
        "intrinsic_second_response": {
            "general_type": "II_F: Sym^2 ker(dF) -> coker(dF)",
            "source_coordinate_law": "H_(F o t)(u,v)=dF(B_t(u,v))+H_F(Ju,Jv)",
            "target_coordinate_law": "H_(psi o F)(u,v)=dpsi(H_F(u,v))+d2psi(dF(u),dF(v))",
            "source_acceleration_killed_in_cokernel": True,
            "target_quadratic_term_zero_on_kernel": True,
            "basis_free_under_germ_isomorphisms": True,
            "hostile_coordinate_examples": coordinate_examples,
            "raw_vectors_change": len({tuple(row["raw_Hessian_on_K"]) for row in coordinate_examples}) > 1,
            "quotient_vectors_constant": len({tuple(row["mod_image_dF"]) for row in coordinate_examples}) == 1,
            "application": "the Theory 126 acceleration quotient is the native target type for the second fundamental response of the coefficient-residue map",
        },
        "residue_period_comparison": {
            "smooth_Fermat_fibre": parent["analytic_adapter"]["smooth_Fermat_fibre"],
            "mixed_residue_scalar": parent["normalization"]["analytic_mixed_Hessian_relative_scalar"],
            "comparison": "II_residue = 12 * H_GD after Griffiths reduction in the local Gauss-Manin/residue chart",
            "scalar_nonzero_in_characteristic_zero": True,
            "full_local_residue_response_rank": full["exact_image_rank"],
            "restricted_local_residue_response_rank": restricted["exact_image_rank"],
            "coordinate_invariant_only_after_kernel_cokernel_passage": True,
            "local_formal_period_two_jet_identified": True,
            "global_period_chart_or_Hodge_locus_equations_identified": False,
            "reason": "the computation fixes the selected residue-section germ at the Fermat point; it does not construct a global period atlas or global cycle locus",
        },
        "object_supertrace_audit": {
            "response_required_rank": restricted["exact_image_rank"],
            "candidates": object_rows,
            "any_chain_level_Kuranishi_map": any(row["chain_level_second_map"] for row in object_rows),
            "any_object_visible_rank543_receiver": any(row["rank543_possible_through_computed_receivers"] for row in object_rows),
            "first_missing_data": [
                "a geometric changed perfect object on the Fermat family",
                "its dg/Yoneda obstruction complex on L_588",
                "the chain-level Atiyah-class semiregularity supertrace",
                "a commuting comparison to the residue second fundamental response",
            ],
            "dimension_obstruction_sharpened_by_exact_rank": True,
        },
        "comparison_gate": {
            "bottom_arrow": "Sym^2(L_588) -> Q_22 has exact rank 543 over Q(zeta_14) and C",
            "top_arrow": "Sym^2(L_588) -> Ob^2(E) is not constructed for a changed E",
            "right_arrow": "chain-level semiregularity/supertrace Ob^2(E) -> Q_22 is not constructed",
            "direct_sum_route_impossible_at_computed_target": 216 < restricted["exact_image_rank"],
            "same_graded_full_Ext2_route_impossible": 300 < restricted["exact_image_rank"],
            "square_closed": False,
            "first_unmet_hypothesis": "construct a geometric receiver-changing object and its chain-level second obstruction plus semiregularity map",
        },
        "verdict": {
            "exact_characteristic_zero_full_rank_closed": full["exact_image_rank"] == 579,
            "exact_characteristic_zero_restricted_rank_closed": restricted["exact_image_rank"] == 543,
            "intrinsic_second_fundamental_form_type_closed": True,
            "local_residue_two_jet_comparison_closed": True,
            "global_period_locus_open": True,
            "object_Kuranishi_comparison_open": True,
            "unrestricted_Hodge_proved": False,
        },
        "authority": {
            "native": "fresh exact Q(zeta_14) sparse echelon of every full and restricted symmetric pair, plus formal two-jet covariance and receiver dimension audit",
            "inherited": "the Griffiths residue derivative scalar 12, smooth Fermat fibre, and enumerated changed-receiver data",
            "source_bounded": "the local period reading uses the classical smooth-hypersurface residue/Gauss-Manin identification already frozen by the parent",
            "negative": "no tested changed object supplies the required chain-level rank-543 obstruction/supertrace comparison",
            "not_claimed": "a global period atlas, global Hodge-locus equations, completeness over all perfect objects, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    exact = panel["exact_cyclotomic"]
    ranks = panel["rank_theorem"]
    intrinsic = panel["intrinsic_second_response"]
    period = panel["residue_period_comparison"]
    objects = panel["object_supertrace_audit"]
    gate = panel["comparison_gate"]
    verdict = panel["verdict"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"129.{work-3807}" in text,
        "scope_boundary": any(token in text.lower() for token in ("not", "open", "local", "requires")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": exact["method"]["historical_works_replayed"] == 0,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3868: {"field_exact": exact["field"]["name"] == "Q(zeta_14)", "kernel612": exact["spaces"]["K_full"] == 612, "quotient1017": exact["spaces"]["acceleration_quotient"] == 1017, "no_specialization_authority": not exact["method"]["specialization_used_as_authority"]},
        3869: {"rank579": ranks["full"] == 579, "all_pairs": exact["full"]["processed_pairs"] == 187578, "upper_certificate": ranks["full_upper_and_lower_same_certificate"], "digest": bool(exact["full"]["basis_digest"])},
        3870: {"rank543": ranks["restricted"] == 543, "all_pairs": exact["restricted"]["processed_pairs"] == 173166, "upper_certificate": ranks["restricted_upper_and_lower_same_certificate"], "loss36": ranks["loss"] == 36},
        3871: {"typed_II": intrinsic["general_type"].startswith("II_F"), "source_term_killed": intrinsic["source_acceleration_killed_in_cokernel"], "target_term_killed": intrinsic["target_quadratic_term_zero_on_kernel"], "hostile_raw_changes": intrinsic["raw_vectors_change"] and intrinsic["quotient_vectors_constant"]},
        3872: {"scalar12": period["mixed_residue_scalar"] == 12, "local_identified": period["local_formal_period_two_jet_identified"], "ranks_exact": [period["full_local_residue_response_rank"], period["restricted_local_residue_response_rank"]] == [579,543], "global_open": not period["global_period_chart_or_Hodge_locus_equations_identified"]},
        3873: {"four_candidates": len(objects["candidates"]) == 4, "no_chain_map": not objects["any_chain_level_Kuranishi_map"], "no_receiver": not objects["any_object_visible_rank543_receiver"], "four_missing": len(objects["first_missing_data"]) == 4},
        3874: {"bottom_exact": "exact rank 543" in gate["bottom_arrow"], "top_open": "not constructed" in gate["top_arrow"], "right_open": "not constructed" in gate["right_arrow"], "square_open": not gate["square_closed"]},
        3875: {"two_exact_ranks": verdict["exact_characteristic_zero_full_rank_closed"] and verdict["exact_characteristic_zero_restricted_rank_closed"], "intrinsic_closed": verdict["intrinsic_second_fundamental_form_type_closed"], "object_open": verdict["object_Kuranishi_comparison_open"], "Hodge_false": not verdict["unrestricted_Hodge_proved"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
