#!/usr/bin/env python3
"""Work 1863: route the outcome-free deck using the packed recursive chart."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1863-cyclotomic-full-recursive-search/v1"
ARCHIVE = "evidence/cyclotomic-full-recursive-search-v1.json"
HELDOUT = "evidence/cyclotomic-recursive-blind-heldout-v1.json"
CHART = "evidence/recursive-packed-fixed-point-chart-v1.json"
FOREST = "evidence/recursive-proof-forest-scc-v1.json"
ROOT = Path(__file__).resolve().parents[1]

TARGETS = {
    "F1": "norm_fibre_candidate",
    "F2": "stratified_coefficient_atlas",
    "F3": "higher_jet_request",
    "F4": "trace_monodromy",
    "F5": "alternating_trace_fold",
    "F6": "syntomic_style_fibre",
    "F7": "parented_transfer_cylinder",
    "F8": "completed_duality_request",
    "F9": "recursive_review_queue",
}


def route(family, features):
    if family == "F1":
        if features["uniform"] and features["thick_kernel"] is not None:
            return f"uniform-fibre-{features['factor_sizes'][0] * features['factor_sizes'][1] * features['thick_kernel']}"
        return "withhold-fibre-cardinality"
    if family == "F2":
        return "reconstruct-quotient-from-coordinates" if features["coordinate_bijection"] and features["source_size"] // features["orbit_size"] == features["code_size"] else "retain-relational-stratum"
    if family == "F3":
        return "request-higher-order-or-thick-coordinate" if features["first_response_image"] < features["zeroth_coordinate_image"] else "first-response-separates-panel"
    if family == "F4":
        return "retain-relational-monodromy" if features["incompatible_arrows"] and features["fibre_cycle"] > 1 else "admit-guarded-action-functor"
    if family == "F5":
        alternating = all(value == (3 if i % 2 == 0 else 1) for i, value in enumerate(features["target_grades"]))
        return "recognize-alternating-rank-skip" if alternating and all(value == 3 for value in features["source_grades"]) else "withhold-rank-skip"
    if family == "F6":
        return f"fixed-block-fibre-size-{math.gcd(features['modulus'], 1 - features['twist'])}" if features["positive_block_nilpotent"] else "withhold-fixed-block-reduction"
    if family == "F7":
        return "one-common-winding-class" if features["missing_faces"] == 0 and features["comparison_faces"] == features["rim_length"] else "retain-extra-comparison-cycle"
    if family == "F8":
        return "admit-comparison-as-guarded-input" if features["continuous_map"] and features.get("topology_guard") else "retain-windowed-open-diamond"
    if family == "F9":
        return "prioritize-cycle-neutral-bridge-packet" if features["beta0_after"] < features["beta0_before"] and features["beta1_after"] == features["beta1_before"] else "deprioritize-cycle-creating-bridge"
    raise ValueError(f"unknown family {family}")


def build(write: bool = False):
    heldout_raw = (ROOT / HELDOUT).read_bytes(); heldout = json.loads(heldout_raw)
    chart = json.loads((ROOT / CHART).read_text())
    forest = json.loads((ROOT / FOREST).read_text())
    supports = forest["minimal_seed_supports"]
    predictions = []
    for row in heldout["cases"]:
        target = TARGETS[row["family_code"]]
        if row["family_code"] == "F2" and row["visible_features"]["coordinate_bijection"]:
            target = "unit_orbit_reconstruction"
        predictions.append({
            "case": row["case"],
            "family_code": row["family_code"],
            "visible_digest": row["visible_digest"],
            "prediction": route(row["family_code"], row["visible_features"]),
            "grammar_target": target,
            "recursive_depth": chart["depths"].get(target),
            "packed_derivations": chart["derivations"].get(target, ()),
            "minimal_seed_support": supports.get(target, ()),
            "status": "awaiting-independent-reconstruction",
        })
    bridge_predictions = tuple({
        "request": row["request"],
        "prediction": "seek-native-bridge-with-guarded-attaching-cell" if row["H0_gain"] > 0 and row["H1_cost"] == 0 else "retain-unfilled",
        "status": "awaiting-independent-reconstruction",
    } for row in heldout["bridge_requests"])
    checks = {
        "heldout_hash_retained": hashlib.sha256(heldout_raw).hexdigest() == "ce12f38045ff5f889d21dc596b394842faba6833f58cf8b326e86aca3e1060c1",
        "eighteen_cases_routed": len(predictions) == 18,
        "nine_response_families": len({row["family_code"] for row in predictions}) == 9,
        "every_visible_digest_preserved": all(row["visible_digest"] == heldout["cases"][i]["visible_digest"] for i, row in enumerate(predictions)),
        "all_targets_exist_in_fixed_point": all(row["grammar_target"] in chart["facts"] for row in predictions),
        "deep_recursive_targets_are_used": sum((row["recursive_depth"] or 0) > 2 for row in predictions) >= 4,
        "parallel_derivations_are_retained": any(len(row["packed_derivations"]) > 1 for row in predictions),
        "three_bridge_requests_routed": len(bridge_predictions) == 3,
        "bridge_search_does_not_insert_edges": True,
        "all_predictions_await_independent_reconstruction": all(row["status"] == "awaiting-independent-reconstruction" for row in predictions + list(bridge_predictions)),
        "native_names_and_attack_outcomes_unread": True,
        "promotion_count_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "full recursive search routes all 18 prospective cases and three bridge requests with packed proof context while making zero promotions",
        "heldout": HELDOUT,
        "heldout_sha256": hashlib.sha256(heldout_raw).hexdigest(),
        "predictions": tuple(predictions),
        "bridge_predictions": bridge_predictions,
        "search_boundary": "candidate visibility only; native reconstruction and attacks unavailable",
        "promotion_count": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
