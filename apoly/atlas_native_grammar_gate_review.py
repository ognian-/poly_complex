#!/usr/bin/env python3
"""Work 1960: review the atlas-native adaptive grammar gate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1960-atlas-native-grammar-gate-review/v1"
ARCHIVE = "evidence/atlas-native-grammar-gate-review-v1.json"
RECEIPTS = (
    "persistent-atlas-hypergraph-compiler-v1.json", "dependent-boundary-equivalence-modes-v1.json",
    "structured-guard-solver-v1.json", "typed-near-unification-v1.json",
    "adaptive-first-separating-observer-v1.json", "parameterized-rule-schemas-v1.json",
    "Maurer-Cartan-Cech-critical-pairs-v1.json", "local-coefficient-homological-sieve-v1.json",
    "pagewise-spectral-visibility-sieve-v1.json",
)


def read(name): return json.loads((ROOT / "evidence" / name).read_text())


def build(write=False):
    a = tuple(read(name) for name in RECEIPTS)
    counts = a[0]["source_counts"]
    checks = {
        "all_nine_receipts_pass": all(x["failures"] == 0 for x in a),
        "full_grammar_and_atlas_are_loaded": counts["productions"] == 783 and counts["nodes"] == 782,
        "all_higher_residual_and_route_data_are_retained": counts["higher_cells"] == 585 and counts["residuals"] == 548 and counts["proof_routes"] == 210,
        "legacy_typing_gaps_are_visible": a[0]["typing_counts"]["legacy_opaque_obligation"] == 48,
        "equivalence_modes_are_nonconflated": len(a[1]["equivalence_modes"]) == 7,
        "opaque_guards_are_not_accepted": not a[2]["opaque_result"]["passed"],
        "near_unification_does_not_coerce_authority": a[3]["unresolved_authority_boundary"]["status"] == "unresolved",
        "adaptive_search_uses_five_distinct_axes": len({x["rank_axis"] for x in a[4]["separations"].values()}) == 5,
        "seven_rule_schema_families_exist": len(a[5]["schema_parameter_arities"]) == 7,
        "critical_pair_obstruction_is_retained": any("obstructed" in x["status"] for x in a[6]["critical_cells"]),
        "both_sieves_retain_collisions_or_history": "collision" in a[7]["collision_policy"] and a[8]["checks"]["all_pages_are_retained_not_only_limit"],
        "search_authority_remains_candidate_only": all("candidate-only" in a[i]["authority"] for i in (3, 4, 5)),
        "historical_work_replays_zero": all(x["historical_work_replays"] == 0 for x in a),
    }
    body = {
        "gate": "atlas-native-adaptive-grammar", "status": "closed", "reviewed_receipts": RECEIPTS,
        "earned_infrastructure": (
            "full dependent hypergraph compiler", "structured boundary/equivalence modes",
            "executable guard solver", "adapter-producing near-unification",
            "first-separating-observer refinement", "seven parameterized rule schemas",
            "critical-pair and horn synthesis", "local-coefficient sieve", "page-wise spectral sieve",
        ),
        "retained_limits": (
            "48 legacy opaque production types", "17 anchor-only residual loci",
            "opaque natural-language guards", "candidate search has no proof authority",
        ),
        "next_gate": "freeze heldouts, search recursively, then reconstruct independently",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

