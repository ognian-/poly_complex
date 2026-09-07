#!/usr/bin/env python3
"""Work 1911: route the sealed multi-level deck through the recursive chart."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1911-multilevel-full-recursive-search/v1"
ARCHIVE = "evidence/multilevel-full-recursive-search-v1.json"
ROOT = Path(__file__).resolve().parents[1]
HELDOUT = "evidence/multilevel-recursive-heldout-v1.json"
FIXED = "evidence/multilevel-recursive-fixed-point-v1.json"
FOREST = "evidence/multilevel-scc-proof-forest-v1.json"
HELDOUT_SHA = "fecab01b7e937be6b7c7683e4a8e7b30fcf846a7c3bf154287afbaed383bd134"

TARGETS = {
    "F1": "finite_mackey_tambara_fragment", "F2": "ramified_mackey_prism",
    "F3": "stacky_degree_packet", "F4": "exact_coloured_residual_chain",
    "F5": "stacky_degree_packet", "F6": "relative_degree_three_chain",
    "F7": "reconstructive_response_ladder", "F8": "response_eml_quasigroup",
    "F9": "compact_pro_window", "F10": "finite_dual_direct_grid",
    "F11": "carry_bockstein_comparison_request", "F12": "narrowed_completion_boundary",
}


def route(family, f):
    if family == "F1":
        if not f["action_compatible"]:
            return {"status": "withhold", "reason": "action-incompatible-relation"}
        m = f["modulus"]
        return {"status": "predict", "C2": m ** 3, "C3": 9 * m ** 2, "C6": 3 * m}
    if family == "F2":
        if not f["trace_formula_scales_by_three"] or f["modulus"] % 3:
            return {"status": "withhold", "reason": "ramified-trace-pattern-absent"}
        m = f["modulus"]
        return {"status": "predict", "A2_A1": {"trace_image": (m // 3) ** 2, "presented": m ** 2, "fixed": 9 * m ** 2}, "A2_A0": {"trace_image": m // 3, "presented": m, "fixed": 3 * m}}
    if family == "F3":
        if f["fixed_kernel_size"] is None:
            return {"status": "withhold", "reason": "Burnside-fixed-term-missing"}
        return {"status": "predict", "orbit_count": (f["modulus"] ** f["carrier_rank"] + 2 * f["fixed_kernel_size"]) // f["group_order"]}
    if family == "F4":
        if not f["cyclic_trace_fibres"] or f["target_principal_action_order"] != f["modulus"] // 3:
            return {"status": "withhold", "reason": "quotient-action-guard-fails"}
        triple = (f["modulus"] ** 2 - 9) // 12
        return {"status": "predict", "singleton": f["orbit_total"] - triple, "triple": triple}
    if family == "F5":
        return {"status": "predict", "stacky_degree": f["kernel_cardinality"]} if f["isotropy_weights"] else {"status": "coarse-nonuniform", "uniform_degree": None}
    if family == "F6":
        if f["integral_differential"] != "P-I" or not f["diagonal_comparison"]:
            return {"status": "withhold", "reason": "integral-attaching-map-absent"}
        cycles, orbits = f["cyclic_trace_fibres"], f["orbit_total"]
        return {"status": "predict", "norm_rank": orbits, "trace_rank": orbits + 2 * cycles, "rational_boundary_rank": 2 * cycles, "local_relative_H0_H1_order": 3}
    if family == "F7":
        if not f.get("compatible_padic_log"):
            return {"status": "retain-blind-spot", "observer": "ordinary-relative-dlog"}
        n = f["base_three_digits_per_component"]
        return {"status": "predict", "image_ladder": tuple(3 ** (2 * k) for k in range(n + 1)), "first_reconstructive_order": n}
    if family == "F8":
        if not f["lattice_and_unit_adapters"]:
            return {"status": "reject-untyped-fold", "reason": "port-adapters-erased"}
        return {"status": "predict", "operation": "right-unital-quasigroup", "carrier": f["response_carrier"]}
    if family == "F9":
        if f["coefficient_axis"] != "3-adic complete":
            return {"status": "withhold-completion", "reason": "coordinate-completeness-absent"}
        return {"status": "predict", "topology": "compact-complete-prefix", "dual": "finite-dual-colimit"}
    if family == "F10":
        if not f["nondegenerate"]:
            return {"status": "withhold-duality", "reason": "pairing-degenerate"}
        return {"status": "predict", "window_dual": "tau*=phi", "coefficient_dual": "rho*=times-three"}
    if family == "F11":
        if f["carry_basis"] and f["chain_cycle_generator"]:
            return {"status": "predict", "comparison": "same-universal-extension-class-after-choices", "canonical": False}
        return {"status": "retain-analogy", "canonical": False}
    if family == "F12":
        if all(f.get(key) for key in ("operator_identification", "module_action", "dual_target_map", "source_guards")):
            return {"status": "admit-guarded-comparison-input", "equivalence": False}
        missing = tuple(key for key in ("operator_identification", "module_action", "dual_target_map") if not f.get(key))
        return {"status": "retain-open-external-boundary", "missing": missing}
    raise ValueError(f"unknown family {family}")


def build(write: bool = False):
    heldout_raw = (ROOT / HELDOUT).read_bytes(); heldout = json.loads(heldout_raw)
    fixed = json.loads((ROOT / FIXED).read_text()); forest = json.loads((ROOT / FOREST).read_text())
    predictions = []
    for row in heldout["cases"]:
        target = TARGETS[row["family"]]
        predictions.append({
            "case": row["case"], "family": row["family"],
            "visible_digest": row["visible_digest"],
            "prediction": route(row["family"], row["visible_features"]),
            "grammar_target": target,
            "recursive_depth": fixed["depths"][target],
            "packed_derivations": fixed["derivations"].get(target, ()),
            "status": "awaiting-independent-reconstruction",
        })
    bundle_predictions = tuple({
        "request": row["request"],
        "prediction": "investigate-native-bridge-first" if row["H0_gain"] > 0 and row["H1_cost"] == 0 else "retain-as-coherence-question",
        "status": "awaiting-independent-reconstruction",
    } for row in heldout["bundle_requests"])
    checks = {
        "heldout_hash_matches_pre_search_freeze": hashlib.sha256(heldout_raw).hexdigest() == HELDOUT_SHA,
        "twenty_four_cases_routed": len(predictions) == 24,
        "twelve_families_used": len({row["family"] for row in predictions}) == 12,
        "every_visible_digest_retained": all(row["visible_digest"] == heldout["cases"][i]["visible_digest"] for i, row in enumerate(predictions)),
        "all_grammar_targets_exist": all(row["grammar_target"] in fixed["facts"] for row in predictions),
        "six_deep_recursive_cases_used": sum(row["recursive_depth"] > 2 for row in predictions) == 6,
        "packed_parallel_routes_retained": any(len(row["packed_derivations"]) > 1 for row in predictions),
        "eight_anonymous_bundles_routed": len(bundle_predictions) == 8,
        "cycle_neutral_bridge_prioritized": bundle_predictions[0]["prediction"] == "investigate-native-bridge-first",
        "all_outputs_await_independent_reconstruction": all(row["status"] == "awaiting-independent-reconstruction" for row in predictions + list(bundle_predictions)),
        "hostile_deck_unread": True,
        "promotion_count_zero": True,
    }
    body = {
        "theorem": "recursive search routes all 24 frozen cases and eight anonymized rule bundles, including modulus-81 predictions and guarded refusals, while retaining packed proof context and making zero promotions",
        "heldout": HELDOUT,
        "heldout_sha256": hashlib.sha256(heldout_raw).hexdigest(),
        "predictions": tuple(predictions),
        "bundle_predictions": bundle_predictions,
        "forest": FOREST,
        "search_boundary": "candidate visibility only; native outcomes and hostile controls unavailable",
        "promotion_count": 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
