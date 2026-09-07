#!/usr/bin/env python3
"""Work 1862: freeze outcome-free paired cases before recursive search."""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1862-cyclotomic-recursive-blind-heldout/v1"
ARCHIVE = "evidence/cyclotomic-recursive-blind-heldout-v1.json"
SIEVE = "evidence/recursive-homological-bridge-sieve-v1.json"
ROOT = Path(__file__).resolve().parents[1]

CASES = (
    ("Q01", "F1", {"factor_sizes": (3, 2, 81), "target_size": 9, "thick_kernel": 9, "uniform": True}),
    ("Q02", "F1", {"factor_sizes": (3, 2, 81), "target_size": 9, "thick_kernel": None, "uniform": False}),
    ("Q03", "F2", {"source_size": 486, "orbit_size": 3, "code_size": 162, "coordinate_bijection": True}),
    ("Q04", "F2", {"source_size": 243, "orbit_size": 3, "code_size": None, "coordinate_bijection": False, "relation_present": True}),
    ("Q05", "F3", {"first_response_image": 1, "zeroth_coordinate_image": 81, "thick_kernel": 81}),
    ("Q06", "F3", {"first_response_image": 81, "zeroth_coordinate_image": 81, "thick_kernel": 1}),
    ("Q07", "F4", {"source_arrows": 2187, "incompatible_arrows": 360, "fibre_cycle": 3}),
    ("Q08", "F4", {"source_arrows": 2187, "incompatible_arrows": 0, "fibre_cycle": 1}),
    ("Q09", "F5", {"source_grades": (3, 3, 3, 3, 3, 3), "target_grades": (3, 1, 3, 1, 3, 1)}),
    ("Q10", "F5", {"source_grades": (3, 3, 3, 3), "target_grades": (3, 2, 3, 1)}),
    ("Q11", "F6", {"positive_block_nilpotent": True, "modulus": 27, "twist": 4}),
    ("Q12", "F6", {"positive_block_nilpotent": False, "modulus": 27, "twist": 4}),
    ("Q13", "F7", {"rim_length": 12, "comparison_faces": 12, "missing_faces": 0}),
    ("Q14", "F7", {"rim_length": 12, "comparison_faces": 11, "missing_faces": 1}),
    ("Q15", "F8", {"finite_window": True, "completed_target": True, "continuous_map": False}),
    ("Q16", "F8", {"finite_window": True, "completed_target": True, "continuous_map": True, "topology_guard": True}),
    ("Q17", "F9", {"beta0_before": 4, "beta0_after": 1, "beta1_before": 10, "beta1_after": 10}),
    ("Q18", "F9", {"beta0_before": 4, "beta0_after": 4, "beta1_before": 10, "beta1_after": 11}),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def source_audit():
    text = Path(__file__).read_text(); tree = ast.parse(text)
    strings = {node.value for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, str)}
    forbidden = ("native_" + "outcome", "expected_" + "verdict", "search_" + "prediction")
    return {
        "future_outcome_fields_absent": all(item not in strings for item in forbidden),
        "case_ids_unique": len({case for case, _, _ in CASES}) == len(CASES),
    }


def build(write: bool = False):
    sieve = json.loads((ROOT / SIEVE).read_text())
    rows = tuple({
        "case": case, "family_code": family, "visible_features": features,
        "visible_digest": digest(features), "status": "awaiting-recursive-prediction",
    } for case, family, features in CASES)
    bridge_requests = tuple({
        "request": f"B{index:02d}",
        "H0_gain": row["H0_gain"], "H1_cost": row["H1_cost"],
        "semantic_score": row["semantic_score"],
        "status": "awaiting-native-bridge-review",
    } for index, row in enumerate(sieve["candidate_profiles"], 1))
    audit = source_audit()
    checks = {
        "eighteen_outcome_free_cases": len(rows) == 18,
        "nine_paired_families": len({row["family_code"] for row in rows}) == 9 and all(sum(other["family_code"] == row["family_code"] for other in rows) == 2 for row in rows),
        "visible_digests_unique": len({row["visible_digest"] for row in rows}) == 18,
        "all_cases_await_prediction": all(row["status"] == "awaiting-recursive-prediction" for row in rows),
        "three_stripped_bridge_requests": len(bridge_requests) == 3,
        "bridge_requests_have_no_native_names": all(set(row) == {"request", "H0_gain", "H1_cost", "semantic_score", "status"} for row in bridge_requests),
        "future_outcome_fields_absent": audit["future_outcome_fields_absent"],
        "case_ids_unique": audit["case_ids_unique"],
        "promotion_count_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "protocol": "outcome-free mechanical source separation before recursive prediction",
        "blindness_boundary": "not human or statistical blinding",
        "cases": rows,
        "bridge_requests": bridge_requests,
        "source_audit": audit,
        "promotion_count": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
