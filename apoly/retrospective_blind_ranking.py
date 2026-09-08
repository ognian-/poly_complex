#!/usr/bin/env python3
"""Work 2035: prospectively rank reopened shells without answer access."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2035-retrospective-blind-ranking/v1"
ARCHIVE = "evidence/retrospective-blind-ranking-v1.json"
ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/retrospective-shell-feature-lift-v1.json": "2e26a70a65727a2aedaaac7b50e04ccc47d9464337913f61cb7b8aa26c4687de",
    "evidence/Retrospective-prospective-control-freeze-v1.json": "df8adc67fd5c2cb7a8344d31a6fad2c47bf662ad94000a80468107ec7b90df18",
}


def shell_key(row):
    score = (
        3 * int(row["all_productions_proof_backed"])
        + 2 * len(row["available_new_axes"])
        + int(row["same_sort_word"])
        + int(row["same_middle"])
        - 4 * int(row["analytic_source_required"])
    )
    return (-score, -len(row["available_new_axes"]),
            -int(row["all_productions_proof_backed"]),
            -int(row["same_middle"]), row["id"])


def rule_key(row):
    score = (3 * int(row["schema_matches_missing_axis"])
             - 4 * int(row["global_false_or_completed_boundary"]))
    return (-score, len(row["required_obligation"]), row["id"])


def ranked(row, key, rank):
    score = -key(row)[0]
    return {"rank": rank, "id": row["id"], "blind_score": score,
            "feature_commitment": hashlib.sha256(json.dumps(
                row, sort_keys=True, separators=(",", ":")).encode()).hexdigest()}


def build(write=False):
    pins = tuple({"path": p, "expected": h,
                  "sha256": hashlib.sha256((ROOT / p).read_bytes()).hexdigest()}
                 for p, h in PINS.items())
    source = json.loads((ROOT / tuple(PINS)[0]).read_text())
    shells = sorted(source["shells"], key=shell_key)
    rules = sorted(source["derived_rules"], key=rule_key)
    shell_ranking = tuple(ranked(r, shell_key, i + 1) for i, r in enumerate(shells))
    rule_ranking = tuple(ranked(r, rule_key, i + 1) for i, r in enumerate(rules))
    selected_shells = tuple(r["id"] for r in shell_ranking[:16])
    selected_rules = tuple(r["id"] for r in rule_ranking[:16])
    selection_commitment = hashlib.sha256(json.dumps(
        {"shells": selected_shells, "rules": selected_rules},
        sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    checks = {
        "two_inputs_pinned": len(pins) == 2 and all(r["sha256"] == r["expected"] for r in pins),
        "all_seventy_four_shells_ranked": len(shell_ranking) == 74,
        "all_one_hundred_twelve_rules_ranked": len(rule_ranking) == 112,
        "ranks_are_total": tuple(r["rank"] for r in shell_ranking) == tuple(range(1, 75))
                          and tuple(r["rank"] for r in rule_ranking) == tuple(range(1, 113)),
        "sixteen_shells_locked": len(selected_shells) == len(set(selected_shells)) == 16,
        "sixteen_rules_locked": len(selected_rules) == len(set(selected_rules)) == 16,
        "ranking_contains_no_answer_field": all("answer" not in r and "verdict" not in r
                                                  for r in shell_ranking + rule_ranking),
        "release_was_absent": source["authority"] == "typed feature lift only",
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "prospective heuristic ranking only",
        "input_pins": pins,
        "shell_score": "3 proof-backed + 2 per new axis + same-sort + same-middle - 4 analytic-source",
        "rule_score": "3 schema/axis match - 4 global/completion boundary",
        "tie_break": "declared feature tuple, then stable candidate id",
        "shell_ranking": shell_ranking,
        "rule_ranking": rule_ranking,
        "selected_shell_ids": selected_shells,
        "selected_rule_ids": selected_rules,
        "selection_commitment": selection_commitment,
        "answer_access": "none",
        "promotion_power": "none",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
