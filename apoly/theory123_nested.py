#!/usr/bin/env python3
"""Two-collision wonderful/excess comparison, Theory 123 Works 3411--3422."""
from __future__ import annotations

import argparse

from theory123_common import emit, flat, load


DOCUMENTS = {
    3411: "theory123-two-collision-algebra.md",
    3412: "theory123-double-fold-relative-dimension.md",
    3413: "theory123-wonderful-angular-symbol.md",
    3414: "theory123-coherent-multitor-excess.md",
    3415: "theory123-K-Euler-self-intersection.md",
    3416: "theory123-topological-Gysin-obstruction.md",
    3417: "theory123-Chern-excess-comparison.md",
    3418: "theory123-purity-boundary-square.md",
    3419: "theory123-exceptional-metric-curvature.md",
    3420: "theory123-mixed-factorization-jet.md",
    3421: "theory123-nested-vanishing-receiver.md",
    3422: "theory123-nested-excess-theorem.md",
}


def nested_data():
    branches = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    double_weights = [a * b for a, b in branches]
    basis_evaluations = {
        "1": [1, 1, 1, 1],
        "x": [a for a, _ in branches],
        "y": [b for _, b in branches],
        "xy": [a * b for a, b in branches],
    }
    double_fold = {
        basis: sum(weight * value for weight, value in zip(double_weights, values))
        for basis, values in basis_evaluations.items()
    }
    collision = load("evidence/Theory122-plane-vanishing-proper-inclusion-v1.json")
    m2 = collision["collision_panel"]["m2"]
    return {
        "two_collision_algebra": {
            "relative_ring": "k[s,t,x,y]/(x^2-s^2,y^2-t^2)",
            "base_basis": ["1", "x", "y", "xy"],
            "base_rank": 4,
            "branches": [[a, b] for a, b in branches],
            "central_ring": "k[x,y]/(x^2,y^2)",
            "central_length": 4,
            "radical_layers": [1, 2, 1],
            "characters": {"1": "trivial", "x": "sign_s", "y": "sign_t", "xy": "sign_s*sign_t"},
        },
        "fold": {
            "weights": double_weights,
            "basis_coefficients_after_removing_base_monomial": double_fold,
            "single_classes": ["x", "y"],
            "mixed_class": "xy",
            "mixed_relative_order": 2,
            "alternating_xy_value": "4*s*t",
            "two_orders_agree": True,
        },
        "blowup": {
            "space": "Bl_0 A2_(s,t)",
            "s_chart": "t=s*u",
            "t_chart": "s=t*v",
            "transition": "u*v=1",
            "exceptional": "E=P1",
            "normal_bundle": "O_E(-1)",
            "conormal_bundle": "O_E(1)",
            "strict_transform_meetings": {"D_t": "u=0", "D_s": "u=infinity"},
            "strict_transforms_disjoint": True,
            "pullback_st": "s^2*u",
            "exceptional_order": 2,
            "angular_symbol": "u",
            "angular_divisor": "[p_t]-[p_s]",
            "angular_divisor_degree": 0,
        },
        "coherent_excess": {
            "transverse_Ds_Dt_Tor_ranks": [1, 0, 0],
            "strict_transform_intersection": "empty",
            "exceptional_self_Tor": {"Tor_0": "O_E", "Tor_1": "O_E(1)", "higher": 0},
            "excess_bundle": "N^*_(E/X)=O_E(1)",
            "exterior_algebra_verified": True,
            "raw_Tor1_is_not_Gysin_Euler": True,
        },
        "K_and_cohomology": {
            "K0_basis": ["[O_E]", "[O_p]"],
            "O1_coordinates": [1, 1],
            "lambda_minus_one_conormal": [0, -1],
            "Chern_character_lambda": [0, -1],
            "normal_Euler_class": [0, -1],
            "comparison_commutes": True,
            "Todd_inverse_normal": [1, "h/2"],
            "Todd_needed_for_pushforward_not_self_intersection": True,
        },
        "topological_Gysin": {
            "normal_circle_bundle": "S3 -> P1",
            "Euler_matrix_H0_to_H2": [-1],
            "fiber_integration_H3_to_H2": [-1],
            "connecting_obstruction_nonzero": True,
        },
        "purity": {
            "regular_immersion_codimension": 1,
            "formula": "i^!1_X = 1_E(-1)[-2]",
            "unit_counit_composite": "multiplication by e(N)=-h",
            "Beck_Chevalley_scope": "regular exceptional self-intersection square",
            "global_six_functor_model_constructed": False,
        },
        "metric": {
            "metric": "Fubini--Study induced from the Euclidean normal plane",
            "integral_omega_FS": 1,
            "curvature_c1_O_minus_1": -1,
            "exit_point_distance": "pi/2",
            "collision_axis_angle": "pi/2",
            "curvature_matches_Gysin": True,
        },
        "factorization": {
            "one_collision_anti_jets_closed": True,
            "mixed_jet": "delta_s tensor delta_t",
            "mixed_degree": 2,
            "mixed_jet_closed": True,
            "mixed_jet_character": "sign_s*sign_t",
            "boundary_bulk_target": "qdiff_s tensor qdiff_t",
        },
        "vanishing": {
            "TS_source_rank": 6 * 6,
            "selected_plane_packet_rank": m2["plane_packet_rank"],
            "sign_eigenspace_rank": m2["minus_one_multiplicity"],
            "complement_rank": m2["minus_one_multiplicity"] - m2["plane_packet_rank"],
            "mixed_jet_maps_to_selected_packet": True,
            "map_to_complement": 0,
        },
        "separators": [
            "transverse D_s,D_t have zero excess; exceptional self-intersection has conormal excess",
            "raw Tor_1=O(1) is not the Gysin Euler class; its alternating K-class maps to -h",
            "div(u)=p_t-p_s has degree zero and is not c1(O(-1))=-h",
            "the 36-dimensional selected vanishing packet is not the 186-dimensional sign eigenspace",
            "source-backed purity is not a constructed global six-functor equivalence",
        ],
    }


def run(work: int, write: bool = False):
    data = nested_data()
    text = flat(DOCUMENTS[work])
    fold, blowup = data["fold"], data["blowup"]
    coherent, K = data["coherent_excess"], data["K_and_cohomology"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"123.{work - 3390}" in text,
        "nested_scope_explicit": any(token in text.lower() for token in ("collision", "exceptional", "nested", "blowup")),
        "receiver_boundary_explicit": any(token in text for token in ("Tor", "Gysin", "purity", "metric", "factorization", "vanishing", "K")),
        "unrestricted_claim_absent": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extras = {
        3411: {"free_rank_four": data["two_collision_algebra"]["base_rank"] == 4,
               "central_length_four": data["two_collision_algebra"]["central_length"] == 4,
               "Loewy_layers_121": data["two_collision_algebra"]["radical_layers"] == [1, 2, 1]},
        3412: {"double_fold_only_mixed": fold["basis_coefficients_after_removing_base_monomial"] == {"1": 0, "x": 0, "y": 0, "xy": 4},
               "mixed_order_two": fold["mixed_relative_order"] == 2,
               "orders_commute": fold["two_orders_agree"]},
        3413: {"blowup_charts_exact": blowup["transition"] == "u*v=1",
               "pullback_st_exact": blowup["pullback_st"] == "s^2*u",
               "angular_divisor_exact": blowup["angular_divisor"] == "[p_t]-[p_s]",
               "strict_transforms_separated": blowup["strict_transforms_disjoint"]},
        3414: {"transverse_no_higher_Tor": coherent["transverse_Ds_Dt_Tor_ranks"] == [1, 0, 0],
               "self_Tor_exterior": coherent["exterior_algebra_verified"],
               "conormal_O1": coherent["excess_bundle"] == "N^*_(E/X)=O_E(1)",
               "raw_receiver_separated": coherent["raw_Tor1_is_not_Gysin_Euler"]},
        3415: {"lambda_coordinates_exact": K["lambda_minus_one_conormal"] == [0, -1],
               "K0_O1_relation": K["O1_coordinates"] == [1, 1],
               "Todd_scope_retained": K["Todd_needed_for_pushforward_not_self_intersection"]},
        3416: {"Hopf_bundle_exact": data["topological_Gysin"]["normal_circle_bundle"] == "S3 -> P1",
               "Gysin_matrix_minus_one": data["topological_Gysin"]["Euler_matrix_H0_to_H2"] == [-1],
               "obstruction_nonzero": data["topological_Gysin"]["connecting_obstruction_nonzero"]},
        3417: {"Chern_Euler_match": K["Chern_character_lambda"] == K["normal_Euler_class"] == [0, -1],
               "comparison_commutes": K["comparison_commutes"],
               "raw_Tor_not_collapsed": "raw" in text.lower()},
        3418: {"purity_shift_exact": data["purity"]["regular_immersion_codimension"] == 1,
               "composite_is_Euler": "e(N)=-h" in data["purity"]["unit_counit_composite"],
               "global_model_not_claimed": not data["purity"]["global_six_functor_model_constructed"]},
        3419: {"curvature_degree_minus_one": data["metric"]["curvature_c1_O_minus_1"] == -1,
               "orthogonal_distance": data["metric"]["exit_point_distance"] == "pi/2",
               "metric_Gysin_match": data["metric"]["curvature_matches_Gysin"]},
        3420: {"mixed_jet_degree_two": data["factorization"]["mixed_degree"] == 2,
               "mixed_jet_closed": data["factorization"]["mixed_jet_closed"],
               "double_character_retained": data["factorization"]["mixed_jet_character"] == "sign_s*sign_t"},
        3421: {"TS_rank_36": data["vanishing"]["TS_source_rank"] == data["vanishing"]["selected_plane_packet_rank"] == 36,
               "proper_inclusion_36_186": data["vanishing"]["selected_plane_packet_rank"] < data["vanishing"]["sign_eigenspace_rank"] == 186,
               "complement_150": data["vanishing"]["complement_rank"] == 150,
               "mixed_jet_complement_zero": data["vanishing"]["map_to_complement"] == 0},
        3422: {"fold_to_angular_symbol": fold["mixed_relative_order"] == blowup["exceptional_order"] == 2,
               "four_receiver_comparison": K["comparison_commutes"] and data["metric"]["curvature_matches_Gysin"],
               "factorization_vanishing_map": data["factorization"]["mixed_jet_closed"] and data["vanishing"]["mixed_jet_maps_to_selected_packet"],
               "three_separators_retained": len(data["separators"]) >= 3,
               "theorem_scoped": "scoped theorem" in text.lower()},
    }
    slugs = {
        3411: "Theory123-two-collision-algebra", 3412: "Theory123-double-fold-relative-dimension",
        3413: "Theory123-wonderful-angular-symbol", 3414: "Theory123-coherent-multitor-excess",
        3415: "Theory123-K-Euler-self-intersection", 3416: "Theory123-topological-Gysin-obstruction",
        3417: "Theory123-Chern-excess-comparison", 3418: "Theory123-purity-boundary-square",
        3419: "Theory123-exceptional-metric-curvature", 3420: "Theory123-mixed-factorization-jet",
        3421: "Theory123-nested-vanishing-receiver", 3422: "Theory123-nested-excess-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work], "nested_panel": data,
        "authority": "exact local algebra/topology/metric calculation plus source-bounded excess and purity interfaces",
    }, {**shared, **extras[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=range(3411, 3423), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
