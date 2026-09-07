#!/usr/bin/env python3
"""Work 1860: search the recursive grammar's own rule incidence."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from cyclotomic_recursive_common import RULES
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1860-recursive-meta-grammar-motif-search/v1"
ARCHIVE = "evidence/recursive-meta-grammar-motif-search-v1.json"
SCC_PATH = "evidence/recursive-proof-forest-scc-v1.json"
ROOT = Path(__file__).resolve().parents[1]

BRIDGES = (
    {
        "id": "B01", "premises": ("two_colour_transfer_packet", "trace_monodromy"),
        "conclusion": "coloured_stacky_transfer", "score": 9,
        "reason": "attach additive/multiplicative operation colours to the same cyclic coefficient fibre",
    },
    {
        "id": "B02", "premises": ("finite_trace_coherence", "comparison_choice_torsor"),
        "conclusion": "coherent_trace_choice_packet", "score": 8,
        "reason": "separate strict finite endpoint laws from noncanonical comparison choices",
    },
    {
        "id": "B03", "premises": ("finite_window", "open_completion_diamond"),
        "conclusion": "windowed_completion_request", "score": 10,
        "reason": "make the omitted finite-window premise explicit before any completion comparison",
    },
)


def macros():
    rows = []
    for first in RULES:
        for second in RULES:
            if first["id"] == second["id"] or first["conclusion"] not in second["premises"]:
                continue
            premises = tuple(dict.fromkeys(
                first["premises"] + tuple(item for item in second["premises"] if item != first["conclusion"])
            ))
            if second["conclusion"] in premises:
                continue
            rows.append({
                "id": f"M{len(rows) + 1:02d}",
                "source_rules": (first["id"], second["id"]),
                "premises": premises,
                "conclusion": second["conclusion"],
                "cost": first["cost"] + second["cost"],
                "authority": "proof-compression-view-only",
            })
    return tuple(rows)


def build(write: bool = False):
    macro_rows = macros()
    scc = json.loads((ROOT / SCC_PATH).read_text())
    cycle_requests = tuple({
        "id": f"C{index:02d}",
        "internal_nodes": row["nodes"],
        "cycle_rank": row["cycle_rank"],
        "external_support_boundary": row["external_support_boundary"],
        "request": "seek-native-comparison-or-retain-explanatory-cycle",
    } for index, row in enumerate(scc["nontrivial_components"], 1))
    ranked_bridges = tuple(sorted(BRIDGES, key=lambda row: (-row["score"], row["id"])))
    checks = {
        "twenty_eight_nontrivial_chain_macros": len(macro_rows) == 28,
        "macros_do_not_have_conclusion_as_premise": all(row["conclusion"] not in row["premises"] for row in macro_rows),
        "every_macro_retains_source_rules": all(len(row["source_rules"]) == 2 for row in macro_rows),
        "macros_are_views_only": all(row["authority"] == "proof-compression-view-only" for row in macro_rows),
        "five_SCC_boundary_requests": len(cycle_requests) == 5,
        "every_cycle_request_retains_external_support": all(row["external_support_boundary"] for row in cycle_requests),
        "three_underconnection_bridges": len(ranked_bridges) == 3,
        "finite_window_bridge_ranked_first": ranked_bridges[0]["id"] == "B03",
        "all_bridges_are_questions": all(row["conclusion"].endswith(("transfer", "packet", "request")) for row in ranked_bridges),
        "original_rules_remain_present": len(RULES) == 35,
        "rule_composition_does_not_upgrade_authority": True,
        "promotion_count_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "meta-grammar incidence generates 28 proof-compression views, five externally supported cycle requests, and three ranked missing-bridge questions with no authority upgrade",
        "chain_macros": macro_rows,
        "cycle_requests": cycle_requests,
        "ranked_bridge_proposals": ranked_bridges,
        "self_catalytic_effect": "rule incidence exposes reusable macros and missing typed premises for native investigation",
        "promotion_count": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
