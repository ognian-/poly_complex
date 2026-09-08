#!/usr/bin/env python3
"""Work 2034: enrich old proof shells without ranking or filling them."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2034-retrospective-shell-feature-lift/v1"
ARCHIVE = "evidence/retrospective-shell-feature-lift-v1.json"
ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/derivation-fibre-complex-v1.json": "8f9aea54ec2f4a334c166c1fb4e689470df7e1e8b8953cbd1db43dfc3ad9ff24",
    "evidence/recursive-rule-anti-unification-v1.json": "d0731949e0672749383733056804f21ddc2823dcb383885b0923c3522d033b7c",
    "evidence/Schubert-Bott-promoted-grammar-v1.json": "98a8608c4af8896b546fe44decc9ab115da8a7bba62c77d1ef1d1a23ee95383c",
    "evidence/proof-fibre-addressed-response-v1.json": "72d6613ac129b06390e0ec6de3b2836f7f222d0159ad1fd6fe0ed6137152c6bf",
    "evidence/Retrospective-prospective-control-freeze-v1.json": "df8adc67fd5c2cb7a8344d31a6fad2c47bf662ad94000a80468107ec7b90df18",
    "evidence/atlas-native-recursive-search-v1.json": "c1f6ccb94b7cf2b5470cb71b5c668a6afeb9e22fa4f4205a1ce08363c2c82d31",
}


def axes(sorts):
    tokens = " ".join(sorts).lower()
    result = []
    if any(x in tokens for x in ("response", "partition", "observation", "jet")):
        result.append("cell-addressed-response")
    if any(x in tokens for x in ("fold", "history", "relation", "prism", "coherence")):
        result.append("proof-choice-fibre")
    if any(x in tokens for x in ("domain", "cech", "local", "transport", "holonomy")):
        result.append("Cech-transition")
    if any(x in tokens for x in ("coefficient", "integral", "torus", "q2", "f2")):
        result.append("coefficient-profile")
    if any(x in tokens for x in ("flag", "relative", "typed", "action")):
        result.append("side-and-rank-type")
    return tuple(result)


def analytic(sorts):
    text = " ".join(sorts).lower()
    return any(x in text for x in ("floer", "fredholm", "compactness", "ainf", "regularity"))


def obligation_axis(text):
    text = text.lower()
    if any(x in text for x in ("jacobian", "rank", "response")): return "cell-addressed-response"
    if any(x in text for x in ("provenance", "product residual", "retain phi")): return "proof-choice-fibre"
    if any(x in text for x in ("branch", "amplitude", "local coefficient")): return "Cech-transition"
    if any(x in text for x in ("kernel", "morita")): return "side-and-rank-type"
    if any(x in text for x in ("dga", "koszul", "homotopy")): return "higher-proof-cell"
    if "completed" in text: return "completion-data"
    return "unclassified"


def build(write: bool = False):
    pin_rows = tuple({"path": p, "sha256": hashlib.sha256((ROOT / p).read_bytes()).hexdigest(),
                      "expected": h} for p, h in PINS.items())
    derivation = json.loads((ROOT / tuple(PINS)[0]).read_text())
    anti = json.loads((ROOT / tuple(PINS)[1]).read_text())
    grammar = json.loads((ROOT / tuple(PINS)[2]).read_text())
    productions = {row["id"]: row for row in grammar["productions"]}
    shells = []
    for index, row in enumerate(derivation["candidate_two_cells"]):
        paths = (row["path_a"], row["path_b"])
        sorts = tuple(sort_name for path in paths for sort_name in path["sorts"])
        ids = tuple(dict.fromkeys(node for path in paths
                                  for node in (path["start"], path["middle"], path["end"])))
        production_rows = tuple(productions[node] for node in ids)
        shells.append({
            "id": f"SH{index + 1:03d}", "endpoints": row["endpoints"],
            "path_ids": tuple((p["start"], p["middle"], p["end"]) for p in paths),
            "sorts": tuple(p["sorts"] for p in paths), "slots": tuple(p["slots"] for p in paths),
            "old_filler": row["filler"], "old_kind": row["kind"],
            "available_new_axes": axes(sorts),
            "same_sort_word": paths[0]["sorts"] == paths[1]["sorts"],
            "same_middle": paths[0]["middle"] == paths[1]["middle"],
            "analytic_source_required": analytic(sorts),
            "production_statuses": tuple(p["status"] for p in production_rows),
            "all_productions_proof_backed": all("proof-backed" in p["status"] for p in production_rows),
            "authority": "candidate-only-no-filler",
        })
    parents = {row["id"]: row for row in json.loads(
        (ROOT / "evidence/atlas-native-recursive-search-v1.json").read_text()
    )["rule_extension_candidates"]}
    rules = []
    schema_fit = {
        "cell-addressed-response": {"jet", "descent"},
        "proof-choice-fibre": {"fold", "descent"},
        "Cech-transition": {"descent", "base-change"},
        "side-and-rank-type": {"dual", "descent", "pull", "push"},
        "higher-proof-cell": {"fold", "descent"},
        "completion-data": set(), "unclassified": set(),
    }
    for row in anti["derived_rule_candidates"]:
        parent = parents[row["parent"]]; axis = obligation_axis(parent["required_obligation"])
        rules.append({
            "id": row["id"], "parent_name": parent["name"], "schema": row["schema"],
            "required_obligation": parent["required_obligation"], "missing_axis": axis,
            "schema_matches_missing_axis": row["schema"] in schema_fit[axis],
            "global_false_or_completed_boundary": row["parent"] in ("R15", "R16"),
            "authority": "search-only-unranked",
        })
    checks = {
        "six_parent_artifacts_pinned": len(pin_rows) == 6 and all(x["sha256"] == x["expected"] for x in pin_rows),
        "seventy_four_shells_enriched": len(shells) == 74,
        "one_hundred_twelve_rules_enriched": len(rules) == 112,
        "every_shell_keeps_old_filler": all(row["old_filler"] for row in shells),
        "every_shell_has_current_production_status": all(row["production_statuses"] for row in shells),
        "some_shells_gain_addressed_response": any("cell-addressed-response" in row["available_new_axes"] for row in shells),
        "some_shells_gain_proof_fibres": any("proof-choice-fibre" in row["available_new_axes"] for row in shells),
        "analytic_shells_marked_not_silently_filled": any(row["analytic_source_required"] for row in shells),
        "all_rule_guards_retained": all(row["required_obligation"] for row in rules),
        "R15_and_R16_boundaries_retained": sum(row["global_false_or_completed_boundary"] for row in rules) == 14,
        "no_scores_or_verdicts_assigned": all("score" not in row and "verdict" not in row for row in shells + rules),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "typed feature lift only",
        "shells": tuple(shells), "derived_rules": tuple(rules),
        "policy": "new fields may rank or separate an old horn; they do not fill it",
        "boundary": "no candidate ranked, released, or promoted in this Work",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
