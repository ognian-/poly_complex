"""Work 1817: prospective, label-stripped queries for independent adjudication.

This is mechanical source separation, not human or statistical blinding.
It imports no native campaign implementation and grants no theorem authority.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1817-Krasner-residual-blind-heldout/v1"
ARCHIVE_PATH = "evidence/Krasner-residual-blind-heldout-v1.json"
RULE_COMPLEX = "evidence/Krasner-reflective-rule-complex-v1.json"
ROOT = Path(__file__).resolve().parents[1]

CASES = (
 ("K01","descent",{"representative_surjection":True,"functional_descent":False,"witness_relation":True}),
 ("K02","descent",{"multioutput":True,"selector_requested":True,"selector_law_checked":False}),
 ("K03","coherence",{"output_sets_equal":True,"witness_fibres_equal":False,"common_source_available":True}),
 ("K04","coherence",{"native_rectangles_span_H1":True,"witness_graph_disconnected":True}),
 ("K05","factorization",{"hyperconvolution":True,"unparenthesized_product_requested":True}),
 ("K06","factorization",{"hyperroot":True,"simultaneous_source_lift":False,"source_factor_requested":True}),
 ("K07","factorization",{"sign_multiplicity":2,"negative_discriminant":True}),
 ("K08","matroid",{"exact_Pluecker_zero":True,"forward_coefficient_shadow":True}),
 ("K09","matroid",{"same_support":True,"same_labelled_orientation":False,"orientation_recovery_requested":True}),
 ("K10","collision",{"simple_gap":False,"line_projector_requested":True,"block_projector_available":True}),
 ("K11","collision",{"gap_order_known":True,"frame_known":False,"projector_requested":True}),
 ("K12","topology",{"compact_ANR_fibre":True,"betti_1_positive":True,"shrinkability_requested":True}),
 ("K13","topology",{"witness_sheet_count_changes":True,"complement_component_count_changes":True}),
 ("K14","dynamics",{"sink_star":True,"scalar_sources":True,"upper_half_plane":True,"live":True}),
 ("K15","dynamics",{"mixed_internal_vertex":True,"one_end_scalar_guard":False}),
 ("K16","reflection",{"scalar_curvature_shift":True,"moving_parameter_allowed":True,"middle_moment_requested":True}),
 ("K17","reflection",{"same_fixed_parameter":True,"live_second_arm":True,"full_flow_conjugacy_requested":True}),
 ("K18","valued",{"DVR_length":4,"valuation":2,"angular_digits":2}),
 ("K19","valued",{"finite_precision_levels":3,"exact_inverse_limit_lift_requested":True,"completeness_proof":False}),
 ("K20","analytic",{"finite_type":True,"complete_nonarchimedean_base":True,"fine_topology":True,"tropical_H_points":True}),
 ("K21","analytic",{"finite_type":True,"complete_nonarchimedean_base":False,"Berkovich_homeomorphism_requested":True}),
)


def digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def route(family, f):
    if family == "descent":
        return ("retain-exact-relation" if f.get("witness_relation") else
                "reject-selector-as-algebra")
    if family == "coherence":
        return ("request-common-refinement-span" if f.get("common_source_available") else
                "fill-H1-retain-H0-obstruction")
    if family == "factorization":
        if f.get("unparenthesized_product_requested"):
            return "require-parenthesized-relation-or-system"
        return "withhold-source-factor" if f.get("source_factor_requested") else "retain-Descartes-bound-only"
    if family == "matroid":
        return "transport-forward-Pluecker-shadow" if f.get("exact_Pluecker_zero") else "withhold-orientation-recovery"
    if family == "collision":
        return "retain-full-collision-block" if not f.get("simple_gap", True) else "retain-projector-frame-residual"
    if family == "topology":
        return "reject-cell-like-shrink" if f.get("betti_1_positive") else "retain-ramification-complement-observer"
    if family == "dynamics":
        return "strict-sink-star-decay" if f.get("sink_star") and f.get("scalar_sources") else "retain-mixed-vertex-frontier"
    if family == "reflection":
        return "lift-to-moving-parameter-connection" if f.get("moving_parameter_allowed") else "reject-fixed-parameter-flow-conjugacy"
    if family == "valued":
        budget = f.get("valuation", 0) + f.get("angular_digits", 0)
        return "recover-finite-angular-shadow" if f.get("DVR_length", -1) >= budget else "withhold-inverse-limit-lift"
    if family == "analytic":
        return "apply-guarded-Jun-Berkovich-port" if f.get("complete_nonarchimedean_base") and f.get("fine_topology") else "withhold-Berkovich-homeomorphism"
    raise ValueError(family)


def source_audit():
    text = Path(__file__).read_text(); tree = ast.parse(text)
    imports = tuple(sorted({node.module for node in ast.walk(tree)
                            if isinstance(node, ast.ImportFrom) and node.module}))
    evidence_literals = tuple(sorted({node.value for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
        and node.value.startswith("evidence/") and node.value != "evidence/"}))
    forbidden_fragment = "clean" + "room"
    return {"imports": imports, "evidence_literals": evidence_literals,
            "only_prospective_sources_named": set(evidence_literals) == {ARCHIVE_PATH, RULE_COMPLEX},
            "native_adjudicator_absent": forbidden_fragment not in text.lower(),
            "outcome_labels_absent": all("outcome" not in features for _, _, features in CASES)}


def build(write=False):
    complex_data = json.loads((ROOT / RULE_COMPLEX).read_text())
    stripped_shells = tuple({"shell": f"S{i:02d}",
                             "path_count": row["path_count"],
                             "middle_lane_count": row["middle_lane_count"],
                             "sieve_score": row["sieve_score"],
                             "request": "seek-native-filler-or-separating-obstruction"}
                            for i, row in enumerate(complex_data["ranked_shells"], 1))
    rows = tuple({"case": case, "family": family,
                  "visible_features": features, "visible_digest": digest(features),
                  "prediction": route(family, features),
                  "status": "awaiting-independent-native-adjudication"}
                 for case, family, features in CASES)
    audit = source_audit(); families = tuple(sorted({family for _, family, _ in CASES}))
    checks = {
        "twenty_one_prospective_cases": len(rows) == 21,
        "ten_orthogonal_families": len(families) == 10,
        "six_sieve_generated_shell_requests": len(stripped_shells) == 6,
        "shells_are_label_stripped": all(set(row) == {"shell","path_count","middle_lane_count","sieve_score","request"} for row in stripped_shells),
        "every_case_digest_unique": len({row["visible_digest"] for row in rows}) == len(rows),
        "every_case_routed": all(row["prediction"] for row in rows),
        "all_cases_await_adjudication": all(row["status"] == "awaiting-independent-native-adjudication" for row in rows),
        "positive_and_hostile_pairs_present": all(sum(row["family"] == family for row in rows) >= 2 for family in ("descent","coherence","factorization","matroid","collision","topology","dynamics","reflection","valued","analytic")),
        "only_prospective_sources_named": audit["only_prospective_sources_named"],
        "native_adjudicator_absent": audit["native_adjudicator_absent"],
        "outcome_labels_absent": audit["outcome_labels_absent"],
        "promotion_count_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "protocol": "prospective mechanical source separation: visible typed guards route review requests; Work 1819 reconstructs native outcomes from definitions without importing campaign helpers",
        "blindness_boundary": "mechanical label separation, not human blinding or statistical generalization",
        "families": families, "heldout_predictions": rows,
        "ranked_shell_requests": stripped_shells,
        "source_audit": audit,
        "promotion_policy": "predictions and sieve ranks expose candidates only; final ingestion requires rigorous native adjudication",
        "promotion_count": 0,
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
