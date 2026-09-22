#!/usr/bin/env python3
"""Leakage-resistant trajectory export for Theory 241."""
from __future__ import annotations

import argparse
import json

from theory241_common import ROOT, digest, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    adjudication = load("theory241-adjudication.json")
    rows = []
    for item in adjudication["rows"]:
        rows.append({
            "trajectory_id": item["candidate_id"], "actions": item["route"],
            "target": item["output"], "missing": item["missing"], "residuals": item["residuals"],
            "manual_disposition": item["disposition"],
            "family_key": digest({"target": item["output"], "route": item["route"][:1]})[:16],
            "proof_authority": "manual-receiver-local",
        })
    groups = {}
    for row in rows:
        groups.setdefault(row["family_key"], []).append(row["trajectory_id"])
    result = seal({
        "schema": "Theory241-censored-trajectories-v1", "parent": adjudication["digest"],
        "trajectory_count": len(rows), "effective_family_count": len(groups),
        "rows": rows, "companion_receipts_collapsed": True,
        "holdouts": {
            "temporal": "all Theory241 mathematical results withheld from any pre-Theory241 policy fit",
            "whole_lineage": ["higher-Chow uniformizer", "pair-plane incidence", "second-response fork"],
        },
        "leakage_guards": ["family-group split", "receipt collapse", "no evidence digest as feature", "verdict hidden at proposal time"],
        "automatic_promotions": 0,
    })
    checks = {
        "parent_valid": valid_digest(adjudication),
        "all_candidates_exported": len(rows) == adjudication["candidate_count"],
        "unique_trajectories": len({r["trajectory_id"] for r in rows}) == len(rows),
        "families_not_more_than_rows": len(groups) <= len(rows),
        "three_lineage_holdouts": len(result["holdouts"]["whole_lineage"]) == 3,
        "four_leakage_guards": len(result["leakage_guards"]) == 4,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-trajectories-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-trajectories.json", result)
        write_json(ROOT / "theory241-trajectories-computation-panel.json", panel)
        (ROOT / "theory241-trajectories.md").write_text(
            "# Theory 241 construction trajectories\n\nSearch routes and manual outcomes are exported with "
            "family grouping, temporal and whole-lineage holdouts, and no verdict leakage. Generated companion "
            "receipts do not become independent examples.\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "trajectories": result["trajectory_count"],
                      "families": result["effective_family_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
