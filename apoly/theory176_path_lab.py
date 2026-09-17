#!/usr/bin/env python3
"""Shared path-resolved transfer and deterministic shallow-tree utilities.

This module is intentionally outcome-agnostic.  It exposes individual
inner/outer composition paths before they are added, which permits the Theory
176 predictor to be frozen on K7 before any K8 wall labels are evaluated.
"""
from __future__ import annotations

import hashlib
import math
from collections import Counter, defaultdict
from fractions import Fraction as Q

from theory174_symbolic import ONE, padd, pdivmod, peval, pmul
from theory175_differential_relift import Rat, add, clean, serial_rat
from theory176_common import digest


HALF_FACTOR = (-Q(1, 2), Q(1))


def polynomial_valuation(value, factor=HALF_FACTOR):
    order = 0; work = value
    while len(work) >= len(factor):
        quotient, remainder = pdivmod(work, factor)
        if any(remainder): break
        work = quotient; order += 1
    return order


def rat_valuation(value, factor=HALF_FACTOR):
    return polynomial_valuation(value.numerator, factor) - polynomial_valuation(value.denominator, factor)


def leading_value(value, point=Q(1, 2), factor=HALF_FACTOR):
    order = rat_valuation(value, factor)
    numerator, denominator = value.numerator, value.denominator
    if order > 0:
        for _ in range(order): numerator, remainder = pdivmod(numerator, factor); assert not any(remainder)
    elif order < 0:
        for _ in range(-order): denominator, remainder = pdivmod(denominator, factor); assert not any(remainder)
    return peval(numerator, point) / peval(denominator, point)


def composition_paths(M, tables, arity):
    faces = tuple((arity + 1 - inner, inner, slot) for inner in range(2, arity) for slot in range(arity + 1 - inner))
    by_output = {n: defaultdict(list) for n in tables}
    for n, table in tables.items():
        for inputs, output in table.items():
            for target, coefficient in output: by_output[n][target].append((inputs, coefficient))
    signed = [defaultdict(lambda: defaultdict(Rat)) for _ in faces]
    unsigned = [defaultdict(lambda: defaultdict(Rat)) for _ in faces]
    paths = [defaultdict(lambda: defaultdict(list)) for _ in faces]
    candidate_words = set()
    for facet, (outer, inner, slot) in enumerate(faces):
        for outer_inputs, outer_value in tables[outer].items():
            middle = outer_inputs[slot]
            for inner_inputs, inner_coefficient in by_output[inner].get(middle, ()):
                full = outer_inputs[:slot] + inner_inputs + outer_inputs[slot + 1:]
                candidate_words.add(full)
                parity = sum(M.harmonic_degrees[i] - 1 for i in full[:slot]) % 2
                sign = -1 if parity else 1
                for target, outer_coefficient in outer_value:
                    contribution = inner_coefficient * outer_coefficient * sign
                    signed[facet][full][target] += contribution
                    unsigned[facet][full][target] += inner_coefficient * outer_coefficient
                    paths[facet][full][target].append({
                        "middle": middle, "inner_inputs": inner_inputs, "outer_inputs": outer_inputs,
                        "inner_coefficient": inner_coefficient, "outer_coefficient": outer_coefficient,
                        "koszul_sign": sign, "contribution": contribution,
                    })
    for packets in (signed, unsigned):
        for packet in packets:
            for key in list(packet):
                packet[key] = clean(packet[key])
                if not packet[key]: del packet[key]
    # A target can cancel internally even when its path list is nonempty; keep
    # those paths in the raw ledger, but exact certificate support uses signed.
    return faces, signed, unsigned, paths, candidate_words


def serial_path_ledger(faces, paths, signed, arity):
    rows = []
    for facet, packet in enumerate(paths):
        for inputs, targets in sorted(packet.items()):
            for target, records in sorted(targets.items()):
                total = signed[facet].get(inputs, {}).get(target, Rat())
                rows.append({
                    "facet": facet, "inputs": list(inputs), "target": target,
                    "paths": [{
                        "middle": row["middle"], "inner_inputs": list(row["inner_inputs"]),
                        "outer_inputs": list(row["outer_inputs"]),
                        "inner_coefficient": serial_rat(row["inner_coefficient"]),
                        "outer_coefficient": serial_rat(row["outer_coefficient"]),
                        "koszul_sign": row["koszul_sign"],
                        "contribution": serial_rat(row["contribution"]),
                    } for row in records],
                    "summed_coefficient": serial_rat(total), "generic_nonzero": bool(total),
                })
    return {"arity": arity, "faces": [{"outer": a, "inner": b, "slot": c} for a, b, c in faces], "rows": rows}


def path_feature_row(M, face, facet, inputs, target, records, total):
    outer, inner, slot = face
    products = [row["contribution"] for row in records]
    valuations = [rat_valuation(value) for value in products]
    minimum = min(valuations); leaders = [leading_value(value) for value, order in zip(products, valuations) if order == minimum]
    inner_values = [rat_valuation(row["inner_coefficient"]) for row in records]
    outer_values = [rat_valuation(row["outer_coefficient"]) for row in records]
    balance = sum(leaders, Q(0))
    positive = sum(leading_value(value) > 0 for value, order in zip(products, valuations) if order == minimum)
    negative = sum(leading_value(value) < 0 for value, order in zip(products, valuations) if order == minimum)
    return {
        "facet": facet, "inputs": list(inputs), "target": target,
        "path_count": len(records),
        "channel_count": len({(row["middle"], row["inner_inputs"], row["outer_inputs"]) for row in records}),
        "min_path_valuation": minimum,
        "min_tie_count": sum(order == minimum for order in valuations),
        "leading_balance_zero": int(balance == 0),
        "leading_balance_abs": float(abs(balance)),
        "leading_sign_opposition": int(bool(positive and negative)),
        "inner_min_valuation": min(inner_values), "outer_min_valuation": min(outer_values),
        "valuation_asymmetry": abs(min(inner_values) - min(outer_values)),
        "outer": outer, "inner": inner, "slot": slot,
        "slot_edge": int(slot in (0, outer - 1)),
        "prefix_shifted_degree": sum(M.harmonic_degrees[i] - 1 for i in inputs[:slot]),
        "target_degree": M.harmonic_degrees[target],
        "label": int(bool(total) and total.evaluate(Q(1, 2)) == 0),
    }


FEATURE_FAMILIES = {
    "channel": ["path_count", "channel_count"],
    "valuation": ["min_path_valuation", "min_tie_count"],
    "leading_balance": ["leading_balance_zero", "leading_balance_abs", "leading_sign_opposition"],
    "factor_asymmetry": ["inner_min_valuation", "outer_min_valuation", "valuation_asymmetry"],
    "address": ["outer", "inner", "slot", "slot_edge"],
    "grading": ["prefix_shifted_degree", "target_degree"],
}


def mean(values): return sum(values) / len(values) if values else 0.0


def variance_sum(values):
    if not values: return 0.0
    average = mean(values)
    return sum((value - average) ** 2 for value in values)


def fit_tree(rows, features, max_depth, min_leaf=12, depth=0):
    values = [row["label"] for row in rows]
    node = {"prediction": mean(values), "samples": len(rows), "positive": sum(values)}
    if depth >= max_depth or len(rows) < 2 * min_leaf or variance_sum(values) == 0: return node
    base = variance_sum(values); best = None
    for feature in features:
        distinct = sorted({row[feature] for row in rows})
        for threshold in ((a + b) / 2 for a, b in zip(distinct, distinct[1:])):
            left = [row for row in rows if row[feature] <= threshold]
            right = [row for row in rows if row[feature] > threshold]
            if len(left) < min_leaf or len(right) < min_leaf: continue
            gain = base - variance_sum([row["label"] for row in left]) - variance_sum([row["label"] for row in right])
            candidate = (gain, feature, -threshold, threshold, left, right)
            if best is None or candidate[:3] > best[:3]: best = candidate
    if best is None or best[0] <= 0: return node
    gain, feature, _negative_threshold, threshold, left, right = best
    node.update({"feature": feature, "threshold": threshold, "gain": gain,
                 "left": fit_tree(left, features, max_depth, min_leaf, depth + 1),
                 "right": fit_tree(right, features, max_depth, min_leaf, depth + 1)})
    return node


def predict(tree, row):
    while "feature" in tree: tree = tree["left"] if row[tree["feature"]] <= tree["threshold"] else tree["right"]
    return tree["prediction"]


def metrics(rows, tree, threshold):
    tp = fp = tn = fn = 0
    for row in rows:
        actual = bool(row["label"]); guess = predict(tree, row) >= threshold
        if actual and guess: tp += 1
        elif actual: fn += 1
        elif guess: fp += 1
        else: tn += 1
    precision = tp / (tp + fp) if tp + fp else 0.0; recall = tp / (tp + fn) if tp + fn else 0.0
    return {"tp": tp, "fp": fp, "tn": tn, "fn": fn, "precision": precision, "recall": recall,
            "f1": 2 * precision * recall / (precision + recall) if precision + recall else 0.0,
            "accuracy": (tp + tn) / len(rows) if rows else 0.0}


def split_name(row):
    # Entire input words, rather than individual targets, remain grouped.
    key = ",".join(map(str, row["inputs"]))
    return "calibration" if int(hashlib.sha256(key.encode()).hexdigest()[:8], 16) % 5 == 0 else "train"


def build_precommit(M, faces, paths, signed):
    rows = []
    for facet, packet in enumerate(paths):
        for inputs, targets in packet.items():
            for target, records in targets.items():
                total = signed[facet].get(inputs, {}).get(target, Rat())
                if total: rows.append(path_feature_row(M, faces[facet], facet, inputs, target, records, total))
    for row in rows: row["split"] = split_name(row)
    train = [row for row in rows if row["split"] == "train"]
    calibration = [row for row in rows if row["split"] == "calibration"]
    all_features = sum(FEATURE_FAMILIES.values(), [])
    candidates = []
    for depth in range(1, 6):
        tree = fit_tree(train, all_features, depth)
        for threshold in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8):
            score = metrics(calibration, tree, threshold)
            candidates.append((score["f1"], score["recall"], -depth, -threshold, tree, threshold, score))
    selected = max(candidates, key=lambda row: row[:4])
    _f1, _recall, negative_depth, _negative_threshold, tree, threshold, calibration_metrics = selected
    geometry_features = FEATURE_FAMILIES["address"] + FEATURE_FAMILIES["grading"]
    geometry_candidates = []
    for depth in range(1, 6):
        candidate_tree = fit_tree(train, geometry_features, depth)
        for candidate_threshold in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8):
            score = metrics(calibration, candidate_tree, candidate_threshold)
            geometry_candidates.append((score["f1"], score["recall"], -depth, -candidate_threshold, candidate_tree, candidate_threshold, score))
    geometry = max(geometry_candidates, key=lambda row: row[:4])
    core = {
        "schema": "Theory176-path-model-precommit-v1",
        "wall_equation": "t-1/2", "training_arity": 7,
        "feature_families": FEATURE_FAMILIES, "features": all_features,
        "split_rule": "sha256(input-word) mod 5; zero is calibration, all others train",
        "split_sizes": {"train": len(train), "calibration": len(calibration)},
        "positive_counts": {"train": sum(row["label"] for row in train), "calibration": sum(row["label"] for row in calibration)},
        "classification": {"tree": tree, "depth": -negative_depth, "threshold": threshold, "calibration": calibration_metrics},
        "geometry_baseline": {"tree": geometry[4], "depth": -geometry[2], "threshold": geometry[5], "calibration": geometry[6]},
        "forbidden_features": ["post-sum gcd", "K8 loss count", "K8 positivity label", "support-complex outcome"],
        "K8_labels_opened": False,
    }
    core["pre_K8_digest"] = digest(core)
    return core, rows


def feature_gains(tree, out=None):
    out = Counter() if out is None else out
    if "feature" in tree:
        out[tree["feature"]] += tree["gain"]
        feature_gains(tree["left"], out); feature_gains(tree["right"], out)
    return out


__all__ = [
    "FEATURE_FAMILIES", "build_precommit", "composition_paths", "feature_gains",
    "metrics", "path_feature_row", "predict", "serial_path_ledger",
]
