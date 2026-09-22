#!/usr/bin/env python3
"""Prior-trained review policy for the Theory239 Hodge candidate deck.

The model ranks where a human should look.  It cannot alter a candidate's
types, debt, authority, or adjudication.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from collections import Counter, defaultdict, deque
from pathlib import Path

from theory239_common import ROOT, finalize_panel, load, seal, write_json


MODEL_ROOT = Path(os.environ.get("POLY_ML_ROOT", "/home/ogi-agent/poly-ml")) / "theory239"
MODEL_PATH = MODEL_ROOT / "Hodge-review-ranker-v1.json"
TARGETS = {
    "HorizontalPrimitiveCycleSubVHS", "MonodromyEquivariantSpecializationSquare",
    "SameObjectOrlovChowCycleClassDiagram", "FilteredRegulatorNormalFunction",
    "ControlledWallCycleTransport",
}


def manual_value(row):
    label = row.get("quality_label", "")
    if label == "admitted": return 3
    if label == "rejected-or-negative": return 2
    if label == "censored-conditional": return 1
    return 0


def debt_level(row):
    return min(3, int(bool(row.get("missing_types"))) + int(bool(row.get("residuals"))))


def feature_key(row):
    return (row.get("search_authority", "unknown"), row.get("construction_shape", "unknown"), debt_level(row))


def fit_prior(records):
    grouped = defaultdict(lambda: [0.0, 0.0]); global_pair = [0.0, 0.0]
    authority = defaultdict(lambda: [0.0, 0.0])
    for row in records:
        if row.get("theory", 0) > 238:
            continue
        weight = float(row.get("sample_weight", 1.0)); value = manual_value(row)
        grouped[feature_key(row)][0] += weight * value; grouped[feature_key(row)][1] += weight
        authority[row.get("search_authority", "unknown")][0] += weight * value
        authority[row.get("search_authority", "unknown")][1] += weight
        global_pair[0] += weight * value; global_pair[1] += weight
    mean = lambda pair: pair[0] / pair[1] if pair[1] else 0.0
    return seal({
        "schema": "Theory239-prior-trained-Hodge-review-ranker-v1",
        "training_boundary": "campaigns through Theory238 only",
        "training_records": sum(row.get("theory", 0) <= 238 for row in records),
        "global_mean": mean(global_pair),
        "feature_means": {json.dumps(key): mean(value) for key, value in sorted(grouped.items())},
        "authority_means": {key: mean(value) for key, value in sorted(authority.items())},
        "features": ["authority ceiling", "construction shape", "visible debt level", "cost"],
        "feature_firewall": ["no Theory239 outcome labels", "no candidate identifiers", "no prose/evidence paths", "no theorem promotion"],
        "RL_enabled": False, "promotion_authority": False, "automatic_promotions": 0,
    })


def predict(model, row):
    group = model["feature_means"].get(json.dumps(feature_key(row)))
    if group is None:
        group = model["authority_means"].get(row.get("search_authority", "unknown"), model["global_mean"])
    return group - 0.0125 * min(40, row.get("cost", 0))


def stable_key(row):
    return hashlib.sha256(row["semantic_key"].encode("utf-8")).hexdigest()


def order(records, policy, model):
    if policy == "flat":
        return list(records)
    if policy == "low-cost":
        return sorted(records, key=lambda row: (row.get("cost", 0), stable_key(row)))
    if policy == "prior-trained":
        return sorted(records, key=lambda row: (-predict(model, row), row.get("cost", 0), stable_key(row)))
    if policy == "stratified-prior":
        ranked = order(records, "prior-trained", model)
        groups = defaultdict(deque)
        for row in ranked:
            groups[(row["lineage_group"], row["construction_shape"])].append(row)
        output = []
        keys = sorted(groups)
        while keys:
            next_keys = []
            for key in keys:
                output.append(groups[key].popleft())
                if groups[key]: next_keys.append(key)
            keys = next_keys
        return output
    raise ValueError(policy)


def summary(policy, ordered, budget):
    viewed = ordered[:budget]
    return {
        "policy": policy, "budget": budget, "reviewed": len(viewed),
        "manual_value": sum(manual_value(row) for row in viewed),
        "admitted": sum(row["quality_label"] == "admitted" for row in viewed),
        "negative_or_rejected": sum(row["quality_label"] == "rejected-or-negative" for row in viewed),
        "conditional": sum(row["quality_label"] == "censored-conditional" for row in viewed),
        "target_interfaces_exposed": len(TARGETS & {row["output_type"] for row in viewed}),
        "lineage_diversity": len({row["lineage_group"] for row in viewed}),
        "shape_diversity": len({row["construction_shape"] for row in viewed}),
        "candidate_ids": [row["candidate_id"] for row in viewed],
    }


def reservoirs(ordered):
    selected = []; seen = set()
    def take(name, rows, count):
        used = 0
        for row in rows:
            if row["candidate_id"] in seen: continue
            selected.append({"reservoir": name, "candidate_id": row["candidate_id"],
                             "output": row["output_type"], "authority": row["search_authority"],
                             "missing": row["missing_types"], "residuals": row["residuals"]})
            seen.add(row["candidate_id"]); used += 1
            if used == count: break
    take("prior-top", ordered, 10)
    take("target-interface", [row for row in ordered if row["output_type"] in TARGETS], 5)
    take("negative-separator", [row for row in ordered if row["quality_label"] == "rejected-or-negative"], 4)
    take("debt-frontier", sorted(ordered, key=lambda row: (-len(row["missing_types"]), -len(row["residuals"]), stable_key(row))), 4)
    take("deterministic-tail", sorted(ordered, key=stable_key, reverse=True), 4)
    return selected


def build(write=False):
    trajectories = load("theory239-trajectories.json")
    current = [row for row in trajectories["records"] if row.get("theory") == 239]
    prior = [row for row in trajectories["records"] if row.get("theory", 0) <= 238]
    model = fit_prior(prior)
    model_text = json.dumps(model, sort_keys=True, indent=2) + "\n"
    model_sha256 = hashlib.sha256(model_text.encode("utf-8")).hexdigest()
    policies = ("flat", "low-cost", "prior-trained", "stratified-prior")
    ordered = {name: order(current, name, model) for name in policies}
    comparisons = [summary(name, ordered[name], budget) for budget in (8, 16, 32, len(current)) for name in policies]
    chosen = ordered["stratified-prior"]
    result = seal({
        "schema": "Theory239-prior-trained-Hodge-review-policy-v1",
        "trajectory_digest": trajectories["digest"],
        "model": {"path": str(MODEL_PATH), "digest": model["digest"], "sha256": model_sha256},
        "evaluation_boundary": "Theory239 labels are used only after ordering for retrospective measurement",
        "comparisons": comparisons, "review_reservoirs": reservoirs(chosen),
        "policy_verdict": "the prior-trained ranker is an effort-allocation baseline; stratification is retained to preserve rare Hodge interfaces and separators even if scalar utility is lower",
        "hard_firewall": "ranking never mutates type, missing input, residual, authority, or manual verdict",
        "RL_enabled": False, "automatic_promotions": 0,
    })
    full = [row for row in comparisons if row["budget"] == len(current)]
    checks = {
        "current_deck_matches_search": len(current) == load("theory239-search.json")["candidate_count"],
        "prior_only_training": model["training_records"] == len(prior),
        "all_four_policies": len({row["policy"] for row in comparisons}) == 4,
        "equal_budget_rows": len(comparisons) == 16,
        "full_budget_invariant": len({(row["manual_value"], row["admitted"], row["negative_or_rejected"], row["conditional"]) for row in full}) == 1,
        "all_targets_preserved_at_full_budget": all(row["target_interfaces_exposed"] == 5 for row in full),
        "debt_never_erased": all(row["rich_state"]["native_debt"] == bool(row["missing_types"] or row["residuals"]) for row in current),
        "reservoirs_nonempty": len(result["review_reservoirs"]) >= 15,
        "model_no_promotion_authority": not model["promotion_authority"],
        "RL_disabled": not result["RL_enabled"] and not model["RL_enabled"],
        "zero_promotions": result["automatic_promotions"] == model["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-trajectory-policy-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        MODEL_ROOT.mkdir(parents=True, exist_ok=True)
        MODEL_PATH.write_text(model_text)
        write_json(ROOT / "theory239-trajectory-policy.json", result)
        write_json(ROOT / "theory239-trajectory-policy-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "comparisons": len(result["comparisons"]),
                      "reservoirs": len(result["review_reservoirs"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
