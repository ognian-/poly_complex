#!/usr/bin/env python3
"""Canonical post-feedback Theory253 export audit; no model fitting or promotion."""
from __future__ import annotations

import json
from pathlib import Path

from theory253_search_followup import run_followup


ROOT = Path(__file__).resolve().parents[1]
EXPORT = ROOT / "theory253-trajectories.jsonl"


def audit() -> dict:
    rows = [json.loads(line) for line in EXPORT.read_text().splitlines() if line.strip()]
    freeze = json.loads((ROOT / "theory253-prospective-freeze.json").read_text())
    benchmark = json.loads((ROOT / "benchmark-clients/manifest-v30.json").read_text())
    if len(rows) != 4 or len({r["trajectory_id"] for r in rows}) != 4 or len({r["family"] for r in rows}) != 4:
        raise ValueError("Theory253 export must contain four distinct grouped families")
    required = {"schema", "trajectory_id", "campaign", "family", "frozen_commit",
                "atlas_digest", "grammar_digest", "benchmark_digest", "construction_ast",
                "checker", "guards", "hostile", "residual_ast", "terminal",
                "origin_class", "manual_decision", "model_used", "automatic_promotions",
                "provenance"}
    for row in rows:
        if (not required <= set(row) or row["schema"] != "AtlasTrajectory-v1" or
                row["campaign"] != "Theory253" or not row["manual_decision"] or
                row["model_used"] or row["automatic_promotions"] or
                not row["construction_ast"] or not row["guards"] or
                not row["hostile"] or not row["provenance"]):
            raise ValueError("uncanonical or automatically promoted trajectory")
        for path in row["provenance"] + [row["checker"]]:
            if not (ROOT / path).is_file():
                raise ValueError(f"missing trajectory provenance {path}")
    for row in rows:
        if (row["frozen_commit"] != freeze["baseline_commit"] or
                row["atlas_digest"] != freeze["atlas_target_digest"] or
                row["grammar_digest"] != freeze["grammar_target_digest"] or
                row["benchmark_digest"] != benchmark["digest"]):
            raise ValueError("trajectory baseline drift")
    feedback = run_followup()
    if (feedback["first_origin"] != "manual Q253-B receiver-local construction; no search credit" or
            feedback["automatic_promotions"] or feedback["new_native_contour_map"] or
            feedback["ablations"]["one_exact_feedback"]["checker_calls"] != 1):
        raise ValueError("post-feedback attribution or budget drift")
    return {
        "schema": "Theory253-policy-postfeedback-v1",
        "trajectory_count": len(rows),
        "independent_family_upper_bound": len({r["family"] for r in rows}),
        "construction_steps": sum(len(r["construction_ast"]) for r in rows),
        "hostiles_grouped": sum(bool(r["hostile"]) for r in rows),
        "feedback_exact_checker_calls": 1,
        "manual_first_origin": True,
        "temporal_holdout_score": None,
        "whole_lineage_holdout_score": None,
        "hostile_abstention_score": None,
        "equal_actual_effort_gain": None,
        "reason": "four grouped, heterogeneous receiver families do not supply a compatible typed action registry or equal human/source effort comparison",
        "model_update": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
