#!/usr/bin/env python3
"""Verifier-constrained prior ranker for Theory240 review allocation."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from collections import defaultdict, deque
from pathlib import Path

from theory240_common import ROOT, finalize_panel, load, seal, write_json


MODEL_PATH = Path(os.environ.get("POLY_ML_ROOT", "/home/ogi-agent/poly-ml")) / "theory240" / "Hodge-wall-review-ranker-v1.json"
TARGETS = {"SameCollisionLMHSInstantiation", "RelativeChowSpecialization", "GlobalOrlovFamily",
           "AdmissibleHigherChowCycle", "ProperRelativeCycleCorrespondence"}


def value(row):
    return {"admitted": 3, "rejected-or-negative": 2, "censored-conditional": 1}.get(row.get("quality_label"), 0)


def feature(row):
    return (row.get("search_authority", "unknown"), row.get("construction_shape", "unknown"), bool(row.get("rich_state", {}).get("native_debt", True)))


def fit(rows):
    groups, auth, total = defaultdict(lambda: [0.0, 0.0]), defaultdict(lambda: [0.0, 0.0]), [0.0, 0.0]
    for row in rows:
        weight = float(row.get("sample_weight", 1.0)); score = value(row)
        for bucket in (groups[feature(row)], auth[row.get("search_authority", "unknown")], total):
            bucket[0] += weight * score; bucket[1] += weight
    mean = lambda pair: pair[0] / pair[1] if pair[1] else 0.0
    return seal({"schema": "Theory240-prior-Hodge-wall-ranker-v1", "training_boundary": "through Theory239 only",
                 "training_records": len(rows), "global_mean": mean(total),
                 "feature_means": {json.dumps(k): mean(v) for k, v in sorted(groups.items())},
                 "authority_means": {k: mean(v) for k, v in sorted(auth.items())},
                 "features": ["authority ceiling", "construction shape", "native debt", "cost"],
                 "feature_firewall": ["no Theory240 labels", "no candidate id", "no prose", "no promotion authority"],
                 "RL_enabled": False, "promotion_authority": False, "automatic_promotions": 0})


def predict(model, row):
    base = model["feature_means"].get(json.dumps(feature(row)), model["authority_means"].get(row.get("search_authority", "unknown"), model["global_mean"]))
    return base - .01 * min(50, row.get("cost", 0))


def ordered(rows, mode, model):
    stable = lambda row: hashlib.sha256(row["semantic_key"].encode()).hexdigest()
    if mode == "flat": return list(rows)
    if mode == "low-cost": return sorted(rows, key=lambda r: (r.get("cost", 0), stable(r)))
    ranked = sorted(rows, key=lambda r: (-predict(model, r), r.get("cost", 0), stable(r)))
    if mode == "prior-trained": return ranked
    groups = defaultdict(deque)
    for row in ranked: groups[(row["lineage_group"], row["construction_shape"])].append(row)
    output, keys = [], sorted(groups)
    while keys:
        next_keys = []
        for key in keys:
            output.append(groups[key].popleft())
            if groups[key]: next_keys.append(key)
        keys = next_keys
    return output


def summarize(mode, rows, budget):
    seen = rows[:budget]
    return {"policy": mode, "budget": budget, "reviewed": len(seen),
            "manual_value": sum(map(value, seen)),
            "admitted": sum(row["quality_label"] == "admitted" for row in seen),
            "rejected": sum(row["quality_label"] == "rejected-or-negative" for row in seen),
            "conditional": sum(row["quality_label"] == "censored-conditional" for row in seen),
            "target_interfaces": len(TARGETS & {row["output_type"] for row in seen}),
            "lineage_diversity": len({row["lineage_group"] for row in seen}),
            "candidate_ids": [row["candidate_id"] for row in seen]}


def build(write=False):
    trajectories = load("theory240-trajectories.json")
    prior = [row for row in trajectories["records"] if row.get("theory", 0) <= 239]
    current = [row for row in trajectories["records"] if row.get("theory") == 240]
    model = fit(prior); modes = ("flat", "low-cost", "prior-trained", "stratified-prior")
    orders = {mode: ordered(current, mode, model) for mode in modes}
    budgets = tuple(dict.fromkeys((8, 16, 32, len(current))))
    comparisons = [summarize(mode, orders[mode], budget) for budget in budgets for mode in modes]
    model_text = json.dumps(model, sort_keys=True, indent=2) + "\n"
    result = seal({
        "schema": "Theory240-verifier-constrained-trajectory-policy-v1",
        "trajectory_digest": trajectories["digest"],
        "model": {"path": str(MODEL_PATH), "digest": model["digest"],
                  "sha256": hashlib.sha256(model_text.encode()).hexdigest()},
        "comparisons": comparisons,
        "selected_policy": "stratified-prior",
        "review_queue": [row["candidate_id"] for row in orders["stratified-prior"]],
        "verdict": "prior ranking changes review order but not types, debt, checker budget, authority, or manual verdict",
        "RL_readiness": "not enabled: one bounded wall campaign is insufficient for return-conditioned training",
        "RL_enabled": False, "automatic_promotions": 0,
    })
    full = [row for row in comparisons if row["budget"] == len(current)]
    checks = {
        "prior_only": model["training_records"] == len(prior),
        "current_matches_search": len(current) == load("theory240-search.json")["candidate_count"],
        "four_policies": len({row["policy"] for row in comparisons}) == 4,
        "equal_budget": len(comparisons) == 4 * len(budgets),
        "full_budget_invariant": len({(r["manual_value"], r["admitted"], r["rejected"], r["conditional"]) for r in full}) == 1,
        "five_targets_at_full_budget": all(r["target_interfaces"] == 5 for r in full),
        "queue_complete": len(result["review_queue"]) == len(current) == len(set(result["review_queue"])),
        "model_no_authority": not model["promotion_authority"],
        "RL_disabled": not result["RL_enabled"] and not model["RL_enabled"],
        "zero_promotions": result["automatic_promotions"] == model["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory240-trajectory-policy-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        MODEL_PATH.parent.mkdir(parents=True, exist_ok=True); MODEL_PATH.write_text(model_text)
        write_json(ROOT / "theory240-trajectory-policy.json", result)
        write_json(ROOT / "theory240-trajectory-policy-computation-panel.json", panel)
        (ROOT / "theory240-trajectory-policy.md").write_text(
            "# Theory 240 trajectory-policy evaluation\n\nThe prior-trained, lineage-stratified ranker allocates review attention only. All 41 candidates still pass through the same deterministic checks and complete manual adjudication; reinforcement learning remains disabled.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "comparisons": len(result["comparisons"]),
                      "queue": len(result["review_queue"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
