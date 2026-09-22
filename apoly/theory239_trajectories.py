#!/usr/bin/env python3
"""Append the Theory239 Hodge routes to the censored trajectory export."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory239_common import ROOT, file_digest, finalize_panel, load, seal, write_json
from theory239_search import RULES, SEEDS


RICH_FIELDS = (
    "available_occurrences", "diagram_ast", "coefficient_context",
    "branch_context", "residual_ast", "guard_environment",
    "tangent_status", "native_debt", "authority_ceiling", "checker_budget",
)


def decision_value(row):
    return row.get("decision", row.get("manual_decision", ""))


def quality(decision):
    if "negative" in decision or "separator" in decision:
        return "rejected-or-negative"
    if decision.startswith("admit"):
        return "admitted"
    if decision.startswith("reject"):
        return "rejected-or-negative"
    if decision.startswith("retain") or decision.startswith("conditional"):
        return "censored-conditional"
    return "censored-open"


def lineage(output):
    lowered = output.lower()
    for needle, label in (
        ("hodge", "classical-hodge"), ("cycle", "classical-hodge"),
        ("orlov", "categorical-hodge"), ("schubert", "mixed-hodge-module"),
        ("quantum", "quantum-hodge"), ("monodromy", "degeneration"),
        ("nearby", "degeneration"), ("gabber", "moving-cycle"),
        ("normalfunction", "regulator"), ("regulator", "regulator"),
        ("blowup", "blowup-comparison"), ("equivariant", "equivariant-descent"),
    ):
        if needle in lowered:
            return label
    return "Hodge-cross-lineage"


def rich_state(candidate):
    text = " ".join([candidate["output"], *candidate["missing"], *candidate["residuals"]]).lower()
    evidence = Counter(candidate.get("evidence", []))
    return {
        "available_occurrences": dict(sorted(evidence.items())),
        "diagram_ast": {"calls": candidate["route"], "output": candidate["output"]},
        "coefficient_context": "Q(2)" if any(word in text for word in ("hodge", "cycle", "period", "orlov")) else "declared-by-client",
        "branch_context": "collision/nearby branch retained" if any(word in text for word in ("collision", "nearby", "monodromy")) else "not-applicable",
        "residual_ast": {"missing_inputs": candidate["missing"], "named_residuals": candidate["residuals"]},
        "guard_environment": candidate["guard_environment"],
        "tangent_status": "horizontal" if "Horizontal" in candidate["output"] else "not-asserted",
        "native_debt": bool(candidate["missing"] or candidate["residuals"]),
        "authority_ceiling": candidate["authority"],
        "checker_budget": max(1, 128 - candidate["cost"]),
    }


def route_inputs(candidate, rules_by_name):
    """Recover the typed leaves of the retained construction route."""
    produced = set()
    leaves = set()
    for name in candidate["route"]:
        rule = rules_by_name[name]
        leaves.update(item for item in rule.inputs if item not in produced and item in SEEDS)
        produced.add(rule.output)
    return sorted(leaves)


def build(write=False):
    parent = load("theory238-trajectories.json")
    search = load("theory239-search.json")
    adjudication = load("theory239-adjudication.json")
    decisions = {row["candidate_id"]: row for row in adjudication["candidate_adjudications"]}
    current_by_name = {rule.name: rule for rule in RULES}
    records = list(parent["records"])
    new = []
    for candidate in search["retained_candidates"]:
        decision = decisions[candidate["candidate_id"]]
        verdict = decision_value(decision)
        state = rich_state(candidate)
        row = {
            "schema": "AtlasTrajectory/v4", "theory": 239,
            "candidate_id": candidate["candidate_id"],
            "calls_postorder": candidate["route"],
            "input_types": route_inputs(candidate, current_by_name),
            "output_type": candidate["output"], "missing_types": candidate["missing"],
            "residuals": candidate["residuals"], "cost": candidate["cost"],
            "search_authority": candidate["authority"], "manual_decision": verdict,
            "quality_label": quality(verdict), "benchmark_hard_discharge": False,
            "lineage_group": lineage(candidate["output"]),
            "construction_shape": "abductive-hole" if candidate["missing"] else ("residual-corrected" if candidate["residuals"] else ("direct" if len(candidate["route"]) == 1 else "composite")),
            "provenance": {"path": "theory239-search.json", "source_digest": search["digest"], "adjudication_digest": adjudication["digest"]},
            "rich_state_status": "prospective-native-Hodge", "rich_state": state,
            "duplicate_multiplicity": 1, "sample_weight": 1.0,
            "trajectory_environment_valid": not candidate["missing"],
        }
        row["semantic_key"] = json.dumps([
            row["output_type"], row["calls_postorder"], row["missing_types"],
            row["residuals"], row["rich_state"],
        ], sort_keys=True, separators=(",", ":"))
        new.append(row); records.append(row)

    inherited_rules = list(parent["rule_registry"])
    current_rules = [{
        "name": rule.name, "inputs": list(rule.inputs), "output": rule.output,
        "cost": rule.cost, "residuals": list(rule.residuals),
        "authority": rule.authority, "scale": rule.scale, "introduced": 239,
    } for rule in RULES]
    rule_registry = inherited_rules + current_rules
    rule_by_name = {row["name"]: row for row in rule_registry}
    steps = list(parent["steps"])
    for row in new:
        available = set(row["input_types"])
        for index, action in enumerate(row["calls_postorder"]):
            rule = rule_by_name[action]
            environment_missing = sorted(set(rule["inputs"]) - available)
            steps.append({
                "schema": "AtlasTrajectoryStep/v4", "theory": 239,
                "candidate_id": row["candidate_id"], "lineage_group": row["lineage_group"],
                "construction_shape": row["construction_shape"],
                "state": {"rich_state": row["rich_state"], "available_types": sorted(available),
                          "target_type": row["output_type"], "step_index": index},
                "action": action, "action_inputs": rule["inputs"], "action_output": rule["output"],
                "environment_missing": environment_missing,
                "executable": not environment_missing,
                "tainted_output": bool(environment_missing),
                "quality_label": row["quality_label"], "sample_weight": 1.0,
                "terminal": index == len(row["calls_postorder"]) - 1,
            })
            if not environment_missing:
                available.add(rule["output"])
    statistics = {
        "records": len(records), "new_Hodge_records": len(new),
        "inherited_records": len(parent["records"]), "steps": len(steps),
        "rules": len(rule_registry), "current_rules": len(current_rules),
        "quality": dict(Counter(row["quality_label"] for row in new)),
        "lineages": dict(Counter(row["lineage_group"] for row in new)),
        "rich_fields": len(RICH_FIELDS),
    }
    result = seal({
        "schema": "Theory239-censored-Hodge-trajectory-export-v1",
        "parent": {"path": "theory238-trajectories.json", "digest": parent["digest"]},
        "records": records, "steps": steps, "rule_registry": rule_registry,
        "statistics": statistics, "rich_state_fields": list(RICH_FIELDS),
        "temporal_policy": "Theory239 decisions are evaluation labels only and are excluded from the prior-trained ranking model",
        "feature_firewall": ["candidate/work identifiers excluded", "manual decision excluded from features", "prose and result paths excluded", "authority remains a ceiling"],
        "RL_enabled": False, "automatic_promotions": 0,
    })
    current_steps = [step for step in steps if step.get("theory") == 239]
    steps_by_candidate = {row["candidate_id"]: [step for step in current_steps if step["candidate_id"] == row["candidate_id"]] for row in new}
    checks = {
        "parent_retained_exactly": records[:len(parent["records"])] == parent["records"],
        "all_search_candidates_exported": len(new) == search["candidate_count"],
        "all_candidates_adjudicated": set(decisions) == {row["candidate_id"] for row in search["retained_candidates"]},
        "ten_native_fields": all(set(row["rich_state"]) == set(RICH_FIELDS) for row in new),
        "fifty_current_rules": len(current_rules) == 50,
        "all_provenance_pinned": all(len(row["provenance"]["source_digest"]) == 64 for row in new),
        "debt_censoring_retained": any(row["quality_label"].startswith("censored") for row in new),
        "every_missing_type_exposed_by_step": all(set(row["missing_types"]) <= {item for step in steps_by_candidate[row["candidate_id"]] for item in step["environment_missing"]} for row in new),
        "invalid_records_have_nonexecutable_step": all(any(not step["executable"] for step in steps_by_candidate[row["candidate_id"]]) for row in new if not row["trajectory_environment_valid"]),
        "zero_hard_discharges": not any(row["benchmark_hard_discharge"] for row in new),
        "RL_disabled": not result["RL_enabled"], "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-trajectories-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory239-trajectories.json", result)
        write_json(ROOT / "theory239-trajectories-computation-panel.json", panel)
        with (ROOT / "theory239-trajectories.jsonl").open("w") as handle:
            for row in records:
                handle.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["statistics"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
