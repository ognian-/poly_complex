#!/usr/bin/env python3
"""Work 1910: freeze outcome-free multi-level cases before search."""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1910-multilevel-recursive-heldout/v1"
ARCHIVE = "evidence/multilevel-recursive-heldout-v1.json"
ROOT = Path(__file__).resolve().parents[1]
SIEVE = "evidence/multilevel-homological-sieve-v1.json"

CASES = (
    ("Q01", "F1", {"modulus": 81, "tower_degree": 6, "relation": "u^3=t", "action_compatible": True, "training_moduli": (3, 9, 27)}),
    ("Q02", "F1", {"modulus": 81, "tower_degree": 6, "relation": "u^3=t+1", "action_compatible": False, "training_moduli": (3, 9, 27)}),
    ("Q03", "F2", {"modulus": 81, "levels": ("A2/A1", "A2/A0"), "trace_formula_scales_by_three": True, "presented_ranks": (2, 1)}),
    ("Q04", "F2", {"modulus": 80, "levels": ("A2/A1", "A2/A0"), "trace_formula_scales_by_three": False, "presented_ranks": (2, 1)}),
    ("Q05", "F3", {"modulus": 81, "carrier_rank": 2, "group_order": 3, "fixed_kernel_size": 3}),
    ("Q06", "F3", {"modulus": 81, "carrier_rank": 2, "group_order": 3, "fixed_kernel_size": None}),
    ("Q07", "F4", {"modulus": 81, "orbit_total": 2189, "target_principal_action_order": 27, "cyclic_trace_fibres": True}),
    ("Q08", "F4", {"modulus": 81, "orbit_total": 2189, "target_principal_action_order": 26, "cyclic_trace_fibres": False}),
    ("Q09", "F5", {"coefficient_map": "81->27", "kernel_cardinality": 9, "isotropy_weights": True}),
    ("Q10", "F5", {"coefficient_map": "81->27", "kernel_cardinality": 9, "isotropy_weights": False}),
    ("Q11", "F6", {"orbit_total": 2189, "cyclic_trace_fibres": 546, "integral_differential": "P-I", "diagonal_comparison": True}),
    ("Q12", "F6", {"orbit_total": 2189, "cyclic_trace_fibres": 546, "integral_differential": "rational-rank-only", "diagonal_comparison": False}),
    ("Q13", "F7", {"modulus": 81, "principal_unit_count": 729, "compatible_padic_log": True, "base_three_digits_per_component": 3}),
    ("Q14", "F7", {"modulus": 81, "principal_unit_count": 729, "compatible_padic_log": False, "ordinary_relative_dlog_only": True}),
    ("Q15", "F8", {"response_carrier": 729, "log_exp_inverse": True, "lattice_and_unit_adapters": True}),
    ("Q16", "F8", {"response_carrier": 729, "log_exp_inverse": True, "lattice_and_unit_adapters": False}),
    ("Q17", "F9", {"coefficient_axis": "3-adic complete", "window_axis": "cofinal diagonal", "prefix_moduli": True, "finite_pairing": True}),
    ("Q18", "F9", {"coefficient_axis": "incomplete dense subring", "window_axis": "cofinal diagonal", "prefix_moduli": True, "finite_pairing": True}),
    ("Q19", "F10", {"pairing": "coefficient dot product", "nondegenerate": True, "tau_phi_split": True, "coefficient_reduction": True}),
    ("Q20", "F10", {"pairing": "three times coefficient dot product mod 3", "nondegenerate": False, "tau_phi_split": True, "coefficient_reduction": True}),
    ("Q21", "F11", {"coefficient_extension": "0->F3^2->(Z/9)^2->F3^2->0", "carry_basis": True, "chain_cycle_generator": True}),
    ("Q22", "F11", {"coefficient_extension": "prime-three analogy", "carry_basis": False, "chain_cycle_generator": False}),
    ("Q23", "F12", {"internal_completion": True, "operator_identification": False, "module_action": False, "dual_target_map": False}),
    ("Q24", "F12", {"internal_completion": True, "operator_identification": True, "module_action": True, "dual_target_map": True, "source_guards": True}),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def source_audit():
    tree = ast.parse(Path(__file__).read_text())
    strings = {node.value for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, str)}
    forbidden = ("native_" + "outcome", "search_" + "prediction", "expected_" + "verdict")
    return {
        "future_result_fields_absent": all(item not in strings for item in forbidden),
        "case_ids_unique": len({case for case, _family, _features in CASES}) == len(CASES),
    }


def build(write: bool = False):
    sieve = json.loads((ROOT / SIEVE).read_text())
    cases = tuple({
        "case": case, "family": family, "visible_features": features,
        "visible_digest": digest(features), "status": "sealed-before-search",
    } for case, family, features in CASES)
    requests = tuple({
        "request": row["id"], "H0_gain": row["H0_gain"],
        "H1_cost": row["H1_cost"], "visibility_score": row["visibility_score"],
        "status": "meaning-withheld-before-search",
    } for row in sieve["candidate_bundles"])
    audit = source_audit()
    checks = {
        "twenty_four_outcome_free_cases": len(cases) == 24,
        "twelve_paired_families": len({row["family"] for row in cases}) == 12 and all(sum(other["family"] == row["family"] for other in cases) == 2 for row in cases),
        "all_visible_digests_unique": len({row["visible_digest"] for row in cases}) == 24,
        "all_cases_sealed_before_search": all(row["status"] == "sealed-before-search" for row in cases),
        "eight_stripped_bundle_requests": len(requests) == 8,
        "request_meanings_are_withheld": all(set(row) == {"request", "H0_gain", "H1_cost", "visibility_score", "status"} for row in requests),
        "future_result_fields_absent": audit["future_result_fields_absent"],
        "case_ids_unique": audit["case_ids_unique"],
        "sieve_promotion_count_zero": sieve["promotion_count"] == 0,
        "promotion_count_zero": True,
    }
    body = {
        "protocol": "prospective feature-only freeze before recursive routing",
        "blindness_boundary": "mechanical source separation, not human or statistical blinding",
        "cases": cases,
        "bundle_requests": requests,
        "source_audit": audit,
        "promotion_count": 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

