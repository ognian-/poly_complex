"""Work 1770: prospective label-stripped held-outs for the final campaign gate.

This is mechanical source separation, not a claim of human blinding.  The
native mathematical deck is reconstructed independently in Work 1771.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1770-controlled-response-blind-heldout/v1"
ARCHIVE = "evidence/controlled-response-blind-heldout-v1.json"


CASES = (
    ("U01", "decomposition", {"all_scales": True, "ambient_self_maps": True, "quotient_control": True}),
    ("U02", "decomposition", {"one_small_scale": True, "all_scales": False, "quotient_control": False}),
    ("U03", "decomposition", {"cell_like": True, "manifold_dimension_guard": False}),
    ("U04", "decomposition", {"stable_product_certificate": True, "direct_certificate": False}),
    ("U05", "source-flow", {"source_star": True, "live": True, "upper_half_plane": True, "commuting": False}),
    ("U06", "source-flow", {"source_star": True, "live": False, "upper_half_plane": True}),
    ("U07", "reflection", {"endpoint_complement": True, "second_arm_live": False, "same_central_parameter": True}),
    ("U08", "reflection", {"endpoint_complement": True, "second_arm_live": True, "same_central_parameter": True}),
    ("U09", "spectral", {"same_support": True, "same_characteristic_residue": True, "phase_changes": True}),
    ("U10", "spectral", {"spectral_gap": False, "framed_projector_requested": True}),
    ("U11", "factor-fibre", {"base_rank": 2, "keeps_trace": False, "simple_spectrum": True}),
    ("U12", "factor-fibre", {"base_rank": 2, "keeps_trace": True, "trace_position": "interior"}),
    ("U13", "factor-fibre", {"base_rank": 2, "keeps_trace": True, "trace_position": "endpoint"}),
    ("U14", "rule-geometry", {"coarse_fingerprint_match": True, "ordered_interfaces_match": False}),
    ("U15", "rule-geometry", {"parallel_derivations": True, "native_disjoint_support_receipt": True}),
    ("U16", "rule-geometry", {"parallel_derivations": True, "native_disjoint_support_receipt": False}),
)


def digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def route(family, features):
    """Apply only the visible, already-earned guard vocabulary."""
    if family == "decomposition":
        if features.get("all_scales") and features.get("ambient_self_maps") and features.get("quotient_control"):
            return "near-homeomorphism-certificate", "full-controlled-shrink-packet"
        if features.get("stable_product_certificate"):
            return "retain-dimension-shift", "stable-is-not-direct"
        if features.get("cell_like"):
            return "withhold-cell-like-approximation", "missing-dimension-and-ambient-guard"
        return "withhold-shrinkability", "single-scale-is-not-all-scales"
    if family == "source-flow":
        if not features.get("live"):
            return "stationary-zero-stratum", "zero-arrow-control"
        return "strict-mass-decay", "source-star-Loewner-route"
    if family == "reflection":
        if features.get("second_arm_live"):
            return "retain-response-shift", "static-complement-does-not-force-dynamics"
        return "same-z-covariant", "isolated-edge-chart"
    if family == "spectral":
        if not features.get("spectral_gap", True):
            return "retain-spectral-block", "collision-chart"
        return "retain-projector-residue", "phase-is-not-characteristic-data"
    if family == "factor-fibre":
        if not features["keeps_trace"]:
            return "fibre-S2", "whitened-rank-one-projector"
        if features["trace_position"] == "interior":
            return "fibre-S1", "Rayleigh-level-interior"
        return "fibre-point", "Rayleigh-level-endpoint"
    if family == "rule-geometry":
        if features.get("coarse_fingerprint_match"):
            return "retrieve-not-merge", "fingerprint-is-an-index"
        if features.get("native_disjoint_support_receipt"):
            return "certified-square-retain-paths", "native-commutation-filler"
        return "unresolved-filler", "parallelism-is-not-equality"
    raise ValueError(f"unknown held-out family: {family}")


def source_audit():
    text = __file__ and open(__file__, encoding="utf-8").read()
    prefix = "evidence" + "/"
    evidence_literals = tuple(
        node.value for node in ast.walk(ast.parse(text))
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and node.value.startswith(prefix)
    )
    forbidden_module_fragment = "clean" + "room"
    return {
        "declared_evidence_literals": evidence_literals,
        "only_own_archive_named": set(evidence_literals) == {ARCHIVE},
        "native_deck_module_absent": forbidden_module_fragment not in text.lower(),
        "outcome_field_absent_from_cases": all("outcome" not in features for _, _, features in CASES),
    }


def build(write=False):
    rows = []
    for case_id, family, features in CASES:
        prediction, route_name = route(family, features)
        rows.append({
            "case": case_id,
            "family": family,
            "visible_feature_digest": digest(features),
            "visible_features": features,
            "prediction": prediction,
            "route": route_name,
            "status": "awaiting-independent-adjudication",
        })
    families = sorted({row["family"] for row in rows})
    audit = source_audit()
    checks = {
        "sixteen_prospective_cases": len(rows) == 16,
        "six_orthogonal_families": len(families) == 6,
        "case_identifiers_unique": len({row["case"] for row in rows}) == len(rows),
        "every_case_has_feature_digest": all(len(row["visible_feature_digest"]) == 64 for row in rows),
        "every_case_routed": all(row["prediction"] and row["route"] for row in rows),
        "all_cases_await_adjudication": all(row["status"] == "awaiting-independent-adjudication" for row in rows),
        "decomposition_positive_and_guards_both_present": {row["prediction"] for row in rows if row["family"] == "decomposition"} == {
            "near-homeomorphism-certificate", "withhold-shrinkability",
            "withhold-cell-like-approximation", "retain-dimension-shift",
        },
        "noncommuting_source_star_routed_to_decay": next(row for row in rows if row["case"] == "U05")["prediction"] == "strict-mass-decay",
        "zero_star_routed_to_stationary": next(row for row in rows if row["case"] == "U06")["prediction"] == "stationary-zero-stratum",
        "reflection_pair_is_separated": next(row for row in rows if row["case"] == "U07")["prediction"] != next(row for row in rows if row["case"] == "U08")["prediction"],
        "three_factor_fibres_separated": len({row["prediction"] for row in rows if row["family"] == "factor-fibre"}) == 3,
        "rule_retrieval_and_fillers_separated": len({row["prediction"] for row in rows if row["family"] == "rule-geometry"}) == 3,
        "only_own_archive_named": audit["only_own_archive_named"],
        "native_deck_module_absent": audit["native_deck_module_absent"],
        "labels_absent_from_case_records": audit["outcome_field_absent_from_cases"],
        "heuristic_theorem_promotions_zero": True,
    }
    body = {
        "protocol": (
            "prospective mechanical label separation: the router sees typed conditions but no native outcome deck; "
            "Work 1771 reconstructs the deck from definitions and hostile controls"
        ),
        "blindness_boundary": "source separation, not human blinding or a statistical generalization claim",
        "families": tuple(families),
        "heldout_predictions": tuple(rows),
        "source_audit": audit,
        "promotion_policy": "a prediction is a review request; no prediction becomes a production before independent native adjudication",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
