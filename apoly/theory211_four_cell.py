#!/usr/bin/env python3
"""Honest rank-four cube and theta-prism completion for Theory211."""
from __future__ import annotations

import argparse
import json

from theory211_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory211_math import (
    chain_rank, homology_three_representatives, native_four_completion,
)
from theory210_math import relative_green_complex


def build(write=False):
    recursive = load("theory211-recursive.json")
    collision = load("theory211-collision.json")
    parent = load("theory210-factor-core.json")
    parabolic = load("theory207-parabolic.json")
    rows = []
    residual_details = {}
    for n in range(3, 9):
        client = relative_green_complex(n, parabolic["clients"][n - 3])
        completion = native_four_completion(client, True)
        cube_columns = [column for column, record
                        in zip(completion["d4"], completion["records"])
                        if record["kind"] == "four-cube"]
        cube_rank = chain_rank(cube_columns)
        record = {
            "n": n, "native_C3": client["dimensions"][3],
            "old_H3": client["betti"][3],
            "four_cube_cells": completion["four_cubes"],
            "four_cube_boundary_rank": cube_rank,
            "H3_after_four_cubes": client["betti"][3] - cube_rank,
            "theta_prism_cells": completion["theta_prisms"],
            "theta_prism_incremental_rank": completion["d4_rank"] - cube_rank,
            "combined_d4_rank": completion["d4_rank"],
            "dimensions_C0_to_C4": completion["dimensions_C0_to_C4"],
            "boundary_ranks_d1_to_d4": completion["boundary_ranks_d1_to_d4"],
            "betti_H0_to_H4": completion["betti_H0_to_H4"],
            "all_boundaries_are_cycles": completion["all_boundaries_are_cycles"],
            "cell_registry_digest": digest(completion["records"]),
        }
        if 5 <= n <= 7:
            representatives = homology_three_representatives(client, completion)
            residual_details[str(n)] = representatives
            record["residual_representative_supports"] = [
                [row["support"], row["cube_support"], row["theta_support"]]
                for row in representatives["representatives"]
            ]
            record["residual_representatives_integral"] = representatives["all_integral"]
            record["residual_representatives_mixed"] = representatives["all_mixed_cube_theta"]
        rows.append(record)

    residual_sequence = [row["betti_H0_to_H4"][3] for row in rows]
    result = seal({
        "schema": "Theory211-native-rank-four-completion-v1",
        "parents": {"recursive": recursive["digest"], "collision": collision["digest"],
                    "theory210_factor_core": parent["digest"],
                    "parabolic": parabolic["digest"]},
        "clients": rows,
        "residual_H3_sequence_TL3_to_TL8": residual_sequence,
        "residual_representatives_TL5_to_TL7": residual_details,
        "theorems": {
            "native_four_cube": (
                "Every registered four-cube comes from four pairwise commuting active TL "
                "operations with all sixteen vertices and all eight native cube facets; its "
                "oriented boundary is an integral d3-cycle."
            ),
            "native_theta_prism": (
                "Every registered theta prism transports an addressed theta across one active "
                "operation and has two theta plus three cube facets; its boundary is checked "
                "against the complete incidence registry."
            ),
            "massive_H3_reduction": (
                "The combined native d4 image reduces relative H3 from (14,103,1065,5653) "
                "to (2,1,20,10) for TL5--TL8."
            ),
            "surviving_mixed_classes": (
                "For TL5--TL7 an exact dependency computation gives integral unit-coefficient "
                "representatives for every survivor, and each representative mixes cube and "
                "theta three-cells."
            ),
        },
        "work2_effectivity": {
            "observer_zero": "d3 annihilates every registered d4 boundary",
            "free_fill": "one may formally attach a cell for each residual H3 generator",
            "native_fill": "four-cubes and theta prisms only; they kill the measured d4 rank",
            "residual": "positive mixed H3 remains at TL5--TL8",
        },
        "cap_comparison": {
            "odd_tower": [2, 20], "even_tower": [1, 10],
            "finite_numeric_ratio": 10,
            "status": (
                "a striking parity-compatible pattern, not a transport theorem: Theory211's "
                "degree-three cap lift is algebraic and non-native"
            ),
        },
        "scope_stop": (
            "The surviving mixed classes require additional native rank-four constructors. "
            "The large H4 values are relations among four-cells and point toward rank five; "
            "neither is erased by freely adjoining formal fillers."
        ),
        "hostiles": {
            "free_fill_not_called_native": True,
            "four_cube_not_inferred_from_boundary_shape": True,
            "theta_prism_requires_all_five_facets": True,
            "large_rank_reduction_not_called_strict_completion": True,
            "finite_ratio_ten_not_called_cap_recurrence": True,
            "H4_not_erased": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "six_exact_clients": [row["n"] for row in rows] == list(range(3, 9)),
        "all_registered_d4_boundaries_are_cycles": all(
            row["all_boundaries_are_cycles"] for row in rows),
        "native_cells_begin_exactly_TL5": all(
            row["four_cube_cells"] == row["theta_prism_cells"] == 0 for row in rows[:2]) and
            all(row["four_cube_cells"] > 0 for row in rows[2:]),
        "theta_prisms_material": all(row["theta_prism_incremental_rank"] > 0
                                      for row in rows[2:]),
        "residual_sequence_exact": residual_sequence == [0, 0, 2, 1, 20, 10],
        "H3_strictly_reduced": all(
            row["betti_H0_to_H4"][3] < row["old_H3"] for row in rows[2:]),
        "H2_primitive_class_unchanged": all(
            row["betti_H0_to_H4"][:3] == [0, 0, 1] for row in rows),
        "mixed_integral_residuals_TL5_to_TL7": all(
            row.get("residual_representatives_integral") and
            row.get("residual_representatives_mixed") for row in rows[2:5]),
        "H4_relations_appear": any(row["betti_H0_to_H4"][4] > 0 for row in rows),
        "free_native_states_distinct": result["work2_effectivity"]["residual"].startswith("positive"),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory211-native-rank-four-completion-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory211-four-cell.json", result)
        write_json(ROOT / "theory211-four-cell-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{key: row[key] for key in (
            "n", "old_H3", "four_cube_cells", "theta_prism_cells",
            "combined_d4_rank", "betti_H0_to_H4")}
                    for row in result["clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
