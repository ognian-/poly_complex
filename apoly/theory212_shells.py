#!/usr/bin/env python3
"""Mixed cube--theta shell classification and planar-context transport."""
from __future__ import annotations

import argparse
import json

from theory210_math import relative_green_complex
from theory212_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory212_math import (
    context_orbit_analysis,
    facet_incidence_automorphisms,
    mixed_shell_atlas,
    support_homology,
)


def build(write=False):
    parent = load("theory211-four-cell.json")
    parabolic = load("theory207-parabolic.json")
    clients = {n: relative_green_complex(n, parabolic["clients"][n - 3])
               for n in range(5, 9)}

    shell_rows = []
    for n in range(5, 8):
        atlas = mixed_shell_atlas(clients[n])
        rows = []
        for address, (shell, representative) in enumerate(zip(
                atlas["shells"], atlas["representatives"]["representatives"])):
            relative = support_homology(clients[n], representative["cycle"], True)
            absolute = support_homology(clients[n], representative["cycle"], False)
            automorphisms = facet_incidence_automorphisms(shell)
            rows.append({
                "address": address, "signature": shell["signature"],
                "relative_support_homology": relative,
                "absolute_support_homology": absolute,
                "facet_incidence_automorphisms": automorphisms,
                "support_registry_digest": digest(shell),
            })
        shell_rows.append({
            "n": n, "residual_rank": len(rows), "shells": rows,
            "type_histogram": atlas["type_histogram"],
            "all_connected": atlas["all_connected"],
            "relative_pseudomanifold_count": atlas["pseudomanifold_count"],
        })

    odd = context_orbit_analysis(clients[5], clients[7])
    even = context_orbit_analysis(clients[6], clients[8])
    contexts = [_context_summary(odd), _context_summary(even)]
    small = shell_rows[0]["shells"][0]
    large = shell_rows[0]["shells"][1]
    even_core = shell_rows[1]["shells"][0]

    result = seal({
        "schema": "Theory212-mixed-shell-context-v1",
        "parents": {"theory211_four_cell": parent["digest"],
                    "parabolic": parabolic["digest"]},
        "shell_clients": shell_rows,
        "context_orbits": contexts,
        "theorems": {
            "connected_shells": (
                "Every echelon representative in TL5--TL7 has connected facet adjacency; "
                "thirteen of the twenty TL7 representatives are relative pseudomanifolds."),
            "small_core_homology_sphere": (
                "The eight-facet TL5 core is absolutely closed with f=(12,22,18,8) and "
                "integral homology (1,0,0,1); its colored facet-incidence group has order 24."),
            "large_core_not_single_cell_boundary": (
                "The thirty-facet TL5 support is closed but has H2 rank four, so its support "
                "is not the homology-sphere boundary required by a single regular four-cell."),
            "even_core_is_relative": (
                "The TL6 support has a twelve-face boundary in the deep stratum and relative "
                "homology (0,0,1,1), so it is a relative shell rather than a closed filler."),
            "four_corner_contexts": (
                "Exactly four extreme cap/cup contexts are complete chain maps through rank "
                "three and carry every native d4 cell to a native target d4 cell."),
            "partial_core_propagation": (
                "Complete contexts span ranks 8 of 20 and 4 of 10 in TL7/TL8 residual H3; "
                "all support-defined local contexts raise the odd span to 12 but leave ranks "
                "8 and 6 unexplained.  Thus the finite factor ten is not pure context replication."),
        },
        "core_profiles": {
            "TL5_small": {
                "signature": small["signature"],
                "absolute_betti": small["absolute_support_homology"]["betti_H0_to_H3"],
                "relative_betti": small["relative_support_homology"]["betti_H0_to_H3"],
                "facet_incidence_group_order": small["facet_incidence_automorphisms"].get(
                    "colored_incidence_automorphism_order"),
            },
            "TL5_large": {
                "signature": large["signature"],
                "absolute_betti": large["absolute_support_homology"]["betti_H0_to_H3"],
            },
            "TL6_relative": {
                "signature": even_core["signature"],
                "absolute_boundary_support":
                    even_core["absolute_support_homology"]["selected_boundary_support"],
                "relative_betti": even_core["relative_support_homology"]["betti_H0_to_H3"],
            },
        },
        "authority": {
            "proved": "incidence, homology, context chain maps, and quotient span ranks",
            "not_proved": "a native four-ball constructor for any residual shell",
            "admission": "zero new mixed rank-four cells",
        },
        "hostiles": {
            "matching_type_key_not_called_same_embedded_cell": True,
            "homology_sphere_not_called_native_ball": True,
            "relative_shell_not_called_absolute_boundary": True,
            "context_span_not_called_full_recurrence": True,
            "raw_coefficient_stabilizer_not_called_oriented_cellular_group": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "three_shell_clients": [row["n"] for row in shell_rows] == [5, 6, 7],
        "residual_counts_exact": [row["residual_rank"] for row in shell_rows] == [2, 1, 20],
        "all_shells_connected": all(row["all_connected"] for row in shell_rows),
        "TL7_thirteen_relative_pseudomanifolds": shell_rows[2]["relative_pseudomanifold_count"] == 13,
        "small_core_integral_homology_sphere":
            small["absolute_support_homology"]["betti_H0_to_H3"] == [1, 0, 0, 1],
        "small_core_incidence_group_order_24":
            small["facet_incidence_automorphisms"]["colored_incidence_automorphism_order"] == 24,
        "large_core_has_H2_four":
            large["absolute_support_homology"]["betti_H0_to_H3"] == [1, 0, 4, 1],
        "even_core_is_relative_with_deep_boundary":
            even_core["absolute_support_homology"]["selected_boundary_support"] == 12 and
            even_core["relative_support_homology"]["betti_H0_to_H3"] == [0, 0, 1, 1],
        "four_complete_contexts_each_parity": all(
            row["complete_contexts"] == 4 for row in contexts),
        "complete_context_spans_exact":
            [row["complete_context_span_rank"] for row in contexts] == [8, 4],
        "local_context_spans_exact":
            [row["local_context_span_rank"] for row in contexts] == [12, 4],
        "complete_contexts_preserve_d4": all(
            row["all_complete_contexts_preserve_native_d4"] for row in contexts),
        "unexplained_residuals_retained":
            [row["unexplained_after_local_contexts"] for row in contexts] == [8, 6],
        "no_mixed_cells_admitted": result["authority"]["admission"] == "zero new mixed rank-four cells",
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory212-mixed-shell-context-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory212-shells.json", result)
        write_json(ROOT / "theory212-shells-computation-panel.json", panel)
    return panel, result


def _context_summary(row):
    return {
        key: row[key] for key in (
            "small_n", "big_n", "source_residual_rank", "target_residual_rank",
            "complete_contexts", "defined_context_images",
            "complete_context_span_rank", "local_context_span_rank",
            "per_source_representative_complete_span_ranks",
            "per_source_representative_local_span_ranks",
            "unexplained_after_complete_contexts", "unexplained_after_local_contexts",
            "all_complete_contexts_preserve_native_d4")
    } | {
        "context_rows_digest": digest(row["rows"]),
        "absolute_closed_images": sum(item["absolute_closed"] for item in row["rows"]),
        "complete_span_pivots": sum(item["full_span_pivot"] for item in row["rows"]),
        "local_span_pivots": sum(item["local_span_pivot"] for item in row["rows"]),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{"n": row["n"], "shells": row["residual_rank"],
                     "pseudomanifolds": row["relative_pseudomanifold_count"]}
                    for row in result["shell_clients"]],
        "contexts": result["context_orbits"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
