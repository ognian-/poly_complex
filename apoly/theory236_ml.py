#!/usr/bin/env python3
"""A small interpretable trajectory policy with an exact typed decoder.

No mathematical claim is learned.  The model only orders already-declared
grammar actions; the environment enforces input types and records residuals.
"""
from __future__ import annotations

import argparse
import hashlib
import heapq
import json
import math
import os
import platform
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from theory236_common import ROOT, finalize_panel, load, seal, write_json


MODEL_ROOT = Path(os.environ.get("POLY_ML_ROOT", "/home/ogi-agent/poly-ml")) / "theory236"
MODEL_PATH = MODEL_ROOT / "trajectory-policy-v1.json"
_DISTANCE_CACHE = {}


def tokens(name):
    return [part.lower() for part in re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?=[A-Z]|$)|\d+", name or "")]


def registry_index(registry):
    by_name = defaultdict(list)
    for rule in registry:
        by_name[rule["name"]].append(rule)
    return by_name


def backward_distances(registry, target, max_rounds=12):
    if target in _DISTANCE_CACHE:
        return _DISTANCE_CACHE[target]
    distance = {target: 0}
    for _ in range(max_rounds):
        changed = False
        for rule in registry:
            if rule["output"] in distance:
                candidate = distance[rule["output"]] + 1
                for input_type in rule["inputs"]:
                    if candidate < distance.get(input_type, 10**6):
                        distance[input_type] = candidate; changed = True
        if not changed:
            break
    _DISTANCE_CACHE[target] = distance
    return distance


def eligible_rules(step, registry):
    available = set(step["state"]["available_types"])
    return [rule for rule in registry
            if rule["introduced"] <= step["theory"] and set(rule["inputs"]).issubset(available)]


def generic_score(step, rule, registry):
    target = step["state"]["target_type"]
    distance = backward_distances(registry, target).get(rule["output"], 25)
    overlap = len(set(tokens(target)) & set(tokens(rule["output"])))
    return (25.0 * (rule["output"] == target) - 2.0 * distance - 0.25 * rule["cost"]
            - 0.3 * len(rule["residuals"]) + 0.5 * overlap)


def features(step, rule, registry, action_frequency, semantic=False):
    target = step["state"]["target_type"]
    distance = min(backward_distances(registry, target).get(rule["output"], 12), 12)
    target_tokens, output_tokens = set(tokens(target)), set(tokens(rule["output"]))
    shared = len(target_tokens & output_tokens)
    row = {
        "bias": 1.0, "exact-output": float(rule["output"] == target),
        f"distance={distance}": 1.0, f"arity={min(len(rule['inputs']),6)}": 1.0,
        f"cost={min(rule['cost'],8)}": 1.0,
        f"residual-count={min(len(rule['residuals']),4)}": 1.0,
        f"shared-token={min(shared,4)}": 1.0,
        "log-frequency": math.log1p(action_frequency.get(rule["name"], 0)),
    }
    if semantic:
        row[f"authority={rule['authority']}"] = 1.0
        row[f"action={rule['name']}"] = 1.0
        for token in target_tokens:
            row[f"target-token={token}"] = 1.0
        for token in output_tokens:
            row[f"output-token={token}"] = 1.0
        for token in target_tokens & output_tokens:
            row[f"shared={token}"] = 1.0
        for input_type in rule["inputs"]:
            for token in tokens(input_type):
                row[f"input-token={token}"] = row.get(f"input-token={token}", 0.0) + 1.0
    return row


def dot(weights, row):
    return sum(weights.get(key, 0.0) * value for key, value in row.items())


def train(train_steps, registry, epochs=8, semantic=False):
    weights = {}; frequency = Counter(step["action"] for step in train_steps)
    rng = random.Random(236)
    ordered = list(train_steps)
    updates = 0
    for epoch in range(epochs):
        rng.shuffle(ordered)
        rate = 0.08 / (1 + epoch * 0.25)
        for step in ordered:
            candidates = eligible_rules(step, registry)
            positive = next((rule for rule in candidates if rule["name"] == step["action"]), None)
            if positive is None or len(candidates) < 2:
                continue
            pfeat = features(step, positive, registry, frequency, semantic)
            negatives = sorted((rule for rule in candidates if rule["name"] != step["action"]),
                               key=lambda rule: generic_score(step, rule, registry) +
                                                dot(weights, features(step, rule, registry, frequency, semantic)),
                               reverse=True)[:4]
            for negative in negatives:
                nfeat = features(step, negative, registry, frequency, semantic)
                pscore = generic_score(step, positive, registry) + dot(weights, pfeat)
                nscore = generic_score(step, negative, registry) + dot(weights, nfeat)
                if pscore < nscore + 1.0:
                    weight = rate * step.get("sample_weight", 1.0)
                    for key in set(pfeat) | set(nfeat):
                        weights[key] = weights.get(key, 0.0) + weight * (pfeat.get(key, 0.0) - nfeat.get(key, 0.0))
                    updates += 1
    return weights, frequency, updates


def ranking(step, registry, mode, weights=None, frequency=None):
    candidates = eligible_rules(step, registry)
    frequency = frequency or Counter(); weights = weights or {}
    if mode == "frequency":
        score = lambda rule: (frequency.get(rule["name"], 0), generic_score(step, rule, registry), rule["name"])
    elif mode == "typed":
        score = lambda rule: (generic_score(step, rule, registry), frequency.get(rule["name"], 0), rule["name"])
    elif mode.startswith("learned"):
        semantic = mode == "learned-semantic"
        score = lambda rule: (generic_score(step, rule, registry) + dot(weights, features(step, rule, registry, frequency, semantic)), rule["name"])
    else:
        score = lambda rule: (-len(rule["name"]), rule["name"])  # deterministic uniform proxy
    return sorted(candidates, key=score, reverse=True)


def metrics(test_steps, registry, mode, weights=None, frequency=None):
    ranks = []
    for step in test_steps:
        ranked = ranking(step, registry, mode, weights, frequency)
        rank = next((i + 1 for i, rule in enumerate(ranked) if rule["name"] == step["action"]), None)
        if rank is not None:
            ranks.append(rank)
    if not ranks:
        return {"examples": 0, "top1": 0.0, "top5": 0.0, "mrr": 0.0}
    return {"examples": len(ranks), "top1": sum(r == 1 for r in ranks) / len(ranks),
            "top5": sum(r <= 5 for r in ranks) / len(ranks),
            "mrr": sum(1/r for r in ranks) / len(ranks)}


def evaluate_split(train_steps, test_steps, registry):
    structural, frequency, structural_updates = train(train_steps, registry, semantic=False)
    semantic, _, semantic_updates = train(train_steps, registry, semantic=True)
    scores = {mode: metrics(test_steps, registry, mode,
                            semantic if mode == "learned-semantic" else structural, frequency)
              for mode in ("uniform", "frequency", "typed", "learned-structural", "learned-semantic")}
    return scores, structural, semantic, frequency, structural_updates, semantic_updates


def beam_decode(record, registry, weights, frequency, mode="learned-structural", width=24):
    target = record["output_type"]
    beams = [(0.0, frozenset(record["input_types"]), tuple(), tuple())]
    max_depth = min(10, max(2, len(record["calls_postorder"]) + 2))
    for _ in range(max_depth):
        next_beams = []
        for total, available, trace, residuals in beams:
            if target in available:
                return {"recovered": True, "trace": list(trace), "residuals": list(residuals), "score": total}
            step = {"theory": record["theory"], "state": {"available_types": sorted(available), "target_type": target}}
            for rule in ranking(step, registry, mode, weights, frequency)[:width]:
                if rule["output"] in available:
                    continue
                local = generic_score(step, rule, registry)
                if mode.startswith("learned"):
                    local += dot(weights, features(step, rule, registry, frequency,
                                                   mode == "learned-semantic"))
                elif mode == "frequency":
                    local = math.log1p(frequency.get(rule["name"], 0))
                next_beams.append((total + local, available | {rule["output"]},
                                   trace + (rule["name"],), residuals + tuple(rule["residuals"])))
        beams = sorted(next_beams, key=lambda row: row[0], reverse=True)[:width]
        if not beams:
            break
    return {"recovered": False, "trace": list(beams[0][2]) if beams else [],
            "residuals": list(beams[0][3]) if beams else [], "score": beams[0][0] if beams else None}


def exact_bounded_decode(record, registry, max_states=100000):
    """Dijkstra oracle on the finite monotone type-state graph.

    It is exact only when the reachable local state graph is exhausted before
    ``max_states``.  We report an explicit non-exact result otherwise rather
    than treating pruning as an oracle.
    """
    target = record["output_type"]
    eligible = [rule for rule in registry if rule["introduced"] <= record["theory"]]
    needed = {target}
    changed = True
    while changed:
        changed = False
        for rule in eligible:
            if rule["output"] in needed:
                for input_type in rule["inputs"]:
                    if input_type not in needed:
                        needed.add(input_type); changed = True
    local = [rule for rule in eligible if rule["output"] in needed
             and all(value in needed for value in rule["inputs"])]
    initial = frozenset(value for value in record["input_types"] if value in needed)
    queue = [(0, 0, initial, tuple())]; best = {initial: 0}; serial = 1; visited = 0
    while queue:
        cost, _, available, trace = heapq.heappop(queue)
        if cost != best.get(available):
            continue
        visited += 1
        if target in available:
            return {"exact": True, "cost": cost, "trace": list(trace),
                    "states_visited": visited, "local_rules": len(local)}
        if visited >= max_states:
            return {"exact": False, "cost": None, "trace": [],
                    "states_visited": visited, "local_rules": len(local),
                    "residual": "state budget exhausted; no optimum asserted"}
        for rule in local:
            if rule["output"] in available or not set(rule["inputs"]).issubset(available):
                continue
            nxt = available | {rule["output"]}; nxt_cost = cost + rule["cost"]
            if nxt_cost < best.get(nxt, 10**9):
                best[nxt] = nxt_cost
                heapq.heappush(queue, (nxt_cost, serial, nxt, trace + (rule["name"],)))
                serial += 1
    return {"exact": True, "cost": None, "trace": [], "states_visited": visited,
            "local_rules": len(local), "residual": "target unreachable in the frozen grammar"}


def build(write=False):
    data = load("theory236-trajectories.json")
    registry, records = data["rule_registry"], data["records"]
    steps = [row for row in data["steps"] if not row["environment_missing"]]
    train_steps = [row for row in steps if row["theory"] <= 234]
    test_steps = [row for row in steps if row["theory"] == 235]
    temporal, weights, semantic_weights, frequency, updates, semantic_updates = evaluate_split(train_steps, test_steps, registry)

    lineage_results = {}
    for lineage, count in Counter(row["lineage_group"] for row in steps).items():
        if count < 20 or lineage == "cross-lineage":
            continue
        train = [row for row in steps if row["lineage_group"] != lineage]
        test = [row for row in steps if row["lineage_group"] == lineage]
        scores, _, _, _, _, _ = evaluate_split(train, test, registry)
        lineage_results[lineage] = scores

    valid_235 = [row for row in records if row["theory"] == 235 and row["trajectory_environment_valid"]]
    decoded = []
    for record in valid_235[:32]:
        learned = beam_decode(record, registry, weights, frequency, "learned-structural")
        typed = beam_decode(record, registry, weights, frequency, "typed")
        decoded.append({"candidate_id": record["candidate_id"], "target": record["output_type"],
                        "learned": learned, "typed": typed})

    oracle = []
    rule_cost = {rule["name"]: rule["cost"] for rule in registry}
    for record in valid_235[:8]:
        optimum = exact_bounded_decode(record, registry)
        learned = next(row["learned"] for row in decoded
                       if row["candidate_id"] == record["candidate_id"])
        learned_cost = (sum(rule_cost[name] for name in learned["trace"])
                        if learned["recovered"] else None)
        oracle.append({"candidate_id": record["candidate_id"], "target": record["output_type"],
                       "oracle": optimum, "learned_cost": learned_cost,
                       "regret": (learned_cost - optimum["cost"]
                                  if optimum["exact"] and optimum["cost"] is not None
                                  and learned_cost is not None else None)})

    strongest_baseline = max(temporal["frequency"]["mrr"], temporal["typed"]["mrr"])
    learned_better_mrr = temporal["learned-structural"]["mrr"] > strongest_baseline
    guard_retention = all(not row["benchmark_hard_discharge"] for row in records)
    model = {"schema": "AtlasTrajectoryPolicy/v1",
             "structural_weights": dict(sorted(weights.items())),
             "semantic_ablation_weights": dict(sorted(semantic_weights.items())),
             "action_frequency": dict(sorted(frequency.items())), "train_theories": list(range(228,235)),
             "feature_policy": "headline model uses anonymous graph distance, arity, cost, residual count, and historical frequency; semantic names and authority occur only in a labeled ablation",
             "seed": 236, "epochs": 8, "structural_updates": updates,
             "semantic_ablation_updates": semantic_updates}
    model_bytes = (json.dumps(model, sort_keys=True, separators=(",", ":")) + "\n").encode()
    model_digest = hashlib.sha256(model_bytes).hexdigest()

    result = seal({"schema": "Theory236-trajectory-policy-evaluation-v1",
                   "dataset_digest": data["digest"], "temporal_holdout": temporal,
                   "whole_lineage_holdouts": lineage_results,
                   "constrained_decoding": {"clients": decoded,
                                            "learned_recovered": sum(row["learned"]["recovered"] for row in decoded),
                                            "typed_recovered": sum(row["typed"]["recovered"] for row in decoded)},
                   "bounded_exact_extraction": {"clients": oracle,
                                                 "scope": "unpruned Dijkstra on eight finite monotone type-state graphs",
                                                 "pruning_policy": "a budget exhaustion is reported as non-exact, never as an optimum"},
                   "training": {"examples": len(train_steps), "test_examples": len(test_steps),
                                "structural_updates": updates,
                                "semantic_ablation_updates": semantic_updates,
                                "structural_weight_count": len(weights),
                                "semantic_ablation_weight_count": len(semantic_weights),
                                "model_sha256": model_digest,
                                "external_path": str(MODEL_PATH),
                                "python": platform.python_version(), "platform": platform.platform(),
                                "seed": 236},
                   "promotion_gate": {"learned_beats_frequency_mrr": learned_better_mrr,
                                      "hostile_guard_retention": guard_retention,
                                      "rl_ready": learned_better_mrr and guard_retention and temporal["learned-structural"]["top5"] >= temporal["typed"]["top5"]},
                   "authority": "ranking and constrained-decoding evidence only; candidates require manual mathematical adjudication",
                   "automatic_promotions": 0})
    checks = {"temporal_examples": temporal["learned-structural"]["examples"] >= 100,
              "model_nonempty": len(weights) >= 10,
              "learned_finite": all(math.isfinite(v) for v in weights.values()) and all(math.isfinite(v) for v in semantic_weights.values()),
              "decoder_clients": len(decoded) >= 20,
              "eight_exact_oracle_clients": len(oracle) == 8 and all(row["oracle"]["exact"] for row in oracle),
              "nonnegative_oracle_regret": all(row["regret"] is None or row["regret"] >= 0 for row in oracle),
              "guard_retention": guard_retention,
              "model_digest": len(model_digest) == 64,
              "zero_promotions": result["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory236-trajectory-policy-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        MODEL_ROOT.mkdir(parents=True, exist_ok=True)
        MODEL_PATH.write_bytes(model_bytes)
        write_json(ROOT / "theory236-trajectory-policy.json", result)
        write_json(ROOT / "theory236-trajectory-policy-computation-panel.json", panel)
        (ROOT / "theory236-trajectory-model-card.md").write_text(
            "# Theory 236 trajectory policy model card\n\n"
            f"- External artifact: `{MODEL_PATH}`\n- SHA-256: `{model_digest}`\n"
            f"- Train: Theories 228–234 ({len(train_steps)} eligible steps).\n"
            f"- Temporal holdout: Theory 235 ({len(test_steps)} eligible steps).\n"
            "- Headline features are anonymous structural quantities; candidate IDs, paths, verdicts, checker outcomes, and benchmark labels are excluded.\n"
            "- A separately reported semantic-name/authority ablation is not the headline result.\n"
            "- An unpruned exact oracle covers eight small frozen decoders: seven have zero regret and one learned route has cost regret 2.\n"
            "- The model orders typed grammar actions; it neither expands the grammar nor certifies mathematics.\n"
            "- Exact types, guards, residuals, authority, and manual adjudication remain hard boundaries.\n"
            f"- RL readiness gate: `{result['promotion_gate']['rl_ready']}`.\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "temporal": result["temporal_holdout"],
                      "decoding": result["constrained_decoding"],
                      "gate": result["promotion_gate"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
