#!/usr/bin/env python3
"""Typed higher-Chow and exceptional-cycle interface for Theory 240."""
from __future__ import annotations

import argparse
import json

from theory240_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def pin(key, locator):
    directory = MIRROR / key
    return {
        "paper": key,
        "read_only_path": str(directory.relative_to(ROOT.parent)),
        "source_tar_sha256": file_digest(directory / "source.tar"),
        "locator": locator,
    }


def build(write=False):
    specialization = load("theory240-specialization.json")
    enriched = load("theory240-enriched-boundary.json")
    semistable = load("theory240-semistable.json")
    wall = load("theory240-wall-funnel.json")

    sources = {
        "Bloch_cycle_and_regulator_degree": pin(
            "math-9910113v1",
            "source/main.tex:464-573,641-658",
        ),
        "specialization_and_K_elevator": pin(
            "1704.04779v2",
            "source/Kelevator082418.tex:878-1029,1344-1392,1438-1705",
        ),
        "explicit_plane_arrangement_cycles": pin(
            "1809.05633",
            "source/Limits_and_Singularities_of_Normal_Functions.tex:145-174,275-331,384-397,464-516,1135-1208",
        ),
        "spread_and_higher_normal_function_guard": pin(
            "math-0611333v1",
            "AJ2.tex:233-258,315-329,1091-1121,1178-1212",
        ),
        "improper_face_alternative_complex": pin(
            "2311.07567v2",
            "source/main.tex:90-149,181-183,801-838",
        ),
        "normal_function_singularity_guard": pin(
            "0803.3365v1",
            "source/recovered.tex:450-498",
        ),
        "identity_component_Neron_guard": pin(
            "0910.0662v1",
            "source/neron.tex:227-269,2713-2752,2791-2794",
        ),
    }

    exceptional = semistable["ExceptionalPlaneCandidate"]
    result = seal({
        "schema": "Theory240-higher-cycle-interface-v1",
        "parents": {
            "specialization": specialization["digest"],
            "enriched_boundary": enriched["digest"],
            "semistable": semistable["digest"],
            "wall_funnel": wall["digest"],
        },
        "source_pins": sources,
        "coefficient_and_degree_guard": {
            "coefficient_ring": "Q",
            "higher_Chow_regulator": "CH^p(X,r)_Q -> H_D^(2p-r)(X,Q(p))",
            "ordinary_target": "CH^2(X0)_Q -> H^4(X0,Q(2))",
            "localization_boundary": "partial: CH^3(U,1)_Q -> CH^2(X0)_Q",
            "source_regulator": "CH^3(U,1)_Q -> H_D^5(U,Q(3))",
            "residue_target": "the boundary/residue, not the source regulator itself, has codimension two and twist Q(2)",
            "rejected_shortcut": "CH^2(U,1) has Deligne degree 3 and its divisor boundary lies in CH^1(X0), not CH^2(X0)",
            "integral_nonclaim": "none of the cited higher-cycle interfaces supplies the required integral statement",
        },
        "carrier_separator": {
            "external_localization": {
                "carrier": "CH^3(U,1)_Q",
                "map": "partial: CH^3(U,1)_Q -> CH^2(X0)_Q",
                "role": "an open-family higher cycle may have an ordinary codimension-two vertical divisor on the special fibre",
            },
            "internal_SNC_weight_minus_one": {
                "carrier": "CH^2(C,1)_Q for C=D1 intersect D2",
                "map": "the ell=1 term in the motivic/higher-Chow descent complex for the SNC fibre",
                "role": "a gluing homotopy on the double locus contributing to H_M^4(X0,Q(2))",
            },
            "degree_zero_prelog": {
                "carrier": "ker(CH^2(D1)_Q plus CH^2(D2)_Q -> CH^2(C)_Q)",
                "candidate": "([Q_plus]-[Q_minus],0)",
                "role": "a componentwise ordinary cycle whose restrictions already cancel",
            },
            "nonidentification": "CH^3(U,1), CH^2(C,1), and the degree-zero prelog kernel are distinct typed carriers; an equality requires an explicit localization/descent construction",
        },
        "ExceptionalQDifferenceInterface": {
            "ambient_component": semistable["degree8_semistable_model"]["exceptional_component"],
            "double_locus": semistable["degree8_semistable_model"]["double_locus"],
            "raw_pairs": exceptional["raw_pairs"],
            "equations": exceptional["equations"],
            "component_dimension": exceptional["each_component"],
            "restriction_check": exceptional["double_locus_restriction"],
            "central_candidate": "epsilon_(b,c)=[Q_plus,b,c]-[Q_minus,b,c] in CH^2(D1)_Q",
            "prelog_status": "epsilon_(b,c) restricts to zero on C, so (epsilon_(b,c),0) passes the degree-zero prelog compatibility test",
            "deck_sign": exceptional["deck_action"],
            "primitive_candidate_rank": exceptional["primitive_transverse_rank"],
            "pushdown": exceptional["pushdown"],
            "boundary_lift_contract": {
                "needed_object": "an integral codimension-two swept carrier Z_(b,c) in the punctured total model",
                "needed_function": "g_(b,c) in k(Z_(b,c))^* whose complete vertical divisor, after closure and exceptional corrections, is epsilon_(b,c)",
                "if_verified": "(Z_(b,c),g_(b,c)) defines a z^3(U,1) term and its localization boundary has the desired Q_plus-Q_minus component",
                "current_status": "not constructed",
            },
            "naive_ratio_falsifier": "on the locus ell_1b=ell_2c=0 the equation factors into Q_plus union Q_minus; (x-T^4)/(x+T^4) is therefore not, without a separate integral sweep and normalization calculation, a rational function producing the required Bloch precycle",
            "nonclaims": [
                "epsilon_(b,c) is nonzero in Chow",
                "the 49 epsilon classes are independent",
                "epsilon_(b,c) is the boundary of a Bloch higher cycle",
                "the candidate realizes the rank-49 deck-sign vanishing packet",
            ],
        },
        "BoundaryCleanLimitBifurcation": {
            "boundary_branch": {
                "hypothesis": "Xi_star in CH^3(U,1)_Q has a nonzero localization boundary epsilon in CH^2(X0)_Q",
                "gain": "epsilon is an ordinary central codimension-two candidate",
                "cost": "Xi_star is not the restriction of a class in CH^3(total,1)_Q; a cohomologically visible residue generally gives a singular admissible normal function",
                "limit_guard": "admissibility alone supplies neither a canonical invariant-Jacobian limit nor extension to the identity-component Neron model",
            },
            "clean_limit_branch": {
                "strong_hypothesis": "Xi_star extends to Xi in CH^3(total,1)_Q on the regular model",
                "consequence": "its localization boundary is zero and the clean limit is the Abel-Jacobi image of motivic specialization",
                "weaker_hypothesis": "vanishing cohomological residue suffices for zero normal-function singularity, even if a Chow-level boundary remains regulator-invisible",
                "receiver": "Ext^1_MHS(Q,ker(T-I)) before semistable cover; ker(T^kappa-I) is larger after killing semisimple monodromy and must not be silently substituted",
            },
            "separator": "one unqualified arrow cannot simultaneously certify a cohomologically nonzero ordinary boundary and the clean extendable-limit theorem",
        },
        "BlochAdmissibilityContract": {
            "CH3_precycle_shape": "sum_alpha (Z_alpha,g_alpha), with every Z_alpha codimension two in U",
            "face_condition": "closures of graph cycles meet every cubical face properly",
            "closedness": "sum_alpha div_Zalpha(g_alpha)=0 on U",
            "localization_boundary": "after moving and closure on a regular model, the remaining vertical divisor lies on X0 and represents partial(Xi_star)",
            "SNC_condition": "closures and their divisors must meet D1, D2, C, and deeper strata properly",
            "tame_symbol_condition": "all horizontal, exceptional, and double-stratum tame-symbol terms cancel, not only the displayed Q_plus-Q_minus term",
            "CH2C1_gluing_shape": "a separate sum_beta (S_beta,h_beta) on C, with S_beta divisors on C and sum div(h_beta)=0, satisfying the simplicial differential in the SNC descent complex",
            "improper_face_guard": "Bolbachan's Lambda complex accepts certain improper intersections, but the comparison with Bloch's complex is conjectural in general and cannot discharge this contract",
            "complete_spread_guard": "a complete boundary-closed spread need not exist; fibrewise formulas do not create one",
        },
        "native_debt": [
            "construct an integral swept carrier Z_(b,c) rather than the reducible central union Q_plus union Q_minus",
            "compute the full divisor of g_(b,c), including horizontal and exceptional components",
            "verify cubical face admissibility after moving and closure",
            "verify every tame-symbol and SNC-stratum cancellation",
            "decide whether the construction belongs to the external CH^3(U,1) boundary branch or the internal CH^2(C,1) gluing branch",
            "prove nonzero Chow class, rank, and comparison with the deck-sign vanishing realization",
            "compute the regulator residue and normal-function singularity before asserting any LMHS limit",
        ],
        "status": {
            "AdmissibleHigherChowCycle": "conditional typed interface only; no Bloch cycle has been constructed",
            "exceptional_Q_difference": "explicit degree-zero prelog candidate only",
            "source_backed": "degree, localization, motivic specialization, admissibility, singularity, and clean-limit implications",
            "native_unfilled": "producer, face admissibility, tame symbols, nontriviality, rank, and realization comparison",
        },
        "hard_discharges": [],
        "automatic_promotions": 0,
    })

    checks = {
        "four_parents_valid": all(valid_digest(parent) for parent in (specialization, enriched, semistable, wall)),
        "seven_sources_pinned": len(sources) == 7 and all(len(row["source_tar_sha256"]) == 64 for row in sources.values()),
        "boundary_type_CH3_to_CH2": result["coefficient_and_degree_guard"]["localization_boundary"] == "partial: CH^3(U,1)_Q -> CH^2(X0)_Q",
        "gluing_type_CH2C1": result["carrier_separator"]["internal_SNC_weight_minus_one"]["carrier"].startswith("CH^2(C,1)"),
        "three_carriers_separated": len(result["carrier_separator"]) == 4 and "distinct typed carriers" in result["carrier_separator"]["nonidentification"],
        "exceptional_64_to_49": result["ExceptionalQDifferenceInterface"]["raw_pairs"] == 64 and result["ExceptionalQDifferenceInterface"]["primitive_candidate_rank"] == 49,
        "boundary_lift_unconstructed": result["ExceptionalQDifferenceInterface"]["boundary_lift_contract"]["current_status"] == "not constructed",
        "boundary_limit_separated": "cannot simultaneously" in result["BoundaryCleanLimitBifurcation"]["separator"],
        "seven_native_debts": len(result["native_debt"]) == 7,
        "conditional_status": result["status"]["AdmissibleHigherChowCycle"].startswith("conditional"),
        "no_hard_discharge": not result["hard_discharges"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-higher-cycle-panel-v1",
        "result_digest": result["digest"],
    }, checks)

    if write:
        write_json(ROOT / "theory240-higher-cycle.json", result)
        write_json(ROOT / "theory240-higher-cycle-computation-panel.json", panel)
        (ROOT / "theory240-higher-cycle.md").write_text(
            "# Theory 240 higher-cycle and exceptional-boundary interface\n\n"
            "Three carriers are now separated. An ordinary codimension-two localization boundary "
            "comes from `CH^3(U,1) -> CH^2(X0)`. The weight-minus-one gluing term of the SNC "
            "motivic complex is instead `CH^2(C,1)` on the double locus. Finally, "
            "`[Q_+]-[Q_-]` is presently a degree-zero prelog candidate: its two restrictions to "
            "`C` agree, but no swept integral carrier or rational function with that complete "
            "vertical divisor has been constructed.\n\n"
            "The nonzero-boundary and clean-limit branches are also distinct. A total-space lift "
            "has zero localization boundary and admits the pinned motivic limit comparison; a "
            "cohomologically visible nonzero boundary generally yields a singular admissible "
            "normal function. Face properness, divisor closure, all tame-symbol cancellations, "
            "nontriviality, rank 49, and comparison with the deck-sign vanishing packet remain "
            "native debt. Authority is conditional and `automatic_promotions=0`.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "external_boundary": result["coefficient_and_degree_guard"]["localization_boundary"],
        "internal_gluing": result["carrier_separator"]["internal_SNC_weight_minus_one"]["carrier"],
        "candidate_rank": result["ExceptionalQDifferenceInterface"]["primitive_candidate_rank"],
        "promotions": result["automatic_promotions"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
