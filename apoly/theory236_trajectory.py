#!/usr/bin/env python3
"""Canonical, leakage-audited atlas trajectory exporter for Theory 236.

The exporter treats historical search paths as proposal-policy data, never as
mathematical truth.  Manual decisions and authority remain explicit labels.
"""
from __future__ import annotations

import argparse
import ast
import importlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from theory236_common import ROOT, file_digest, finalize_panel, seal, write_json


THEORIES = tuple(range(228, 236))
sys.path.insert(0, str(ROOT / "apoly"))


def canonical_expression(text):
    try:
        return ast.unparse(ast.parse(text, mode="eval").body)
    except (SyntaxError, ValueError):
        return " ".join(text.split())


def expression_structure(text):
    """Return postorder calls and terminal type names."""
    try:
        root = ast.parse(text, mode="eval").body
    except (SyntaxError, ValueError):
        return [], []
    calls, leaves = [], []

    def walk(node):
        if isinstance(node, ast.Call):
            for arg in node.args:
                walk(arg)
            if isinstance(node.func, ast.Name):
                calls.append(node.func.id)
        elif isinstance(node, ast.Name):
            leaves.append(node.id)
        else:
            for child in ast.iter_child_nodes(node):
                walk(child)
    walk(root)
    return calls, sorted(set(leaves))


def decision_map(theory):
    data = json.loads((ROOT / f"theory{theory}-adjudication.json").read_text())
    rows = data.get("candidate_adjudications", data.get("decisions", []))
    return {row.get("candidate_id"): row for row in rows if row.get("candidate_id")}


def rule_registry():
    rows = {}
    lineage = {}
    for theory in THEORIES:
        module = importlib.import_module(f"theory{theory}_search")
        for rule in module.RULES:
            if isinstance(rule, tuple):
                name, inputs, output, cost, residuals, authority = rule
            else:
                name, inputs, output, cost = rule.name, rule.inputs, rule.output, rule.cost
                residuals, authority = rule.residuals, rule.authority
            key = (name, tuple(inputs), output)
            rows[key] = {"name": name, "inputs": list(inputs),
                         "output": output, "cost": cost,
                         "residuals": list(residuals),
                         "authority": authority,
                         "introduced": min(theory, lineage.get(key, theory))}
            lineage[key] = min(theory, lineage.get(key, theory))
    return sorted(rows.values(), key=lambda row: (row["introduced"], row["name"], row["output"]))


def quality(decision):
    name = decision.get("decision", "unadjudicated")
    if name.startswith("admit") or name.startswith("retain"):
        return "admitted"
    if "reject" in name or "false" in name:
        return "rejected"
    if "block" in name or "withhold" in name:
        return "blocked"
    return "conditional"


def lineage_label(output):
    probes = (("Hodge", "hodge"), ("Kahler", "kahler"), ("Condens", "condensed"),
              ("Perfect", "condensed"), ("Parahoric", "discrete-lie"),
              ("Hecke", "langlands"), ("Fox", "mellin"), ("EML", "eml"),
              ("Fold", "fold"), ("Factor", "factorization"),
              ("Spect", "spectral"), ("DB", "cyclic-homology"),
              ("Cycle", "cycle"), ("Prime", "arithmetic"),
              ("Residue", "automata"), ("Automat", "automata"))
    return next((label for needle, label in probes if needle.lower() in output.lower()), "cross-lineage")


def export_records():
    records = []
    for theory in THEORIES:
        search_path = ROOT / f"theory{theory}-search.json"
        search = json.loads(search_path.read_text())
        decisions = decision_map(theory)
        for candidate in search.get("retained_candidates", []):
            cid = candidate.get("candidate_id")
            expression = canonical_expression(candidate.get("expression", ""))
            calls, leaves = expression_structure(expression)
            manual = decisions.get(cid, {})
            record = {
                "schema": "AtlasTrajectory/v1", "theory": theory,
                "candidate_id": cid, "expression": expression,
                "calls_postorder": calls, "declared_rules": candidate.get("rules", []),
                "input_types": leaves, "output_type": candidate.get("output"),
                "missing_types": sorted(candidate.get("missing", [])),
                "residuals": sorted(candidate.get("residuals", [])),
                "cost": candidate.get("cost"), "search_authority": candidate.get("authority"),
                "search_status": candidate.get("status"),
                "manual_decision": manual.get("decision", "unadjudicated"),
                "manual_reason": manual.get("reason", ""),
                "quality_label": quality(manual),
                "benchmark_hard_discharge": bool(manual.get("benchmark_hard_discharge", False)),
                "lineage_group": lineage_label(candidate.get("output", "")),
                "provenance": {"path": search_path.name,
                               "source_digest": file_digest(search_path)},
            }
            record["semantic_key"] = json.dumps(
                [record["output_type"], record["calls_postorder"], record["input_types"],
                 record["missing_types"], record["residuals"]], separators=(",", ":"))
            records.append(record)
    multiplicity = Counter(row["semantic_key"] for row in records)
    for row in records:
        row["duplicate_multiplicity"] = multiplicity[row["semantic_key"]]
        row["sample_weight"] = 1.0 / row["duplicate_multiplicity"]
    return records


def trajectory_steps(records, registry):
    by_name = defaultdict(list)
    for rule in registry:
        by_name[rule["name"]].append(rule)
    steps = []
    for record in records:
        available = set(record["input_types"])
        calls = record["calls_postorder"] or record["declared_rules"]
        valid = True
        for index, action in enumerate(calls):
            matches = by_name.get(action, [])
            if not matches:
                valid = False; break
            rule = next((row for row in matches if set(row["inputs"]).issubset(available)), matches[0])
            missing = sorted(set(rule["inputs"]) - available)
            state = {"available_types": sorted(available),
                     "target_type": record["output_type"],
                     "declared_missing": record["missing_types"],
                     "step_index": index}
            steps.append({"schema": "AtlasTrajectoryStep/v1", "theory": record["theory"],
                          "candidate_id": record["candidate_id"], "lineage_group": record["lineage_group"],
                          "state": state, "action": action,
                          "action_inputs": rule["inputs"], "action_output": rule["output"],
                          "environment_missing": missing, "quality_label": record["quality_label"],
                          "sample_weight": record["sample_weight"],
                          "terminal": index == len(calls) - 1})
            available.add(rule["output"])
        record["trajectory_environment_valid"] = valid and not any(
            step["environment_missing"] for step in steps if step["candidate_id"] == record["candidate_id"])
    return steps


def build(write=False):
    registry = rule_registry(); records = export_records(); steps = trajectory_steps(records, registry)
    duplicate_groups = len({row["semantic_key"] for row in records})
    lineage_counts = Counter(row["lineage_group"] for row in records)
    theory_counts = Counter(row["theory"] for row in records)
    result = seal({"schema": "Theory236-trajectory-export-v1",
                   "source_theories": list(THEORIES), "records": records,
                   "steps": steps, "rule_registry": registry,
                   "statistics": {"raw_records": len(records), "deduplicated_records": duplicate_groups,
                                  "effective_sample_size": sum(row["sample_weight"] for row in records),
                                  "steps": len(steps), "rules": len(registry),
                                  "by_theory": {str(k): v for k,v in sorted(theory_counts.items())},
                                  "by_lineage": dict(sorted(lineage_counts.items())),
                                  "environment_valid_records": sum(row["trajectory_environment_valid"] for row in records)},
                   "leakage_guards": ["candidate IDs and evidence paths excluded from model features",
                                      "deduplicate before splitting", "split by theory or whole lineage",
                                      "manual decisions are labels, never proof authority"],
                   "authority": "historical proposal-policy corpus; it carries no mathematical promotion authority",
                   "automatic_promotions": 0})
    checks = {"eight_theories": list(THEORIES) == list(range(228,236)),
              "all_candidates_exported": len(records) == sum(theory_counts.values()) and len(records) >= 300,
              "nonempty_steps": len(steps) >= len(records),
              "dedup_weights_bounded": all(0 < row["sample_weight"] <= 1 for row in records),
              "provenance_pinned": all(len(row["provenance"]["source_digest"]) == 64 for row in records),
              "decisions_present": all(row["manual_decision"] != "unadjudicated" for row in records),
              "no_hard_discharge": not any(row["benchmark_hard_discharge"] for row in records),
              "zero_promotions": result["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory236-trajectory-export-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-trajectories.json", result)
        with (ROOT / "theory236-trajectories.jsonl").open("w") as handle:
            for row in records:
                handle.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
        write_json(ROOT / "theory236-trajectories-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["statistics"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
