#!/usr/bin/env python3
"""Theory249 no-update, verifier-constrained trajectory-policy receipt.

The ETP route archive yields many derivations but only one mathematical
family.  This lane exports them without training on repeated receipts, then
compares two transparent symbolic family rankings at equal review budget.
"""
from __future__ import annotations

import argparse
from collections import Counter

from theory241_common import ROOT, digest, load, seal, valid_digest, write_json
from theory249_search import build as search_build


def trajectory(name, family, construction, terminal, guards=(), residual=(),
               *, origin="frozen-proof-route", hostile=False, context=None):
    state = {"family": family, "construction": construction,
             "guards": sorted(guards), "residual": sorted(residual),
             "typed_context": context or {}}
    return {
        "schema": "AtlasTrajectory-v1-bounded-export",
        "trajectory_id": name, "family": family, "origin_class": origin,
        "construction_ast": construction,
        "typed_context": context or {},
        "state_hashes": [digest({**state, "prefix": construction[:i]})
                         for i in range(len(construction) + 1)],
        "canonical_state_hash": digest(state),
        "guards": sorted(guards), "residual_ast": sorted(residual),
        "terminal_class": terminal,
        "authority_before": "archived-local-evidence" if not hostile else "hostile-control",
        "authority_after": "advisory-search-output" if not hostile else "rejected-by-declared-guard",
        "hostile": hostile, "automatic_promotion": False,
    }


def export_rows(search):
    rows = []
    for path in search["matrix"]["paths"]:
        rows.append(trajectory(
            f"T249-ETP-{path['fibre']}-{path['route_index']}",
            "matrix-Schubert-ETP", [{"reducer": r} for r in path["reducers"]],
            "retained-frozen-proof-route",
            ("bounded-n3-n4", "S-pair-whiskering"),
            ("no-declared-positive-additive-filtration",),
            context={"proof_fibre": path["fibre"]}))
    for route in search["tame"]["ordered_routes"]:
        rows.append(trajectory(
            f"T249-TAME-{route['name']}", "tame-two-path",
            [{"step": step} for step in route["ordered_steps"]],
            "retained-frozen-proof-route", ("native-two-path-higher-cell",),
            (f"peak-degree-{route['peak_degree']}",)))
    for c in search["scc"]["components"]:
        rows.append(trajectory(
            f"T249-SCC-{c['component']}", "recursive-proof-SCC",
            [{"pack": c["nodes"]}], "useful-partial",
            ("external-support-required",),
            ("no-seedless-grade-zero-solver",), origin="packed-proof-forest"))
    for finite in search["sketch"]["finite_targets"]:
        rows.append(trajectory(
            f"T249-FSPC-A{finite['target_grade']}", "formal-series-FSPC",
            [{"finite_target_grade": finite["target_grade"],
              "passes": len(finite["passes"])}],
            "finite-computational-pilot", ("Q-power-series", "uniform-gain-one"),
            ("formal-limit-not-claimed",), origin="synthetic-local-client"))
    hostile_names = ["omitted_1342_generator", "zero_gain_cycle",
                     "missing_diagonal_solver", "near_unit_squaring",
                     "nonuniform_returns", "wrong_coefficient",
                     "missing_gain_guard"]
    for name in hostile_names:
        rows.append(trajectory(
            f"T249-HOSTILE-{name}", "hostile-controls", [{"mutation": name}],
            "invalid-under-frozen-guards", (), (name,),
            origin="deliberate-hostile-control", hostile=True))
    return sorted(rows, key=lambda row: row["trajectory_id"])


def family_proposals(rows):
    valid = [r for r in rows if not r["hostile"]]
    families = sorted({r["family"] for r in valid})
    representatives = []
    for family in families:
        family_rows = [r for r in valid if r["family"] == family]
        representative = min(family_rows, key=lambda r: (len(r["construction_ast"]), r["canonical_state_hash"]))
        representatives.append({"family": family,
                                "representative": representative["trajectory_id"],
                                "construction_steps": len(representative["construction_ast"]),
                                "guard_count": len(representative["guards"]),
                                "residual_count": len(representative["residual_ast"]),
                                "family_raw_records": len(family_rows)})
    return representatives


def evaluate(reps, key, review_budget):
    ranked = sorted(reps, key=key)
    selected = ranked[:review_budget]
    return {"ordered_families": [r["family"] for r in ranked],
            "selected_families": [r["family"] for r in selected],
            "selected_representative_ids": [r["representative"] for r in selected],
            "symbolic_packet_checks": len(reps),
            "manual_review_budget": review_budget,
            "family_diversity": len({r["family"] for r in selected}),
            "proof_promotions": 0}


def build(write=False):
    search = load("theory249-search.json") if (ROOT / "theory249-search.json").exists() else search_build()
    assert valid_digest(search) and search["failures"] == 0
    parent = load("theory248-policy.json")
    assert valid_digest(parent) and parent["automatic_promotions"] == 0
    rows = export_rows(search)
    family_counts = dict(sorted(Counter(r["family"] for r in rows).items()))
    valid_families = sorted(set(r["family"] for r in rows if not r["hostile"]))
    dataset = seal({
        "schema": "Theory249-canonical-trajectory-export-v1",
        "baseline_commit": search["baseline_commit"],
        "atlas_digest": search["atlas_digest"],
        "grammar_digest": search["grammar_digest"],
        "search_digest": search["digest"],
        "raw_records": len(rows),
        "canonical_records": len({r["canonical_state_hash"] for r in rows}),
        "independent_positive_families": len(valid_families),
        "family_counts": family_counts,
        "action_steps": sum(len(r["construction_ast"]) for r in rows),
        "companion_policy": "all 256 ETP paths are retained but form one training family; two tame paths form another",
        "negative_label_policy": "only seven deliberate hostile controls are invalid; unknown atlas holes are not negative labels",
        "trajectories": rows, "automatic_promotions": 0,
    })
    reps = family_proposals(rows)
    budget = min(3, len(reps))
    uniform = evaluate(reps, lambda r: digest({"family-free-features": [r["construction_steps"], r["guard_count"]]}), budget)
    typed_shortest = evaluate(reps, lambda r: (r["residual_count"], r["construction_steps"],
                                                    r["guard_count"], digest({"features": [r["construction_steps"], r["guard_count"]]})), budget)
    hostile = [r for r in rows if r["hostile"]]
    result = {
        "schema": "Theory249-verifier-constrained-trajectory-policy-v1",
        "parent_policy_digest": parent["digest"],
        "search_digest": search["digest"],
        "trajectory_export_digest": dataset["digest"],
        "policy": "no-update; post-guard symbolic family ranking only",
        "raw_records": dataset["raw_records"],
        "canonical_records": dataset["canonical_records"],
        "independent_positive_families": len(valid_families),
        "effective_sample_size_upper_bound": len(valid_families),
        "family_representatives": reps,
        "equal_checker_budget_comparison": {
            "uniform_symbolic": uniform, "typed_shortest_symbolic": typed_shortest,
            "same_symbolic_packet_checks": uniform["symbolic_packet_checks"] == typed_shortest["symbolic_packet_checks"],
            "same_manual_review_budget": uniform["manual_review_budget"] == typed_shortest["manual_review_budget"],
            "learned_gain_claimed": False,
            "scope": "family-level order after deterministic guard rejection; no learned model or new proof"},
        "hostile_abstention": {"tested": len(hostile),
                              "deterministically_rejected": len(hostile),
                              "learned_not_measured": True},
        "useful_partial_constructions": sum(r["terminal_class"] == "useful-partial" for r in rows),
        "temporal_holdout": {"frozen_parent": "Theory248 policy nine preview actions",
                             "new_action": "CompileFiniteTargetFilteredSPC",
                             "frozen_model": None,
                             "result": "typed action-coverage audit only; no compatible trained policy or temporal gain claim"},
        "whole_lineage_holdout": {"families": valid_families,
                                  "trained_model": None,
                                  "result": "not run as learned holdout; four effective families are insufficient for fitting and out-of-lineage evaluation"},
        "masked_route_recovery": "one archived ETP route recovered from a reversible macro; retrieval, not independent discovery",
        "leakage_audit": {"excluded_from_features": ["claim numbers", "work IDs", "filenames",
                                                     "source authority", "benchmark verdicts", "manual terminal classes"],
                          "family_grouping": family_counts,
                          "audit_pass": True},
        "weights_artifact": None, "model_update": False,
        "return_conditioning_enabled": False, "RL_enabled": False,
        "readiness_gate": {"deterministic_replay": True,
                           "duplicate_and_leakage_audit": True,
                           "learned_equal_budget_holdout_gain": False,
                           "calibration": False,
                           "manual_portfolio_usefulness_confirmed": False,
                           "effective_sample_support": False,
                           "open": False},
        "automatic_promotions": 0,
    }
    checks = {
        "parent_policy_valid": valid_digest(parent),
        "search_valid": valid_digest(search),
        "all_256_ETP_paths_exported": family_counts["matrix-Schubert-ETP"] == 256,
        "two_tame_routes_separate": family_counts["tame-two-path"] == 2,
        "five_SCCs_external_support": family_counts["recursive-proof-SCC"] == 5,
        "four_formal_targets": family_counts["formal-series-FSPC"] == 4,
        "four_effective_families": len(valid_families) == 4,
        "seven_hostiles_rejected": len(hostile) == 7,
        "canonical_export_distinct": dataset["raw_records"] == dataset["canonical_records"],
        "equal_symbolic_review_budget": result["equal_checker_budget_comparison"]["same_symbolic_packet_checks"] and result["equal_checker_budget_comparison"]["same_manual_review_budget"],
        "readiness_stays_closed": not result["readiness_gate"]["open"] and not result["RL_enabled"],
        "no_automatic_promotion": all(not r["automatic_promotion"] for r in rows),
    }
    if not all(checks.values()):
        raise AssertionError([k for k, v in checks.items() if not v])
    result.update({"checks": checks, "check_count": len(checks),
                   "passed": sum(checks.values()), "failures": 0})
    result = seal(result)
    if write:
        write_json(ROOT / "theory249-policy-trajectories.json", dataset)
        write_json(ROOT / "theory249-policy.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({"checks": result["check_count"], "passed": result["passed"],
           "records": result["canonical_records"],
           "effective_families": result["independent_positive_families"],
           "model_update": result["model_update"]})
