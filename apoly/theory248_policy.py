#!/usr/bin/env python3
"""Theory248 canonical trajectory export and equal-budget symbolic policy audit.

No model is fitted or updated. The deterministic type gate is replayed from
the frozen search receipt. Both ranking baselines receive the same checked
portfolio and the same manual-review budget; no score has proof authority.
"""
from __future__ import annotations

import argparse
from collections import Counter

from theory241_common import ROOT, digest, load, seal, valid_digest, write_json
from theory248_search import CHARTS, RULES, SEEDS, typed_chart


FAMILIES = {
    "relative-graph-join": "split-pencil-relative-and-semistable",
    "relative-decomposable-regulator": "split-pencil-relative-and-semistable",
    "nonline-rational-span": "Fermat-surface-nonline",
    "integral-Smith-hole": "Fermat-surface-nonline",
    "semistable-ray-Chow-hole": "split-pencil-relative-and-semistable",
    "DB-degree-one-hole": "DB-mixed-complex",
}

HOSTILE_FAMILIES = {
    "wrong_relative_branch": "split-pencil-relative-and-semistable",
    "wrong_ambient_object": "split-pencil-relative-and-semistable",
    "line_only_as_nonline": "Fermat-surface-nonline",
    "degree_zero_only_DB": "DB-mixed-complex",
}

ORIGINS = {
    "relative-graph-join": "Theory248-candidate-plus-published-operation",
    "relative-decomposable-regulator": "Theory248-candidate-plus-source-target",
    "nonline-rational-span": "Theory248-candidate-graph-transfer",
    "integral-Smith-hole": "candidate-rational-span-plus-open-integral-horn",
    "semistable-ray-Chow-hole": "published-open-horn-plus-new-candidate-family",
    "DB-degree-one-hole": "published-open-DB-horn",
}


def terminal(name, route):
    if route["missing_sorts"]:
        return "useful-partial"
    if route["guard_debt"]:
        return "conditional-candidate-pending-receiver-local-review"
    # This branch is retained for schema completeness, not expected here.
    return "syntactic-complete-not-a-proof"


def action_ast(names):
    by_name = {rule.name: rule for rule in RULES}
    return [{"action": name, "shape": by_name[name].shape,
             "input_sorts": [term[2][0][1] for term in by_name[name].inputs],
             "output_sort": by_name[name].output[2][0][1],
             "hard_guards": list(by_name[name].hard_guards),
             "guard_debt": list(by_name[name].guard_debt),
             "residual": by_name[name].residual,
             "dependency_order": step}
            for step, name in enumerate(names, 1)]


def route_trajectory(name, route, index, search):
    chart = next(c for c in CHARTS if c.name == name)
    ast = action_ast(route["rules"])
    canonical_state = {
        "target_port": chart.target,
        "source_ports": sorted((SEEDS[source].term for source in route["sources"]),
                               key=digest),
        "action_shapes": [(step["action"], step["shape"]) for step in ast],
        "missing_sorts": sorted(route["missing_sorts"]),
        "guard_debt": sorted(route["guard_debt"]),
        "residual_ast": sorted(route["residuals"]),
    }
    states = [digest({**canonical_state, "executed_prefix": ast[:i]})
              for i in range(len(ast) + 1)]
    return {
        "schema": "AtlasTrajectory-v1-bounded-export",
        "trajectory_id": f"T248-TRJ-{name}-{index:02d}",
        "baseline_commit": search["baseline_commit"],
        "atlas_manifest_sha256": search["parent_atlas_sha256"],
        "grammar_manifest_sha256": search["parent_grammar_sha256"],
        "coordinate_digest": load("theory247-coordinate-delta.json")["digest"],
        "benchmark_manifest_sha256": search["benchmark_manifest_sha256"],
        "environment_digest": search["typed_candidate_rule_registry_digest"],
        "source_target": {"source_ids": sorted(route["sources"]),
                          "target_port": chart.target},
        "visible_phase": "candidate-conditioned-preview",
        "visible_atlas_slice": "published-Theory247-plus-typed-preview",
        "construction_ast": ast,
        "dependency_partial_order": [[i, i + 1] for i in range(1, len(ast))],
        "state_hashes": states,
        "substitutions": {}, "closed_port_language": True,
        "missing_input_sorts": sorted(route["missing_sorts"]),
        "guard_debt": sorted(route["guard_debt"]),
        "residual_ast": sorted(route["residuals"]),
        "checker_requests": sorted(set(route["missing_sorts"] + route["guard_debt"])),
        "checker_results": "typed route and declared finite guards only; geometric guards pending",
        "hostile_witnesses": [],
        "origin_class": ORIGINS[name],
        "family": FAMILIES[name],
        "terminal_class": terminal(name, route),
        "authority_before": "typed-search-proposal",
        "authority_after": "candidate-pending-skeptical-receiver-local-adjudication",
        "retrieval": "separate V3 arm; no atlas claim promoted",
        "model": None, "decoding_budget": {"depth": 8, "holes": 3, "routes": 24},
        "manual_decision": "retain as conditional or named partial; never infer proof from search",
        "blind": False, "automatic_promotion": False,
        "canonical_state_hash": digest(canonical_state),
    }


def hostile_trajectory(name, packet, search):
    reasons = sorted({r["reason"] for r in packet["hard_rejections"]})
    witness = [{"attempt": r["attempt"], "reason": r["reason"],
                "detail": r.get("detail")}
               for r in packet["hard_rejections"][:3]]
    canonical_state = {"target_sort": packet["target"],
                       "mutation": name, "reason_classes": reasons,
                       "witness": witness}
    return {
        "schema": "AtlasTrajectory-v1-bounded-export",
        "trajectory_id": f"T248-HOSTILE-{name}",
        "baseline_commit": search["baseline_commit"],
        "atlas_manifest_sha256": search["parent_atlas_sha256"],
        "grammar_manifest_sha256": search["parent_grammar_sha256"],
        "coordinate_digest": load("theory247-coordinate-delta.json")["digest"],
        "benchmark_manifest_sha256": search["benchmark_manifest_sha256"],
        "environment_digest": search["typed_candidate_rule_registry_digest"],
        "source_target": {"source_ids": list(packet["visible_seeds"]),
                          "target_sort": packet["target"]},
        "visible_phase": "hostile-control",
        "visible_atlas_slice": "published-Theory247-plus-deliberate-type-mutation",
        "construction_ast": [], "dependency_partial_order": [],
        "state_hashes": [digest(canonical_state)],
        "substitutions": {}, "closed_port_language": True,
        "missing_input_sorts": [], "guard_debt": [],
        "residual_ast": ["hard-rejected:" + reason for reason in reasons],
        "checker_requests": ["typed-unification"],
        "checker_results": "hard type mismatch; not a negative label for unknown mathematics",
        "hostile_witnesses": witness,
        "origin_class": "hostile-control", "family": HOSTILE_FAMILIES[name],
        "terminal_class": "invalid-by-frozen-typed-executor",
        "authority_before": "deliberate-hostile-proposal",
        "authority_after": "rejected-under-declared-ports",
        "retrieval": "none", "model": None,
        "decoding_budget": {"depth": 8, "holes": 3, "routes": 24},
        "manual_decision": "retain cheapest type falsifier; do not infer a global impossibility",
        "blind": False, "automatic_promotion": False,
        "canonical_state_hash": digest(canonical_state),
    }


def rank_features(row):
    """Post-type-check symbolic features, excluding labels and provenance."""
    return {"target_sort": row["source_target"].get("target_sort") or
            row["source_target"]["target_port"][2][0][1],
            "actions": [step["action"] for step in row["construction_ast"]],
            "source_count": len(row["source_target"]["source_ids"]),
            "missing_count": len(row["missing_input_sorts"]),
            "guard_debt_count": len(row["guard_debt"])}


def evaluate_order(rows, key, budget):
    valid = [row for row in rows if not row["terminal_class"].startswith("invalid")]
    ranked = sorted(valid, key=key)
    selected = ranked[:budget]
    first_partial = next((i for i, row in enumerate(selected, 1)
                          if row["terminal_class"] == "useful-partial"), None)
    return {
        "ranked_ids": [row["trajectory_id"] for row in ranked],
        "manual_review_budget": budget,
        "selected_ids": [row["trajectory_id"] for row in selected],
        "useful_partial_count": sum(row["terminal_class"] == "useful-partial"
                                    for row in selected),
        "first_useful_partial_review_slot": first_partial,
        "family_diversity": len({row["family"] for row in selected}),
        "valid_action_rate_after_gate": 1.0 if selected else None,
        "proof_promotions": 0,
    }


def build(write=False):
    search = load("theory248-search.json")
    assert valid_digest(search) and search["failures"] == 0
    replay = {chart.name: typed_chart(chart) for chart in CHARTS}
    assert digest(replay) == digest(search["charts"])
    old_registry = load("theory247-policy-action-registry.json")
    assert valid_digest(old_registry)
    action_registry = seal({
        "schema": "Theory248-typed-preview-action-registry-v1",
        "parent_action_registry_digest": old_registry["digest"],
        "frozen_grammar_manifest_sha256": search["parent_grammar_sha256"],
        "actions": [{"name": rule.name, "shape": rule.shape,
                     "input_sorts": [term[2][0][1] for term in rule.inputs],
                     "output_sort": rule.output[2][0][1],
                     "hard_guards": list(rule.hard_guards),
                     "guard_debt": list(rule.guard_debt),
                     "residual": rule.residual,
                     "authority": rule.authority}
                    for rule in RULES],
        "authority": "preview proposal grammar, not a published grammar delta",
        "automatic_promotions": 0,
    })
    rows = []
    for name, chart in search["charts"].items():
        for index, route in enumerate(chart["routes"], 1):
            rows.append(route_trajectory(name, route, index, search))
    for name, packet in search["hostiles"].items():
        rows.append(hostile_trajectory(name, packet, search))
    rows.sort(key=lambda row: row["trajectory_id"])
    family_counts = dict(sorted(Counter(row["family"] for row in rows).items()))
    state_hashes = [row["canonical_state_hash"] for row in rows]
    dataset = seal({
        "schema": "Theory248-canonical-trajectory-export-v1",
        "search_digest": search["digest"],
        "action_registry_digest": action_registry["digest"],
        "raw_records": len(rows), "canonical_records": len(set(state_hashes)),
        "independent_families": len(family_counts),
        "family_ids": sorted(family_counts),
        "action_steps": sum(len(row["construction_ast"]) for row in rows),
        "duplicate_quotient_sizes": family_counts,
        "companion_receipts_collapsed": {
            "split-pencil-relative": ["theory248-relative.md", "theory248-relative.json"],
            "Fermat-surface-nonline": ["theory248-nonline.md", "theory248-nonline.json"],
            "rule": "notes and finite companion receipts are one family, not independent labels"},
        "canonicalization": "closed ports; alpha/global address and harmless serialization order removed; distinct residual/hostile routes retained",
        "negative_label_policy": "unexamined and absent maps are not negative labels; only explicit hostiles are invalid",
        "trajectories": rows,
        "automatic_promotions": 0,
    })
    controls = [row for row in rows if row["terminal_class"].startswith("invalid")]
    valid = [row for row in rows if row not in controls]
    budget = min(4, len(valid))
    uniform = evaluate_order(rows, lambda row: digest(rank_features(row)), budget)
    typed_shortest = evaluate_order(rows, lambda row: (
        len(row["missing_input_sorts"]) + len(row["guard_debt"]),
        len(row["construction_ast"]), digest(rank_features(row))), budget)
    old_names = {row["name"] for row in old_registry["actions"]}
    new_names = {row["name"] for row in action_registry["actions"]}
    per_family_actions = {
        family: sorted({step["action"] for row in valid if row["family"] == family
                        for step in row["construction_ast"]})
        for family in family_counts}
    lineage_overlap = {
        family: sorted(set(actions) & set().union(*(
            set(other) for other_family, other in per_family_actions.items()
            if other_family != family)))
        for family, actions in per_family_actions.items()}
    result = {
        "schema": "Theory248-verifier-constrained-trajectory-policy-v1",
        "parent_policy_digest": load("theory247-policy.json")["digest"],
        "search_digest": search["digest"],
        "action_registry_digest": action_registry["digest"],
        "trajectory_export_digest": dataset["digest"],
        "policy": "no-update post-type-check symbolic uniform and typed-shortest ranking",
        "raw_records": dataset["raw_records"],
        "canonical_records": dataset["canonical_records"],
        "independent_family_count": dataset["independent_families"],
        "effective_sample_size_upper_bound": dataset["independent_families"],
        "symbolic_type_checker_budget_per_arm": len(rows),
        "manual_review_budget_per_arm": budget,
        "learned_checker_budget": 0,
        "equal_checker_budget_comparison": {
            "uniform": uniform, "typed_shortest": typed_shortest,
            "scope": "equal deterministic type-check and manual-review budgets; two symbolic baselines only",
            "learned_gain_claimed": False},
        "hostile_abstention": {"tested": len(controls),
                              "deterministically_rejected": len(controls),
                              "learned_not_measured": True},
        "useful_partial_constructions": sum(
            row["terminal_class"] == "useful-partial" for row in valid),
        "conditional_candidate_constructions": sum(
            row["terminal_class"].startswith("conditional") for row in valid),
        "temporal_holdout": {
            "frozen_T247_actions": len(old_names),
            "new_T248_preview_actions": len(new_names),
            "exact_action_overlap": sorted(old_names & new_names),
            "frozen_model": None,
            "result": "action-coverage audit only; no compatible trained model and no temporal recovery claim"},
        "whole_lineage_holdout": {
            "family_action_overlap_with_other_families": lineage_overlap,
            "fitted_model": None,
            "result": "not run as learned holdout; three effective families cannot support fit and OOD evaluation"},
        "masked_route_recovery": "not measured by a learned policy; conditioned preview is not an independent hidden route",
        "leakage_audit": {
            "feature_inputs": ["target sort", "action shape", "source count", "post-type missing count", "post-type guard debt"],
            "excluded_from_ranking": ["claim numbers", "work IDs", "filenames", "source authority", "benchmark verdicts", "manual terminal class"],
            "family_deduplication": "relative md/json and nonline md/json companions quotient to one family each",
            "audit_pass": True},
        "weights_artifact": None,
        "model_update": False, "return_conditioning_enabled": False,
        "RL_enabled": False,
        "readiness_gate": {
            "deterministic_replay": True, "duplication_and_leakage_audit": True,
            "learned_equal_budget_holdout_gain": False,
            "score_calibration": False,
            "manual_portfolio_usefulness_confirmed": False,
            "effective_sample_support": False,
            "open": False},
        "automatic_promotions": 0,
    }
    checks = {
        "search_receipt_valid": valid_digest(search),
        "replay_hash_stable": digest(replay) == digest(search["charts"]),
        "nine_preview_actions": len(action_registry["actions"]) == 9,
        "all_trajectories_canonical": dataset["raw_records"] == dataset["canonical_records"],
        "three_effective_families": dataset["independent_families"] == 3,
        "four_hostiles_rejected": len(controls) == 4 and all(row["hostile_witnesses"] for row in controls),
        "candidate_guard_debt_retained": all(row["guard_debt"] for row in valid
                                              if not row["missing_input_sorts"]),
        "equal_symbolic_budgets": uniform["manual_review_budget"] == typed_shortest["manual_review_budget"] == budget,
        "old_new_exact_action_nonoverlap": not old_names & new_names,
        "no_learned_gain_claim": not result["equal_checker_budget_comparison"]["learned_gain_claimed"]
                                 and result["learned_checker_budget"] == 0,
        "readiness_closed": not result["readiness_gate"]["open"] and not result["RL_enabled"]
                            and not result["return_conditioning_enabled"],
        "zero_automatic_promotions": all(not row["automatic_promotion"] for row in rows)
                                     and result["automatic_promotions"] == 0,
    }
    if not all(checks.values()):
        raise AssertionError([key for key, ok in checks.items() if not ok])
    result.update({"checks": checks, "check_count": len(checks),
                   "passed": sum(checks.values()), "failures": 0})
    result = seal(result)
    if write:
        write_json(ROOT / "theory248-policy-action-registry.json", action_registry)
        write_json(ROOT / "theory248-policy-trajectories.json", dataset)
        write_json(ROOT / "theory248-policy.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "passed": row["passed"],
           "trajectories": row["canonical_records"],
           "families": row["independent_family_count"],
           "hostiles": row["hostile_abstention"],
           "model_update": row["model_update"]})
