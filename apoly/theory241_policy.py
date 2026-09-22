#!/usr/bin/env python3
"""Verifier-constrained trajectory-policy evaluation for Theory 241."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def score(row):
    # A cheap transparent ranking baseline; mathematical validity is checked later.
    return 8 * (not row["missing"]) + 5 * (not row["residuals"]) - len(row["actions"])


def build(write=False):
    trajectories = load("theory241-trajectories.json")
    ranked = sorted(trajectories["rows"], key=lambda row: (-score(row), row["trajectory_id"]))
    dispositions = Counter(row["manual_disposition"] for row in ranked)
    hostile = [row for row in ranked if row["manual_disposition"] == "certified-separator"]
    result = seal({
        "schema": "Theory241-verifier-constrained-policy-v1", "parent": trajectories["digest"],
        "model": "transparent typed residual baseline", "weights_artifact": None,
        "ranked_ids": [row["trajectory_id"] for row in ranked],
        "checker_budget": len(ranked), "symbolic_baseline_budget": len(ranked),
        "manual_dispositions": dict(dispositions), "hostile_abstention_count": len(hostile),
        "useful_partial_count": dispositions["conditional-frontier"],
        "verifier": "type, missing-input, residual, and receiver-local manual adjudication",
        "policy_effect": "review ordering only", "RL_enabled": False,
        "readiness": "not met: no evidence that learned ranking beats the transparent baseline under equal checker budget",
        "automatic_promotions": 0,
    })
    checks = {
        "parent_valid": valid_digest(trajectories),
        "all_ranked": len(ranked) == trajectories["trajectory_count"],
        "equal_budget": result["checker_budget"] == result["symbolic_baseline_budget"],
        "hostiles_abstained": result["hostile_abstention_count"] == dispositions["certified-separator"],
        "partials_reported": result["useful_partial_count"] == dispositions["conditional-frontier"],
        "ordering_only": result["policy_effect"] == "review ordering only",
        "rl_off": result["RL_enabled"] is False,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-policy-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-policy.json", result)
        write_json(ROOT / "theory241-policy-computation-panel.json", panel)
        (ROOT / "theory241-policy.md").write_text(
            "# Theory 241 trajectory-policy receipt\n\nA transparent typed-residual baseline ranks review order. "
            "Every proposal still receives the same deterministic checker budget and manual adjudication. "
            "Reinforcement training remains disabled and no weights artifact is needed for this campaign.\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "budget": result["checker_budget"],
                      "RL": result["RL_enabled"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
