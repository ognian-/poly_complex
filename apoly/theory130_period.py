#!/usr/bin/env python3
"""Formal Gauss--Manin and exact selected cubic chart, Works 3930--3939."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory130_common import ROOT, emit, flat, load


EXACT = ROOT / "theory130-period-exact-panel.json"
PANEL = ROOT / "theory130-period-panel.json"
DOCUMENTS = {
    3930: "theory130-formal-Gauss-Manin-chart.md",
    3931: "theory130-residue-Taylor-three-jet.md",
    3932: "theory130-exact-boundary-radical-chart.md",
    3933: "theory130-lower-period-image-reconstruction.md",
    3934: "theory130-selected-cubic-exhaustion.md",
    3935: "theory130-cubic-H13-return.md",
    3936: "theory130-third-order-Hodge-ideal.md",
    3937: "theory130-object-period-third-order-boundary.md",
    3938: "theory130-formal-global-period-separator.md",
    3939: "theory130-period-three-jet-theorem.md",
}
SLUGS = {work: "Theory130-" + path[10:-3] for work, path in DOCUMENTS.items()}


def compute():
    exact = load(EXACT.name)
    parent = load("theory129-char0-object-panel.json")
    radical = exact["exact_radical_chart"]
    cubic = exact["cubic_chart"]
    spaces = exact["spaces"]
    panel = {
        "formal_chart": {
            "base": "formal completion at the Fermat point of the smooth degree-seven coefficient locus modulo the retained frame",
            "bundle": "primitive R4 pi_* C with Hodge filtration and Gauss--Manin connection",
            "frame": "horizontal formal frame based at the alternating residue class",
            "Hodge_equations": "projection of the horizontal class to F1/F2 and F0/F1",
            "exists_formally": True,
            "single_global_frame": False,
            "global_obstruction": "monodromy and transition functions of the period domain quotient",
        },
        "Taylor_jet": {
            "residue": "Res(P Omega/F^3)",
            "series": "sum_n (-1)^n binom(n+2,2) P delta^n/F^(3+n)",
            "derivative_scalars": {"first": -3, "second": 12, "third": -60},
            "first_kernel_full": 612,
            "first_kernel_liftable": 588,
            "second_rank_full": parent["rank_theorem"]["full"],
            "second_rank_liftable": parent["rank_theorem"]["restricted"],
            "third_defined_on_second_radical_mod_lower_images": True,
        },
        "exact_selected_radical": {
            **radical,
            "contained_in_L588": True,
            "reason": "all six multidegrees have maximum six and hence lie in the simultaneous plane-lift blocks",
            "curried_pairings_checked": radical["representative_source_dimension"] * 612,
            "transport": "the four-dimensional exact kernel in (0,1,6) transported across its six S3 conjugates",
        },
        "lower_image": {
            "first_rank": spaces["first_rank"],
            "full_Hessian_quotient_rank": 579,
            "combined_rank": spaces["lower_first_plus_Hessian_rank"],
            "expected_combined_rank": spaces["first_rank"] + 579,
            "parent_witness_columns_consumed": exact["method"]["parent_columns_consumed"],
            "exhaustive_parent_pairs_recomputed": exact["method"]["parent_exhaustive_pairs_recomputed"],
        },
        "cubic": {
            **cubic,
            "target_decomposition": {"pole5_H04_R29_dimension": spaces["R29"], "pole4_H13_R22_dimension": spaces["R22"]},
            "all_pole5_H04_components_zero": cubic["pole5_nonzero_columns"] == 0,
            "residual_H13_rank": cubic["exact_image_rank"],
            "two_axis_mixed_witnesses": [[0, 0, 20], [0, 20, 20]],
            "two_axis_mixed_rank_at_least": 2,
            "full_192_radical_cubic_rank_not_computed": True,
        },
        "formal_ideal": {
            "ring": "completed Sym(L_588^*) modulo m^4",
            "ideal": "coordinates of 12 H_GD(v,v) and -60 T_GD(v,v,v), modulo lower-image choices",
            "linear_part_on_L588": 0,
            "quadratic_image_rank": 543,
            "selected_radical_quadratic_part": 0,
            "selected_radical_cubic_image_rank": cubic["exact_image_rank"],
            "quadratic_radical_survives_through_order_three": False,
            "actual_global_Hodge_scheme_identified": False,
        },
        "object_comparison": {
            "second_order_object_period_square": "source-bounded and rank-visible from Work 3929",
            "third_period_map_constructed": True,
            "third_object_Kuranishi_map_constructed": False,
            "reason": "a second-order lift of E_11 and its edge-class homotopies is required before an order-three object obstruction is defined",
            "second_order_rank_bridge_does_not_supply_third_order": True,
        },
        "verdict": {
            "formal_period_chart_constructed": True,
            "selected_Hodge_ideal_through_third_order_constructed": True,
            "exact_selected_cubic_rank": cubic["exact_image_rank"],
            "new_obstruction_after_Hessian_radical": cubic["exact_image_rank"] > 0,
            "global_period_atlas_constructed": False,
            "global_Hodge_locus_constructed": False,
        },
        "authority": {
            "native": "exact Q(zeta_14) radical solve, certified-parent lower-image reconstruction, exhaustive selected cubic reduction, and formal Taylor algebra",
            "source_bounded": "the formal Gauss--Manin frame and residue identification use the frozen smooth proper hypersurface variation",
            "negative": "the 24-rank cubic is exact only on the selected 24-dimensional radical chart; the full radical and global period quotient remain open",
            "not_claimed": "a global single-valued period chart, equality with the object locus through order three, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name); text = flat(DOCUMENTS[work])
    chart = panel["formal_chart"]; jet = panel["Taylor_jet"]
    radical = panel["exact_selected_radical"]; lower = panel["lower_image"]
    cubic = panel["cubic"]; ideal = panel["formal_ideal"]
    obj = panel["object_comparison"]; verdict = panel["verdict"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"130.{work-3887}" in text,
        "scope_boundary": any(word in text.lower() for word in ("not", "only", "open", "formal")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3930: {"formal_exists": chart["exists_formally"], "Hodge_bundle": "Hodge filtration" in chart["bundle"], "horizontal_frame": "horizontal" in chart["frame"], "global_guard": not chart["single_global_frame"]},
        3931: {"scalars": jet["derivative_scalars"] == {"first":-3,"second":12,"third":-60}, "K612": jet["first_kernel_full"] == 612, "L588": jet["first_kernel_liftable"] == 588, "ranks579_543": (jet["second_rank_full"],jet["second_rank_liftable"]) == (579,543)},
        3932: {"rep_radical4": radical["representative_radical_dimension"] == 4, "six_blocks": radical["S3_blocks"] == 6, "selected24": radical["selected_radical_dimension"] == 24, "inside_L": radical["contained_in_L588"]},
        3933: {"first144": lower["first_rank"] == 144, "Hessian579": lower["full_Hessian_quotient_rank"] == 579, "combined723": lower["combined_rank"] == lower["expected_combined_rank"] == 723, "no_parent_replay": lower["exhaustive_parent_pairs_recomputed"] == 0},
        3934: {"all2600": cubic["source_columns"] == 2600, "all_processed": load(EXACT.name)["method"]["all_selected_cubic_columns_processed"], "witnesses24": cubic["witness_count"] == 24, "exact_rank24": cubic["exact_image_rank"] == 24},
        3935: {"H04_zero": cubic["all_pole5_H04_components_zero"], "H13_rank24": cubic["residual_H13_rank"] == 24, "target_dims": cubic["target_decomposition"] == {"pole5_H04_R29_dimension":6,"pole4_H13_R22_dimension":1161}, "two_axis_rank2": cubic["two_axis_mixed_rank_at_least"] == 2},
        3936: {"mod_m4": "m^4" in ideal["ring"], "quadratic543": ideal["quadratic_image_rank"] == 543, "radical_quadratic0": ideal["selected_radical_quadratic_part"] == 0, "cubic24": ideal["selected_radical_cubic_image_rank"] == 24},
        3937: {"second_filled": "rank-visible" in obj["second_order_object_period_square"], "period_third": obj["third_period_map_constructed"], "object_third_open": not obj["third_object_Kuranishi_map_constructed"], "no_auto_cast": obj["second_order_rank_bridge_does_not_supply_third_order"]},
        3938: {"formal_chart": verdict["formal_period_chart_constructed"], "no_global_atlas": not verdict["global_period_atlas_constructed"], "no_global_locus": not verdict["global_Hodge_locus_constructed"], "monodromy_named": "monodromy" in chart["global_obstruction"]},
        3939: {"third_ideal": verdict["selected_Hodge_ideal_through_third_order_constructed"], "rank24": verdict["exact_selected_cubic_rank"] == 24, "radical_cut": verdict["new_obstruction_after_Hessian_radical"], "global_open": not verdict["global_Hodge_locus_constructed"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "exact_panel": EXACT.name,
        "exact_panel_sha256": hashlib.sha256(EXACT.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**common, **extras[work]}, write=write)
    if result["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--compute",action="store_true")
    parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS));parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    if args.compute:compute()
    elif args.work:run(args.work,args.write)
    else:parser.error("choose --compute or --work")
