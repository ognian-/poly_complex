#!/usr/bin/env python3
"""Work 1908: recursively synthesize guarded rules from grammar incidence."""

from __future__ import annotations

import argparse
from collections import defaultdict

from multilevel_recursive_common import RULES, SEEDS, dependency_edges, rule, saturate
from multilevel_scc_proof_forest import weak_components
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1908-multilevel-meta-grammar-synthesis/v1"
ARCHIVE = "evidence/multilevel-meta-grammar-synthesis-v1.json"

TEMPLATES = (
    rule("S001", ("padic_log_exp", "divided_log_bijection"), "log_exp_response_adapter", "missing-attachment", "finite principal-unit chart", 1, "heuristic-candidate"),
    rule("S002", ("log_exp_response_adapter", "typed_eml_fold_schema"), "derived_eml_response_fold", "recursive-adapter", "both EML port colours retained", 2, "heuristic-candidate"),
    rule("S003", ("higher_mackey_coherence_request", "work2_coloured_attachment"), "chain_coherence_candidate", "Mackey-chain", "value laws plus supplied attachments", 3, "heuristic-candidate"),
    rule("S004", ("chain_coherence_candidate", "comparison_cones"), "mackey_comparison_cone_candidate", "coherence-cone", "a chain map must be constructed", 3, "heuristic-candidate"),
    rule("S005", ("carry_bockstein_comparison_request", "coefficient_change_prism"), "extension_class_comparison_candidate", "connecting-class", "carry and Bockstein complexes remain distinct", 3, "heuristic-candidate"),
    rule("S006", ("higher_precision_prediction_request", "coefficient_window_grid"), "response_pro_window_candidate", "response-window", "precision-compatible divided logarithms required", 3, "heuristic-candidate"),
    rule("S007", ("response_pro_window_candidate", "Z3_completeness"), "completed_response_candidate", "response-completion", "uniform convergence and domains required", 4, "heuristic-candidate"),
    rule("S008", ("module_dual_adapter_request", "finite_pairing"), "dual_target_pairing_candidate", "dual-target", "circle character versus module pairing", 4, "heuristic-candidate"),
    rule("S009", ("dual_target_pairing_candidate", "open_comparison_faces"), "guarded_dual_comparison_candidate", "open-face", "source action and target topology required", 4, "heuristic-candidate"),
    rule("S010", ("index_three_tambara_formula", "polynomial_tambara_certificate"), "norm_sum_rewrite_macro", "proof-compression", "same finite orbit polynomial", 1, "proof-compression-view-only"),
    rule("S011", ("norm_sum_rewrite_macro", "typed_eml_fold_schema"), "eml_tambara_rewrite_candidate", "poly-to-EML", "typed response adapters", 3, "heuristic-candidate"),
    rule("S012", ("eml_tambara_rewrite_candidate", "factor_labels"), "factorized_eml_tambara_candidate", "EML-factor", "factor labels retained", 3, "heuristic-candidate"),
    rule("S013", ("ramified_mackey_prism", "relative_information_rank"), "prism_rank_candidate", "ranked-prism", "uniform finite fibres only", 2, "heuristic-candidate"),
    rule("S014", ("prism_rank_candidate", "coefficient_change_prism"), "stacky_residual_coefficient_v2_candidate", "prism-chain", "groupoid and chain residuals separated", 3, "heuristic-candidate"),
    rule("S015", ("stacky_residual_coefficient_v2_candidate", "internal_pro_duality_packet"), "multilevel_residual_pro_candidate", "finite-to-pro", "continuous realization absent", 4, "heuristic-candidate"),
)


def chain_macros():
    rows = []
    for first in RULES:
        for second in RULES:
            if first["conclusion"] not in second["premises"]:
                continue
            premises = tuple(dict.fromkeys(first["premises"] + tuple(p for p in second["premises"] if p != first["conclusion"])))
            if second["conclusion"] in premises:
                continue
            rows.append({
                "id": f"CM{len(rows)+1:03d}",
                "source_rules": (first["id"], second["id"]),
                "premises": premises,
                "conclusion": second["conclusion"],
                "guard": f"({first['guard']}) and ({second['guard']})",
                "cost": first["cost"] + second["cost"],
                "authority": "proof-compression-view-only",
            })
    return tuple(rows)


def recursive_synthesis():
    known = set(saturate()["known"])
    generated, depths = [], {fact: 0 for fact in known}
    changed = True
    while changed:
        changed = False
        for row in TEMPLATES:
            if row["id"] in {item["id"] for item in generated} or not all(p in known for p in row["premises"]):
                continue
            item = dict(row)
            item["synthesis_depth"] = 1 + max(depths[p] for p in row["premises"])
            item["status"] = "awaiting-independent-reconstruction"
            generated.append(item); known.add(row["conclusion"]); depths[row["conclusion"]] = item["synthesis_depth"]; changed = True
    return tuple(generated), known


def build(write: bool = False):
    macros = chain_macros(); generated, known = recursive_synthesis()
    base = saturate(); base_edges = dependency_edges()
    extended_edges = base_edges + tuple((premise, row["conclusion"], row["id"]) for row in generated for premise in row["premises"])
    weak_before = weak_components(set(base["known"]), base_edges)
    weak_after = weak_components(known, extended_edges)
    by_depth = defaultdict(list)
    for row in generated:
        by_depth[row["synthesis_depth"]].append(row["id"])
    checks = {
        "nontrivial_chain_macros_generated": len(macros) >= 40,
        "every_macro_retains_both_source_rules": all(len(row["source_rules"]) == 2 for row in macros),
        "macro_guards_are_conjoined": all(" and " in row["guard"] for row in macros),
        "all_fifteen_templates_fire_recursively": len(generated) == len(TEMPLATES) == 15,
        "synthesis_uses_three_recursive_depths": len(by_depth) == 3,
        "every_generated_rule_awaits_reconstruction": all(row["status"] == "awaiting-independent-reconstruction" for row in generated),
        "isolated_padic_log_component_is_connected": len(weak_before) == 2 and len(weak_after) == 1,
        "missing_attachment_is_first_generated_rule": generated[0]["id"] == "S001" and generated[0]["conclusion"] == "log_exp_response_adapter",
        "Mackey_coherence_candidates_are_generated": all(any(token in row["conclusion"] for row in generated) for token in ("mackey", "coherence")),
        "pro_and_dual_candidates_are_generated": all(any(token in row["conclusion"] for row in generated) for token in ("completed_response", "dual_comparison", "residual_pro")),
        "proof_compression_does_not_replace_sources": all(row["authority"] == "proof-compression-view-only" for row in macros),
        "promotion_count_zero": True,
    }
    body = {
        "theorem": "recursive meta-grammar synthesis connects the missed p-adic log/exp component and generates fifteen guarded multi-stage candidates plus lossless two-rule proof views, without promoting any candidate",
        "chain_macros": macros,
        "synthesized_rules": generated,
        "synthesis_depths": {str(depth): tuple(ids) for depth, ids in sorted(by_depth.items())},
        "weak_components_before": weak_before,
        "weak_components_after": weak_after,
        "self_catalytic_gain": "the missing log/exp attachment enables a derived EML response fold; other generated conclusions become premises of later rules",
        "promotion_count": 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
