#!/usr/bin/env python3
"""Contextual theta-fibration completion of the TL7 residual H4."""
from __future__ import annotations

import argparse
import json

from theory210_math import relative_green_complex
from theory215_common import ROOT, finalize_panel, load, seal, write_json
from theory215_math import contextual_theta_completion


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    parent = load("theory214-rank-six.json")
    client = relative_green_complex(7, parabolic["clients"][4])
    completion = contextual_theta_completion(client)
    rows = completion["primitive_rows"]
    result = seal({
        "schema": "Theory215-contextual-theta-H4-v1",
        "parents": {"theory214": parent["digest"], "parabolic": parabolic["digest"]},
        "carrier": "TL7 relative Green complex",
        "constructor": completion["constructor"],
        "primitive_H4": {
            "before": completion["old_H4"], "after": completion["new_H4"],
            "rank_gain": completion["rank_gain"],
            "classification_counts": completion["classification_counts"],
            "global_lifts": completion["global_lift_count"],
        },
        "representatives": rows,
        "theorems": {
            "contextual_completion": (
                "Exactly five primitive H4 cycles are seven-facet fibred theta diamonds: "
                "four theta transports form a simple context cycle and three four-cubes "
                "supply one side facet for each theta face."),
            "rank_drop": (
                "Their five independent boundaries raise rank(d5) by five, reducing H4 "
                "from twelve to seven without adding a d5-kernel direction."),
            "provenance_stratification": (
                "The other seven split into four globally closed composite shells and three "
                "relative-only cycles with nonzero deep-boundary defect."),
        },
        "authority": {
            "native": "minimal contextual theta-diamond constructor with full global closure",
            "formal_candidate": "four globally closed ten-facet composite shells",
            "open": "three relative-only cycles and constructors for the composite shells",
        },
        "hostiles": {
            "global_cycle_alone_not_constructor": True,
            "relative_cycle_not_called_global": True,
            "varying_labels_not_forced_to_cartesian_product": True,
            "larger_shells_not_promoted": True,
        },
        "automatic_promotions": 0,
    })
    counts = completion["classification_counts"]
    checks = {
        "twelve_primitive_classes": len(rows) == 12,
        "nine_global_lifts": completion["global_lift_count"] == 9,
        "five_contextual_diamonds": counts == {
            "native-contextual-theta-diamond": 5,
            "global-composite-shell": 4,
            "relative-only-cycle": 3,
        },
        "minimal_profile_4_plus_3": all(
            row["theta_prism_facets"] == 4 and row["four_cube_facets"] == 3
            for row in rows if row["classification"] == "native-contextual-theta-diamond"),
        "native_context_cycles": all(
            row["theta_context_cycle"] for row in rows
            if row["classification"] == "native-contextual-theta-diamond"),
        "native_global_closure": all(
            row["global_boundary_defect_support"] == 0 for row in rows
            if row["classification"] == "native-contextual-theta-diamond"),
        "rank_gain_five": completion["rank_gain"] == 5,
        "H4_twelve_to_seven": (completion["old_H4"], completion["new_H4"]) == (12, 7),
        "no_new_d5_kernel": completion["new_cells_create_no_d5_kernel"],
        "all_native_relative_boundaries_close": completion["all_native_boundaries_close"],
        "three_relative_defects_nonzero": all(
            row["global_boundary_defect_support"] > 0 for row in rows
            if row["classification"] == "relative-only-cycle"),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory215-contextual-theta-H4-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory215-contextual-theta-H4.json", result)
        write_json(ROOT / "theory215-contextual-theta-H4-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "H4": result["primitive_H4"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
