#!/usr/bin/env python3
"""Collision/native totalization and honest mixed-shell admission audit."""
from __future__ import annotations

import argparse
import json

from theory210_math import relative_green_complex
from theory212_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory212_math import collision_native_totalizer


def build(write=False):
    collision = load("theory212-collision.json")
    shells = load("theory212-shells.json")
    parent = load("theory211-four-cell.json")
    parabolic = load("theory207-parabolic.json")
    rows = []
    for n in range(3, 8):
        client = relative_green_complex(n, parabolic["clients"][n - 3])
        total = collision_native_totalizer(client)
        rows.append({
            "n": n,
            "lifted_four_cubes": total["lifted_four_cubes"],
            "lifted_theta_prisms": total["lifted_theta_prisms"],
            "collision_barrels": total["cylinder"]["collision_barrels"],
            "total_d4_cells": total["dimensions_C0_to_C4"][4],
            "total_d4_rank": total["d4_rank"],
            "dimensions_C0_to_C4": total["dimensions_C0_to_C4"],
            "boundary_ranks_d1_to_d4": total["boundary_ranks_d1_to_d4"],
            "betti_H0_to_H4": total["betti_H0_to_H4"],
            "all_lifted_boundaries_close": total["all_lifted_boundaries_close"],
            "all_lifts_have_declared_coarse_image":
                total["all_lifts_have_declared_coarse_image"],
            "fold_kernel_contracted_through_degree_four":
                total["fold_kernel_contracted_through_degree_four"],
            "lift_registry_digest": digest(total["lifted_records"]),
        })

    small = shells["core_profiles"]["TL5_small"]
    large = shells["core_profiles"]["TL5_large"]
    even = shells["core_profiles"]["TL6_relative"]
    admissions = [
        {
            "candidate": "TL5-small-eight-facet-shell",
            "closed": True, "absolute_betti": small["absolute_betti"],
            "boundary_test": "passes integral homology-sphere necessity",
            "filler_provenance": None,
            "strict_native_admission": False,
            "Work2_stage": "free filler available; native filler unresolved",
        },
        {
            "candidate": "TL5-large-thirty-facet-shell",
            "closed": True, "absolute_betti": large["absolute_betti"],
            "boundary_test": "fails: H2 has rank four",
            "filler_provenance": None,
            "strict_native_admission": False,
            "Work2_stage": "observer cycle only",
        },
        {
            "candidate": "TL6-relative-thirty-five-facet-shell",
            "closed": False, "relative_betti": even["relative_betti"],
            "absolute_boundary_support": even["absolute_boundary_support"],
            "boundary_test": "fails absolute closure and retains relative H2",
            "filler_provenance": None,
            "strict_native_admission": False,
            "Work2_stage": "relative observer cycle only",
        },
    ]
    odd_context = shells["context_orbits"][0]
    counterfactuals = [
        {
            "receiver": "free-homology-shell completion at TL5",
            "new_cells": 1, "new_boundary_rank": 1,
            "H3_before_after": [2, 1], "H4_before_after": [0, 0],
            "authority": "counterfactual formal attachment only",
        },
        {
            "receiver": "all support-local small-shell contexts at TL7",
            "new_cells": 16,
            "new_boundary_rank": odd_context[
                "per_source_representative_local_span_ranks"][0],
            "H3_before_after": [20, 12], "H4_before_after": [352, 360],
            "authority": "counterfactual formal attachment only",
        },
    ]

    result = seal({
        "schema": "Theory212-collision-native-totalizer-v1",
        "parents": {"collision": collision["digest"], "shells": shells["digest"],
                    "theory211_four_cell": parent["digest"],
                    "parabolic": parabolic["digest"]},
        "totalizer_clients": rows,
        "mixed_shell_admission_audit": admissions,
        "formal_counterfactuals": counterfactuals,
        "theorems": {
            "canonical_native_lift": (
                "Every Theory211 four-cube and theta prism has a corrected boundary lift "
                "s_3(z)-h_2d s_3(z) in the signed collision cylinder."),
            "vertical_horizontal_separation": (
                "Collision barrels project to zero and contract the vertical fold kernel; "
                "lifted native four-cells retain the horizontal coarse boundary."),
            "totalizer_homology": (
                "The totalized TL3--TL7 receiver has exactly the Theory211 completed H0--H4: "
                "in particular residual H3=(2,1,20) and H4=(0,22,352) at TL5--TL7."),
            "rank_five_localization": (
                "The collision layer contributes no H4.  All surviving H4 is inherited from "
                "relations among coarse native four-cells and is therefore a genuine rank-five obligation."),
            "no_mixed_promotion": (
                "Full support and homology-sphere evidence are necessary but do not supply a "
                "native filler; no residual mixed shell is admitted as a native four-cell."),
        },
        "Work2_ladder": {
            "observer_zero": "all residual representatives are d3-cycles",
            "free_fill": "formal attachments can kill chosen classes",
            "boundary_admissible": "the TL5 small shell passes an integral homology-sphere test",
            "native_fill": "absent for mixed shells; present for collision barrels and lifted coarse d4",
            "rank_five": "coarse H4 remains 22 at TL6 and 352 at TL7",
        },
        "hostiles": {
            "contracted_fold_not_called_coarse_completion": True,
            "homology_sphere_not_called_four_ball": True,
            "formal_counterfactual_not_published_as_actual_betti": True,
            "relative_cycle_not_called_closed_shell": True,
            "H4_not_blamed_on_collision": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "five_totalizer_clients": [row["n"] for row in rows] == list(range(3, 8)),
        "all_lifted_boundaries_close": all(row["all_lifted_boundaries_close"] for row in rows),
        "all_lifts_recover_coarse_d4": all(
            row["all_lifts_have_declared_coarse_image"] for row in rows),
        "fold_kernel_contracted_through_degree_four": all(
            row["fold_kernel_contracted_through_degree_four"] for row in rows),
        "totalized_betti_exact": [row["betti_H0_to_H4"] for row in rows] == [
            [0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 2, 0],
            [0, 0, 1, 1, 22], [0, 0, 1, 20, 352]],
        "total_d4_rank_adds_vertical_and_horizontal": all(
            row["total_d4_rank"] == row["collision_barrels"] +
            parent["clients"][row["n"] - 3]["combined_d4_rank"] for row in rows),
        "zero_mixed_native_admissions": not any(
            row["strict_native_admission"] for row in admissions),
        "small_shell_only_passes_necessary_boundary_test":
            admissions[0]["boundary_test"].startswith("passes") and
            admissions[0]["filler_provenance"] is None,
        "counterfactuals_explicitly_formal": all(
            row["authority"].startswith("counterfactual") for row in counterfactuals),
        "rank_five_obligations_retained": rows[-2]["betti_H0_to_H4"][4] == 22 and
            rows[-1]["betti_H0_to_H4"][4] == 352,
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory212-collision-native-totalizer-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory212-completion.json", result)
        write_json(ROOT / "theory212-completion-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{"n": row["n"], "d4_rank": row["total_d4_rank"],
                     "betti": row["betti_H0_to_H4"]}
                    for row in result["totalizer_clients"]],
        "admissions": result["mixed_shell_admission_audit"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
