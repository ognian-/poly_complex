#!/usr/bin/env python3
"""Theory 237 hierarchical, verifier-constrained trajectory policy.

This module deliberately keeps learning below the authority boundary.  Four
small deterministic components order a finite, version-pinned grammar.  A
separate verifier rejects ill-typed or authority-invalid actions, and an
unpruned Dijkstra/Pareto routine measures regret on small complete local
state graphs.  No score proves or promotes a mathematical statement.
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
from collections import Counter, defaultdict
from pathlib import Path

from theory237_common import ROOT, finalize_panel, load, seal, write_json
from theory236_ml import (
    backward_distances,
    dot,
    features as rule_features,
    generic_score,
    metrics as rule_metrics,
    ranking as rule_ranking,
    train as train_rule_ranker,
)


SEED = 237
MODEL_ROOT = Path(os.environ.get("POLY_ML_ROOT", "/home/ogi-agent/poly-ml")) / "theory237"
MODEL_PATH = MODEL_ROOT / "trajectory-hierarchy-v1.json"
EXACT_AUTHORITIES = {
    "finite-exact", "bounded-exact", "analytic-exact", "negative-exact",
    "formal-construction", "computational", "mixed-exact-source",
}
AUTHORITY_DEBT = {
    "finite-exact": 0, "bounded-exact": 0, "analytic-exact": 0,
    "negative-exact": 0, "formal-construction": 0, "computational": 0,
    "mixed-exact-source": 1, "source-scoped": 1, "comparison": 1,
    "conditional": 2, "bounded-schema": 2, "schema": 2, "method": 2,
    "proposal": 3, "analogy": 4, "blocked": 8, "rejected-control": 12,
}


def tokens(name):
    return [part.lower() for part in re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?=[A-Z]|$)|\d+", name or "")]


def sparse_dot(weights, row):
    return sum(weights.get(key, 0.0) * value for key, value in row.items())


def add_scaled(weights, row, scale):
    for key, value in row.items():
        weights[key] = weights.get(key, 0.0) + scale * value


def record_features(record, registry, semantic=False):
    """Features visible before a route is selected.

    Headline features are anonymous counts and dependency-graph degrees.  In
    particular, candidate id, manual verdict, checker result, proof path, and
    the actual call sequence are absent.  Semantic tokens are confined to the
    explicitly labeled ablation.
    """
    producers = [rule for rule in registry if rule["introduced"] <= record["theory"]
                 and rule["output"] == record["output_type"]]
    row = {
        "bias": 1.0,
        "input-count": min(len(record["input_types"]), 10) / 10.0,
        "missing-count": min(len(record["missing_types"]), 6) / 6.0,
        "residual-count": min(len(record["residuals"]), 6) / 6.0,
        "producer-count": min(len(producers), 8) / 8.0,
        "min-producer-cost": min((rule["cost"] for rule in producers), default=9) / 9.0,
        "max-producer-arity": min(max((len(rule["inputs"]) for rule in producers), default=0), 10) / 10.0,
        "has-missing": float(bool(record["missing_types"])),
        "has-residual": float(bool(record["residuals"])),
        "single-input": float(len(record["input_types"]) == 1),
        "many-input": float(len(record["input_types"]) >= 4),
    }
    if semantic:
        row[f"authority={record['search_authority']}"] = 1.0
        for value in [record["output_type"], *record["input_types"]]:
            prefix = "target-token" if value == record["output_type"] else "input-token"
            for token in tokens(value):
                row[f"{prefix}={token}"] = row.get(f"{prefix}={token}", 0.0) + 1.0
    return row


def train_multiclass(records, registry, label_key, semantic=False, epochs=24):
    labels = sorted({record[label_key] for record in records})
    weights = {label: {} for label in labels}
    rng = random.Random(SEED + (11 if semantic else 0) + len(labels))
    ordered = list(records)
    updates = 0
    for epoch in range(epochs):
        rng.shuffle(ordered)
        rate = 0.14 / (1.0 + epoch * 0.18)
        for record in ordered:
            row = record_features(record, registry, semantic)
            scored = sorted(((sparse_dot(weights[label], row), label) for label in labels),
                            key=lambda pair: (pair[0], pair[1]), reverse=True)
            predicted = scored[0][1]
            truth = record[label_key]
            if predicted != truth:
                add_scaled(weights[truth], row, rate * record.get("sample_weight", 1.0))
                add_scaled(weights[predicted], row, -rate * record.get("sample_weight", 1.0))
                updates += 1
    return weights, labels, updates


def multiclass_ranking(record, registry, weights, labels, semantic=False):
    row = record_features(record, registry, semantic)
    return [label for _, label in sorted(
        ((sparse_dot(weights[label], row), label) for label in labels),
        key=lambda pair: (pair[0], pair[1]), reverse=True)]


def multiclass_metrics(records, registry, weights, labels, label_key, semantic=False):
    ranks, unseen = [], 0
    confusion = Counter()
    for record in records:
        truth = record[label_key]
        ranked = multiclass_ranking(record, registry, weights, labels, semantic)
        predicted = ranked[0] if ranked else None
        confusion[(truth, predicted)] += 1
        if truth not in labels:
            unseen += 1
            continue
        ranks.append(ranked.index(truth) + 1)
    denominator = len(records) or 1
    return {
        "examples": len(records),
        "known-label-examples": len(ranks),
        "unseen-label-examples": unseen,
        "top1-all": sum(rank == 1 for rank in ranks) / denominator,
        "top3-all": sum(rank <= 3 for rank in ranks) / denominator,
        "mrr-all": sum(1.0 / rank for rank in ranks) / denominator,
        "top1-known": sum(rank == 1 for rank in ranks) / len(ranks) if ranks else 0.0,
        "confusion": {f"{truth}->{prediction}": count
                      for (truth, prediction), count in sorted(confusion.items())},
    }


def majority_metrics(train_records, test_records, label_key):
    majority = Counter(record[label_key] for record in train_records).most_common(1)[0][0]
    return {"majority_label": majority, "examples": len(test_records),
            "top1-all": sum(record[label_key] == majority for record in test_records) / max(1, len(test_records))}


def structural_shape(record):
    """Pre-route shape schema, learned in Theory 237 as an explicit type rule."""
    if record["missing_types"]:
        return "abductive-hole"
    if record["residuals"]:
        return "residual-corrected"
    producers = 1  # a direct/composite decision needs a learned fallback below
    return "direct" if producers == 1 else "composite"


def train_shape_table(records, registry, semantic=False):
    """A transparent conditional-frequency predictor, not a truth model."""
    table = defaultdict(Counter)
    fallback = Counter()
    for record in records:
        feat = record_features(record, registry, semantic)
        key = (
            int(feat["has-missing"]), int(feat["has-residual"]),
            min(len(record["input_types"]), 4), min(int(round(feat["producer-count"] * 8)), 4),
        )
        if semantic:
            key += (record["lineage_group"], record["search_authority"])
        table[key][record["construction_shape"]] += 1
        fallback[record["construction_shape"]] += 1
    return {str(key): dict(counts) for key, counts in table.items()}, dict(fallback)


def shape_key(record, registry, semantic=False):
    feat = record_features(record, registry, semantic)
    key = (int(feat["has-missing"]), int(feat["has-residual"]),
           min(len(record["input_types"]), 4), min(int(round(feat["producer-count"] * 8)), 4))
    if semantic:
        key += (record["lineage_group"], record["search_authority"])
    return str(key)


def predict_shape(record, registry, table, fallback, semantic=False):
    counts = table.get(shape_key(record, registry, semantic), fallback)
    return sorted(counts, key=lambda label: (counts[label], label), reverse=True)[0]


def shape_metrics(records, registry, table, fallback, semantic=False):
    confusion = Counter()
    for record in records:
        prediction = predict_shape(record, registry, table, fallback, semantic)
        confusion[(record["construction_shape"], prediction)] += 1
    correct = sum(count for (truth, prediction), count in confusion.items() if truth == prediction)
    return {"examples": len(records), "accuracy": correct / max(1, len(records)),
            "confusion": {f"{truth}->{prediction}": count
                          for (truth, prediction), count in sorted(confusion.items())}}


def solve_ridge(rows, targets, ridge=1e-3):
    keys = sorted({key for row in rows for key in row})
    n = len(keys)
    matrix = [[0.0] * (n + 1) for _ in range(n)]
    for i, left in enumerate(keys):
        for j, right in enumerate(keys):
            matrix[i][j] = sum(row.get(left, 0.0) * row.get(right, 0.0) for row in rows)
        matrix[i][i] += ridge if left != "bias" else ridge * 0.01
        matrix[i][n] = sum(row.get(left, 0.0) * target for row, target in zip(rows, targets))
    for column in range(n):
        pivot = max(range(column, n), key=lambda row: abs(matrix[row][column]))
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        value = matrix[column][column]
        if abs(value) < 1e-12:
            continue
        matrix[column] = [entry / value for entry in matrix[column]]
        for row in range(n):
            if row == column or abs(matrix[row][column]) < 1e-15:
                continue
            factor = matrix[row][column]
            matrix[row] = [a - factor * b for a, b in zip(matrix[row], matrix[column])]
    return {key: matrix[index][n] for index, key in enumerate(keys)}


def value_features(record, registry, semantic=False):
    row = record_features(record, registry, semantic)
    # Shape is a typed state feature; it is not the route or its checker result.
    for shape in ("direct", "composite", "residual-corrected", "abductive-hole"):
        row[f"shape={shape}"] = float(record["construction_shape"] == shape)
    return row


def route_targets(record):
    checker_cost = float(max(1, len(record["calls_postorder"])) + len(record["residuals"]) +
                         2 * len(record["missing_types"]))
    route_value = 1.0 / (1.0 + float(record["cost"]) + len(record["residuals"]) +
                         2 * len(record["missing_types"]))
    return route_value, checker_cost


def regression_metrics(records, registry, value_weights, checker_weights, semantic=False):
    value_errors, checker_errors, value_pairs, checker_pairs = [], [], [], []
    for record in records:
        row = value_features(record, registry, semantic)
        actual_value, actual_checker = route_targets(record)
        predicted_value = sparse_dot(value_weights, row)
        predicted_checker = max(0.0, sparse_dot(checker_weights, row))
        value_errors.append(abs(predicted_value - actual_value))
        checker_errors.append(abs(predicted_checker - actual_checker))
        value_pairs.append((predicted_value, actual_value))
        checker_pairs.append((predicted_checker, actual_checker))

    def concordance(pairs):
        agree = comparable = 0
        for i in range(len(pairs)):
            for j in range(i + 1, len(pairs)):
                actual = pairs[i][1] - pairs[j][1]
                if actual == 0:
                    continue
                predicted = pairs[i][0] - pairs[j][0]
                comparable += 1
                agree += int(predicted * actual > 0) + 0.5 * int(predicted == 0)
        return agree / comparable if comparable else 0.0

    return {"examples": len(records),
            "route-value-mae": sum(value_errors) / max(1, len(value_errors)),
            "route-value-pairwise-concordance": concordance(value_pairs),
            "checker-cost-mae": sum(checker_errors) / max(1, len(checker_errors)),
            "checker-cost-pairwise-concordance": concordance(checker_pairs)}


def rule_lineage_map(train_records):
    counts = defaultdict(Counter)
    for record in train_records:
        for name in record["calls_postorder"]:
            counts[name][record["lineage_group"]] += 1
    return {name: dict(values) for name, values in counts.items()}


def hard_veto(rule, available, target, terminal=False):
    """Return a named hard failure or ``None``.

    Guard and tangent requirements are represented by required input sorts;
    they are named separately so hostile erasures do not collapse into an
    undifferentiated type error.  Native-realization debt is prohibited when
    claiming a native target.  Rejected/blocked rules are never executable.
    """
    absent = set(rule["inputs"]) - set(available)
    if absent:
        if any("Guard" in value or "Domain" in value or "Branch" in value for value in absent):
            return "guard-veto"
        if any("Tangent" in value or "Jet" in value for value in absent):
            return "tangent-veto"
        return "type-veto"
    if rule["authority"] in {"rejected-control", "blocked"}:
        return "authority-veto"
    if terminal and "Native" in target and any(
            residual in {"native-realization", "manual-mathematics", "external-checker"}
            for residual in rule["residuals"]):
        return "native-veto"
    return None


def hostile_veto_suite(registry):
    cases = []
    guard_rule = next(rule for rule in registry if any("Guard" in value for value in rule["inputs"]))
    tangent_rule = next(rule for rule in registry if any("Tangent" in value for value in rule["inputs"]))
    type_rule = next(rule for rule in registry if rule["inputs"] and not any(
        "Guard" in value or "Domain" in value or "Branch" in value or "Tangent" in value or "Jet" in value
        for value in rule["inputs"]))
    authority_rule = next(rule for rule in registry if rule["authority"] == "rejected-control")
    native_rule = next(rule for rule in registry if "native-realization" in rule["residuals"])
    fixtures = [
        ("type-erasure", type_rule, set(), type_rule["output"], False, "type-veto"),
        ("guard-erasure", guard_rule, set(guard_rule["inputs"]) - {next(v for v in guard_rule["inputs"] if "Guard" in v)}, guard_rule["output"], False, "guard-veto"),
        ("tangent-erasure", tangent_rule, set(tangent_rule["inputs"]) - {next(v for v in tangent_rule["inputs"] if "Tangent" in v)}, tangent_rule["output"], False, "tangent-veto"),
        ("rejected-authority", authority_rule, set(authority_rule["inputs"]), authority_rule["output"], False, "authority-veto"),
        ("native-debt-as-filler", native_rule, set(native_rule["inputs"]), "Native" + native_rule["output"], True, "native-veto"),
    ]
    for name, rule, available, target, terminal, expected in fixtures:
        observed = hard_veto(rule, available, target, terminal)
        cases.append({"case": name, "rule": rule["name"], "expected": expected,
                      "observed": observed, "passed": observed == expected})
    return cases


def planner_search(record, registry, local_weights, frequency, frontier_weights, frontier_labels,
                   lineage_by_rule, value_weights, checker_weights, shape_table, shape_fallback,
                   mode, checker_budget=256):
    target = record["output_type"]
    initial = frozenset(record["input_types"])
    if target in initial:
        return {"recovered": True, "trace": [], "cost": 0, "residuals": [],
                "checker_calls": 0, "states_expanded": 0, "vetoes": {}}
    frontier = multiclass_ranking(record, registry, frontier_weights, frontier_labels, False)
    predicted_region = frontier[0] if frontier else "cross-lineage"
    predicted_shape = predict_shape(record, registry, shape_table, shape_fallback, False)
    queue = [(0.0, 0, initial, tuple(), tuple(), 0)]
    serial = 1
    best_cost = {initial: 0}
    checker_calls = states_expanded = 0
    vetoes = Counter()
    while queue and checker_calls < checker_budget:
        _, _, available, trace, residuals, path_cost = heapq.heappop(queue)
        states_expanded += 1
        step = {"theory": record["theory"],
                "state": {"available_types": sorted(available), "target_type": target}}
        eligible = [rule for rule in registry if rule["introduced"] <= record["theory"]
                    and rule["output"] not in available and set(rule["inputs"]).issubset(available)]
        scored = []
        for rule in eligible:
            base = generic_score(step, rule, registry)
            if mode == "hierarchical":
                base += sparse_dot(local_weights,
                                   rule_features(step, rule, registry, frequency, False))
                lineages = lineage_by_rule.get(rule["name"], {})
                total = sum(lineages.values()) or 1
                base += 1.5 * lineages.get(predicted_region, 0) / total
                if predicted_shape == "direct" and not trace:
                    base += 1.0 * (rule["output"] == target)
                if predicted_shape == "residual-corrected":
                    base += 0.15 * bool(rule["residuals"])
                # A learned value/cost heuristic changes ordering, never validity.
                proxy = dict(record)
                proxy["input_types"] = sorted(available)
                proxy["construction_shape"] = predicted_shape
                row = value_features(proxy, registry, False)
                base += 0.25 * sparse_dot(value_weights, row)
                base -= 0.04 * max(0.0, sparse_dot(checker_weights, row))
            scored.append((base, rule["name"], rule))
        scored.sort(reverse=True)
        for local_score, _, rule in scored:
            if checker_calls >= checker_budget:
                break
            checker_calls += 1
            terminal = rule["output"] == target
            veto = hard_veto(rule, available, target, terminal)
            if veto:
                vetoes[veto] += 1
                continue
            nxt = available | {rule["output"]}
            nxt_cost = path_cost + rule["cost"]
            if nxt_cost >= best_cost.get(nxt, 10**12):
                continue
            nxt_trace = trace + (rule["name"],)
            nxt_residuals = residuals + tuple(rule["residuals"])
            if terminal:
                return {"recovered": True, "trace": list(nxt_trace), "cost": nxt_cost,
                        "residuals": list(nxt_residuals), "checker_calls": checker_calls,
                        "states_expanded": states_expanded, "vetoes": dict(vetoes),
                        "predicted_region": predicted_region, "predicted_shape": predicted_shape}
            best_cost[nxt] = nxt_cost
            # Both modes use the same verifier, queue and checker budget.  Only
            # the proposal priority differs.
            priority = -(local_score - 0.20 * nxt_cost - 0.10 * len(nxt_residuals))
            heapq.heappush(queue, (priority, serial, nxt, nxt_trace, nxt_residuals, nxt_cost))
            serial += 1
    best = min(queue, default=None)
    return {"recovered": False, "trace": list(best[3]) if best else [],
            "cost": best[5] if best else None, "residuals": list(best[4]) if best else [],
            "checker_calls": checker_calls, "states_expanded": states_expanded,
            "vetoes": dict(vetoes), "predicted_region": predicted_region,
            "predicted_shape": predicted_shape,
            "residual": "equal checker budget exhausted or target unreachable"}


def local_relevance_cone(record, registry):
    eligible = [rule for rule in registry if rule["introduced"] <= record["theory"]]
    needed = {record["output_type"]}
    changed = True
    while changed:
        changed = False
        for rule in eligible:
            if rule["output"] in needed:
                for value in rule["inputs"]:
                    if value not in needed:
                        needed.add(value)
                        changed = True
    local = [rule for rule in eligible if rule["output"] in needed
             and all(value in needed for value in rule["inputs"])]
    initial = frozenset(value for value in record["input_types"] if value in needed)
    return needed, local, initial


def dominates(left, right):
    return all(a <= b for a, b in zip(left, right)) and any(a < b for a, b in zip(left, right))


def exact_pareto(record, registry, max_labels=200000):
    """Unpruned multiobjective Dijkstra on a complete finite relevance cone.

    ``exact_cost`` becomes true as soon as nonnegative-cost Dijkstra reaches a
    target.  ``pareto_complete`` is stronger and is true only when every
    nondominated reachable label in the cone has been exhausted.  A label cap
    is reported as non-exact rather than silently called an optimum.
    """
    needed, local, initial = local_relevance_cone(record, registry)
    queue = [(0, 0, 0, 0, 0, initial, tuple(), tuple())]
    serial = 1
    labels = defaultdict(list)
    labels[initial].append((0, 0, 0, 0))
    goals = []
    popped = 0
    exact_cost = None
    exact_trace = []
    while queue and popped < max_labels:
        cost, debt, authority, steps, _, available, trace, residuals = heapq.heappop(queue)
        objective = (cost, debt, authority, steps)
        if objective not in labels.get(available, []):
            continue
        popped += 1
        if record["output_type"] in available:
            goals.append((objective, trace, residuals))
            if exact_cost is None:
                exact_cost, exact_trace = cost, list(trace)
            continue
        for rule in local:
            if rule["output"] in available:
                continue
            if hard_veto(rule, available, record["output_type"], rule["output"] == record["output_type"]):
                continue
            nxt = available | {rule["output"]}
            nxt_objective = (cost + rule["cost"], debt + len(rule["residuals"]),
                             authority + AUTHORITY_DEBT.get(rule["authority"], 5), steps + 1)
            if any(dominates(old, nxt_objective) or old == nxt_objective for old in labels[nxt]):
                continue
            labels[nxt] = [old for old in labels[nxt] if not dominates(nxt_objective, old)]
            labels[nxt].append(nxt_objective)
            heapq.heappush(queue, (*nxt_objective, serial, nxt, trace + (rule["name"],),
                                   residuals + tuple(rule["residuals"])))
            serial += 1
    complete = not queue
    nondominated_goals = []
    for objective, trace, residuals in sorted(goals, key=lambda row: (row[0], row[1])):
        if any(dominates(other[0], objective) for other in goals):
            continue
        if not any(existing["objective"] == list(objective) for existing in nondominated_goals):
            nondominated_goals.append({"objective": list(objective), "trace": list(trace),
                                       "residuals": list(residuals)})
    return {"exact_cost": exact_cost is not None, "cost": exact_cost, "trace": exact_trace,
            "pareto_complete": complete, "pareto_front": nondominated_goals,
            "labels_popped": popped, "reachable_states": len(labels),
            "local_rules": len(local), "local_types": len(needed),
            "label_cap": max_labels,
            "residual": None if complete else "label cap exhausted; Pareto completeness not asserted"}


def planner_summary(rows, mode):
    selected = [row[mode] for row in rows]
    recovered = [row for row in selected if row["recovered"]]
    return {"clients": len(selected), "recovered": len(recovered),
            "recovery-rate": len(recovered) / max(1, len(selected)),
            "mean-checker-calls": sum(row["checker_calls"] for row in selected) / max(1, len(selected)),
            "mean-cost-recovered": sum(row["cost"] for row in recovered) / len(recovered) if recovered else None,
            "total-vetoes": dict(sum((Counter(row["vetoes"]) for row in selected), Counter()))}


def build(write=False):
    data = load("theory237-trajectories.json")
    state_adequacy = load("theory237-state-adequacy.json")
    registry = data["rule_registry"]
    records = data["records"]
    train_records = [row for row in records if row["theory"] <= 235]
    test_records = [row for row in records if row["theory"] == 236]
    train_steps = [row for row in data["steps"] if row["theory"] <= 235 and not row["environment_missing"]]
    test_steps = [row for row in data["steps"] if row["theory"] == 236 and not row["environment_missing"]]

    # 1. Frontier/region selector.
    frontier_weights, frontier_labels, frontier_updates = train_multiclass(
        train_records, registry, "lineage_group", semantic=False)
    frontier_semantic, semantic_labels, frontier_semantic_updates = train_multiclass(
        train_records, registry, "lineage_group", semantic=True)
    frontier_eval = {
        "headline-structural": multiclass_metrics(test_records, registry, frontier_weights,
                                                   frontier_labels, "lineage_group", False),
        "semantic-ablation": multiclass_metrics(test_records, registry, frontier_semantic,
                                                  semantic_labels, "lineage_group", True),
        "majority-baseline": majority_metrics(train_records, test_records, "lineage_group"),
        "unseen-policy": "unseen temporal lineages are counted as failures, not remapped",
    }

    # 2. Construction-shape predictor.
    shape_table, shape_fallback = train_shape_table(train_records, registry, False)
    shape_semantic, shape_semantic_fallback = train_shape_table(train_records, registry, True)
    shape_eval = {
        "headline-structural": shape_metrics(test_records, registry, shape_table, shape_fallback, False),
        "semantic-ablation": shape_metrics(test_records, registry, shape_semantic,
                                             shape_semantic_fallback, True),
        "interpretation": "conditional-frequency schema predictor; no theorem authority",
    }

    # 3. Local action reranker.
    local_weights, frequency, local_updates = train_rule_ranker(
        train_steps, registry, epochs=10, semantic=False)
    local_semantic, _, local_semantic_updates = train_rule_ranker(
        train_steps, registry, epochs=10, semantic=True)
    local_eval = {mode: rule_metrics(
        test_steps, registry, mode,
        local_semantic if mode == "learned-semantic" else local_weights, frequency)
        for mode in ("uniform", "frequency", "typed", "learned-structural", "learned-semantic")}

    # 4. Route-value and checker-cost estimators.  Censored observations are
    # retained and used only for structural cost/debt targets, never relabeled
    # as false mathematical claims.
    structural_rows = [value_features(row, registry, False) for row in train_records]
    semantic_rows = [value_features(row, registry, True) for row in train_records]
    value_targets = [route_targets(row)[0] for row in train_records]
    checker_targets = [route_targets(row)[1] for row in train_records]
    value_weights = solve_ridge(structural_rows, value_targets)
    checker_weights = solve_ridge(structural_rows, checker_targets)
    value_semantic = solve_ridge(semantic_rows, value_targets)
    checker_semantic = solve_ridge(semantic_rows, checker_targets)
    value_eval = {
        "headline-structural": regression_metrics(test_records, registry, value_weights,
                                                   checker_weights, False),
        "semantic-ablation": regression_metrics(test_records, registry, value_semantic,
                                                  checker_semantic, True),
        "target-definition": "route value = 1/(1+declared cost+residual debt+2*missing debt); checker cost = calls+residuals+2*missing",
    }

    # Equal-checker-budget planner comparison on all composable temporal clients.
    lineage_by_rule = rule_lineage_map(train_records)
    planner_records = [row for row in test_records if row["trajectory_environment_valid"]]
    comparison = []
    for record in planner_records:
        flat = planner_search(record, registry, local_weights, frequency, frontier_weights,
                              frontier_labels, lineage_by_rule, value_weights, checker_weights,
                              shape_table, shape_fallback,
                              "flat", checker_budget=256)
        hierarchical = planner_search(record, registry, local_weights, frequency, frontier_weights,
                                      frontier_labels, lineage_by_rule, value_weights, checker_weights,
                                      shape_table, shape_fallback,
                                      "hierarchical", checker_budget=256)
        comparison.append({"candidate_id": record["candidate_id"], "target": record["output_type"],
                           "flat": flat, "hierarchical": hierarchical})
    planner_eval = {"checker-budget-per-client": 256,
                    "flat": planner_summary(comparison, "flat"),
                    "hierarchical": planner_summary(comparison, "hierarchical")}

    # At least sixteen complete small clients.  Selection is made only by the
    # size of the frozen relevance cone, not by planner success or regret.
    cone_sizes = []
    for record in planner_records:
        _, local, _ = local_relevance_cone(record, registry)
        cone_sizes.append((len(local), len(record["calls_postorder"]), record["candidate_id"], record))
    small = [row[-1] for row in sorted(cone_sizes)[:24]]
    exact_rows = []
    comparison_by_id = {row["candidate_id"]: row for row in comparison}
    for record in small:
        oracle = exact_pareto(record, registry)
        planners = comparison_by_id[record["candidate_id"]]
        hcost = planners["hierarchical"]["cost"] if planners["hierarchical"]["recovered"] else None
        fcost = planners["flat"]["cost"] if planners["flat"]["recovered"] else None
        exact_rows.append({"candidate_id": record["candidate_id"], "target": record["output_type"],
                           "oracle": oracle, "hierarchical_cost": hcost, "flat_cost": fcost,
                           "hierarchical_regret": (hcost - oracle["cost"] if hcost is not None and oracle["exact_cost"] else None),
                           "flat_regret": (fcost - oracle["cost"] if fcost is not None and oracle["exact_cost"] else None)})

    hostile = hostile_veto_suite(registry)
    quality_counts = Counter(row["quality_label"] for row in records)
    architecture = seal({
        "schema": "Theory237-hierarchical-trajectory-architecture-v1",
        "dataset-digest": data["digest"],
        "components": [
            {"name": "frontier-selector", "output": "ranked atlas lineage/region", "authority": "proposal-ordering"},
            {"name": "construction-shape-predictor", "output": "direct/composite/residual/abductive shape", "authority": "proposal-ordering"},
            {"name": "local-rule-reranker", "output": "ranked eligible grammar actions", "authority": "proposal-ordering"},
            {"name": "route-value-checker-cost", "output": "structural value and checker-cost estimates", "authority": "resource-ordering"},
        ],
        "planner": "hierarchical best-first search with deterministic typed execution",
        "state-semantics": {
            "rich-fields": state_adequacy["fields"],
            "adequacy-digest": state_adequacy["digest"],
            "prospective-rule": "occurrence, AST, coefficient, branch, residual, tangent, native, authority, and budget fields are retained before scoring",
            "retrospective-limitation": "historical evaluation and its exact optimizer operate on the projected monotone type-state graph because old trajectories do not contain all rich fields",
        },
        "hard-vetoes": ["type", "guard", "tangent", "authority", "native-realization"],
        "exact-optimizer": "multiobjective Dijkstra over the complete frozen relevance cone with no beam or heuristic pruning (only exact Pareto dominance); scalar optimum and Pareto completeness reported separately",
        "feature-firewall": "headline excludes candidate ids, paths, calls, verdicts, checker outcomes, source filenames, and benchmark labels; semantic names/authority occur only in a labeled ablation",
        "censoring": {"counts": dict(sorted(quality_counts.items())),
                      "policy": "censored and censored-blocked records remain present and are never relabeled as false"},
        "manual-boundary": "all outputs remain candidates until receiver-local adjudication",
        "automatic_promotions": 0,
        "rl_enabled": False,
    })

    exact_count = sum(row["oracle"]["exact_cost"] for row in exact_rows)
    pareto_complete = sum(row["oracle"]["pareto_complete"] for row in exact_rows)
    nonnegative_regret = all(row["hierarchical_regret"] is None or row["hierarchical_regret"] >= 0
                             for row in exact_rows)
    hierarchy_gain = planner_eval["hierarchical"]["recovered"] - planner_eval["flat"]["recovered"]
    result = seal({
        "schema": "Theory237-hierarchical-trajectory-evaluation-v1",
        "architecture-digest": architecture["digest"],
        "dataset-digest": data["digest"],
        "split": {"train": "Theories 228-235", "temporal-test": "Theory 236",
                  "train-records": len(train_records), "test-records": len(test_records),
                  "train-steps": len(train_steps), "test-steps": len(test_steps)},
        "frontier-selector": frontier_eval,
        "construction-shape-predictor": shape_eval,
        "local-rule-reranker": local_eval,
        "route-value-checker-cost": value_eval,
        "equal-checker-budget-planning": {"summary": planner_eval, "clients": comparison},
        "bounded-exact-pareto": {"scope": "24 smallest complete Theory 236 relevance cones",
                                  "clients": exact_rows, "exact-cost-clients": exact_count,
                                  "pareto-complete-clients": pareto_complete,
                                  "selection-firewall": "selected before oracle execution by local rule-count and trajectory length only"},
        "hard-veto-hostile-controls": hostile,
        "state-adequacy": {"path": "theory237-state-adequacy.json",
                           "digest": state_adequacy["digest"],
                           "projection-top1-upper-bound": state_adequacy["tangent_alias_fixture"]["projection_top1_upper_bound"],
                           "rich-verifier-accuracy": state_adequacy["tangent_alias_fixture"]["rich_verifier_accuracy"]},
        "assessment": {
            "hierarchical-recovery-delta-versus-flat": hierarchy_gain,
            "frontier-selector-warning": "Theory 236 introduces reflective-search, unseen in training; unseen cases count as failures",
            "claim": "component and planner evidence only; a nonpositive delta is retained as a redesign signal",
        },
        "authority": "heuristic proposal ordering and exact finite optimizer receipts only; no mathematical truth or promotion authority",
        "automatic_promotions": 0,
        "rl_ready": False,
    })

    model = {
        "schema": "AtlasTrajectoryHierarchy/v1",
        "seed": SEED,
        "train_theories": list(range(228, 236)),
        "dataset_digest": data["digest"],
        "frontier": {"weights": frontier_weights, "labels": frontier_labels,
                     "updates": frontier_updates},
        "frontier_semantic_ablation": {"weights": frontier_semantic,
                                       "labels": semantic_labels,
                                       "updates": frontier_semantic_updates},
        "shape": {"table": shape_table, "fallback": shape_fallback},
        "shape_semantic_ablation": {"table": shape_semantic,
                                    "fallback": shape_semantic_fallback},
        "local": {"weights": local_weights, "action_frequency": dict(frequency),
                  "updates": local_updates},
        "local_semantic_ablation": {"weights": local_semantic,
                                    "updates": local_semantic_updates},
        "route_value": {"weights": value_weights},
        "checker_cost": {"weights": checker_weights},
        "route_value_semantic_ablation": {"weights": value_semantic},
        "checker_cost_semantic_ablation": {"weights": checker_semantic},
        "rule_lineage_counts": lineage_by_rule,
        "authority": "ranking only",
        "automatic_promotions": 0,
        "rl_enabled": False,
    }
    model_bytes = (json.dumps(model, sort_keys=True, separators=(",", ":")) + "\n").encode()
    model_digest = hashlib.sha256(model_bytes).hexdigest()
    result["model"] = {"path": str(MODEL_PATH), "sha256": model_digest,
                       "python": platform.python_version(), "platform": platform.platform()}
    # Reseal after adding the external-artifact address.
    result.pop("digest", None)
    result = seal(result)

    checks = {
        "four_explicit_components": len(architecture["components"]) == 4,
        "rich_state_schema_pinned": len(architecture["state-semantics"]["rich-fields"]) == 10
                                    and result["state-adequacy"]["projection-top1-upper-bound"] == 0.5
                                    and result["state-adequacy"]["rich-verifier-accuracy"] == 1,
        "temporal_split_236": result["split"]["test-records"] >= 50 and result["split"]["test-steps"] >= 150,
        "structural_and_semantic_ablations": all("headline-structural" in result[key] and "semantic-ablation" in result[key]
                                                 for key in ("frontier-selector", "construction-shape-predictor", "route-value-checker-cost"))
                                             and "learned-structural" in result["local-rule-reranker"]
                                             and "learned-semantic" in result["local-rule-reranker"],
        "equal_checker_budget": planner_eval["checker-budget-per-client"] == 256
                                and planner_eval["flat"]["clients"] == planner_eval["hierarchical"]["clients"],
        "all_hard_vetoes_hostile": len(hostile) == 5 and all(row["passed"] for row in hostile),
        "at_least_16_exact_clients": exact_count >= 16,
        "exact_nonexact_distinguished": all("exact_cost" in row["oracle"] and "pareto_complete" in row["oracle"] for row in exact_rows),
        "nonnegative_exact_regret": nonnegative_regret,
        "censored_labels_retained": quality_counts["censored"] > 0 and quality_counts["censored-blocked"] > 0,
        "unseen_frontier_not_hidden": result["frontier-selector"]["headline-structural"]["unseen-label-examples"] > 0,
        "model_digest": len(model_digest) == 64,
        "zero_promotions": result["automatic_promotions"] == architecture["automatic_promotions"] == 0,
        "rl_disabled": not result["rl_ready"] and not architecture["rl_enabled"],
    }
    panel = finalize_panel({"schema": "Theory237-hierarchical-trajectory-computation-panel-v1",
                            "architecture-digest": architecture["digest"],
                            "evaluation-digest": result["digest"],
                            "model-sha256": model_digest}, checks)
    if write:
        MODEL_ROOT.mkdir(parents=True, exist_ok=True)
        MODEL_PATH.write_bytes(model_bytes)
        write_json(ROOT / "theory237-hierarchical-architecture.json", architecture)
        write_json(ROOT / "theory237-hierarchical-evaluation.json", result)
        write_json(ROOT / "theory237-hierarchical-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "frontier": result["frontier-selector"]["headline-structural"],
                      "shape": result["construction-shape-predictor"]["headline-structural"],
                      "local": result["local-rule-reranker"]["learned-structural"],
                      "value": result["route-value-checker-cost"]["headline-structural"],
                      "planning": result["equal-checker-budget-planning"]["summary"],
                      "exact_clients": result["bounded-exact-pareto"]["exact-cost-clients"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
