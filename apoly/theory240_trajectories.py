#!/usr/bin/env python3
"""Append Theory240 routes to the censored verifier-constrained trajectory set."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory240_common import ROOT, finalize_panel, load, seal, valid_digest, write_json
from theory240_search import RULES, SEEDS


RICH_FIELDS = ("available_occurrences", "diagram_ast", "coefficient_context", "branch_context",
               "residual_ast", "guard_environment", "tangent_status", "native_debt",
               "authority_ceiling", "checker_budget")


def quality(disposition):
    if disposition == "validated-scoped": return "admitted"
    if disposition == "bounded-reject": return "rejected-or-negative"
    return "censored-conditional"


def lineage(output):
    text = output.lower()
    if "orlov" in text or "mf" in text: return "categorical-Hodge"
    if "higher" in text or "regulator" in text or "boundary" in text: return "higher-Chow-regulator"
    if "correspondence" in text or "wall" in text or "support" in text: return "wall-replacement"
    if "lmhs" in text or "collision" in text or "vanishing" in text: return "degeneration-LMHS"
    if "chow" in text or "plane" in text: return "classical-Hodge"
    return "Hodge-cross-lineage"


def build(write=False):
    parent = load("theory239-trajectories.json")
    search = load("theory240-search.json")
    adjudication = load("theory240-adjudication.json")
    decisions = {row["candidate_id"]: row for row in adjudication["decisions"]}
    current_rules = [{"name": r.name, "inputs": list(r.inputs), "output": r.output, "cost": r.cost,
                      "residuals": list(r.residuals), "authority": r.authority, "scale": r.scale,
                      "introduced": 240} for r in RULES]
    registry = list(parent["rule_registry"]) + current_rules
    by_name = {row["name"]: row for row in registry}
    records, new = list(parent["records"]), []
    for candidate in search["retained_candidates"]:
        decision = decisions[candidate["candidate_id"]]
        produced = {by_name[name]["output"] for name in candidate["route"]}
        inputs = sorted({item for name in candidate["route"] for item in by_name[name]["inputs"]
                         if item in SEEDS and item not in produced})
        rich = {
            "available_occurrences": dict(Counter(candidate.get("evidence", []))),
            "diagram_ast": {"calls": candidate["route"], "output": candidate["output"]},
            "coefficient_context": "Q with Q(2) retained on the Hodge receiver",
            "branch_context": "degree-eight semistable deck branch retained",
            "residual_ast": {"missing_inputs": candidate["missing"], "named_residuals": candidate["residuals"]},
            "guard_environment": candidate["guards"],
            "tangent_status": "selected rank-49 first-order packet where applicable",
            "native_debt": bool(candidate["missing"] or candidate["residuals"]),
            "authority_ceiling": candidate["authority"],
            "checker_budget": max(1, 128 - candidate["cost"]),
        }
        row = {
            "schema": "AtlasTrajectory/v4", "theory": 240, "candidate_id": candidate["candidate_id"],
            "calls_postorder": candidate["route"], "input_types": inputs,
            "output_type": candidate["output"], "missing_types": candidate["missing"],
            "residuals": candidate["residuals"], "cost": candidate["cost"],
            "search_authority": candidate["authority"], "manual_decision": decision["disposition"],
            "quality_label": quality(decision["disposition"]), "benchmark_hard_discharge": False,
            "lineage_group": lineage(candidate["output"]),
            "construction_shape": "abductive-hole" if candidate["missing"] else ("residual-corrected" if candidate["residuals"] else "direct-or-composite"),
            "provenance": {"path": "theory240-search.json", "source_digest": search["digest"],
                           "adjudication_digest": adjudication["digest"]},
            "rich_state_status": "prospective-native-Hodge-wall", "rich_state": rich,
            "duplicate_multiplicity": 1, "sample_weight": 1.0,
            "trajectory_environment_valid": not candidate["missing"],
        }
        row["semantic_key"] = json.dumps([row["output_type"], row["calls_postorder"], row["missing_types"], row["residuals"], rich], sort_keys=True, separators=(",", ":"))
        records.append(row); new.append(row)
    steps = list(parent["steps"])
    for row in new:
        available = set(row["input_types"])
        for index, action in enumerate(row["calls_postorder"]):
            rule = by_name[action]; missing = sorted(set(rule["inputs"]) - available)
            steps.append({"schema": "AtlasTrajectoryStep/v4", "theory": 240,
                          "candidate_id": row["candidate_id"], "lineage_group": row["lineage_group"],
                          "construction_shape": row["construction_shape"],
                          "state": {"rich_state": row["rich_state"], "available_types": sorted(available),
                                    "target_type": row["output_type"], "step_index": index},
                          "action": action, "action_inputs": rule["inputs"], "action_output": rule["output"],
                          "environment_missing": missing, "executable": not missing,
                          "tainted_output": bool(missing), "quality_label": row["quality_label"],
                          "sample_weight": 1.0, "terminal": index == len(row["calls_postorder"]) - 1})
            if not missing: available.add(rule["output"])
    result = seal({
        "schema": "Theory240-censored-Hodge-wall-trajectory-export-v1",
        "parent": {"path": "theory239-trajectories.json", "digest": parent["digest"]},
        "records": records, "steps": steps, "rule_registry": registry,
        "statistics": {"records": len(records), "new_records": len(new), "inherited_records": len(parent["records"]),
                       "steps": len(steps), "rules": len(registry), "current_rules": len(current_rules),
                       "quality": dict(Counter(row["quality_label"] for row in new)),
                       "lineages": dict(Counter(row["lineage_group"] for row in new))},
        "rich_state_fields": list(RICH_FIELDS),
        "temporal_policy": "Theory240 decisions are evaluation labels and are excluded from the prior-trained ranker",
        "feature_firewall": ["identifiers excluded", "manual verdict excluded", "prose excluded", "authority remains a ceiling"],
        "RL_enabled": False, "automatic_promotions": 0,
    })
    current_steps = [step for step in steps if step.get("theory") == 240]
    step_index = {row["candidate_id"]: [s for s in current_steps if s["candidate_id"] == row["candidate_id"]] for row in new}
    checks = {
        "parent_valid": valid_digest(parent),
        "parent_records_retained": records[:len(parent["records"])] == parent["records"],
        "all_candidates_exported": len(new) == search["candidate_count"],
        "all_adjudicated": set(decisions) == {row["candidate_id"] for row in new},
        "rich_fields_exact": all(set(row["rich_state"]) == set(RICH_FIELDS) for row in new),
        "all_missing_exposed": all(set(row["missing_types"]) <= {m for s in step_index[row["candidate_id"]] for m in s["environment_missing"]} for row in new),
        "invalid_have_blocked_step": all(any(not s["executable"] for s in step_index[row["candidate_id"]]) for row in new if not row["trajectory_environment_valid"]),
        "no_hard_discharges": not any(row["benchmark_hard_discharge"] for row in new),
        "RL_disabled": not result["RL_enabled"], "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory240-trajectories-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory240-trajectories.json", result)
        write_json(ROOT / "theory240-trajectories-computation-panel.json", panel)
        with (ROOT / "theory240-trajectories.jsonl").open("w") as handle:
            for row in records: handle.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["statistics"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
