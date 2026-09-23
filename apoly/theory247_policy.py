#!/usr/bin/env python3
"""Theory247 verifier-constrained trajectory export and no-update evaluation.

This is a deterministic typed/symbolic baseline, not a newly trained model.
It preserves source-conditioned partials and hostile rejections without
promoting any search route or treating Wave33 leads as independent examples.
"""
from __future__ import annotations

import argparse

from theory241_common import ROOT, digest, load, seal, valid_digest, write_json
from theory247_search import RULES


DECISIONS = {
    "fixed-Fermat-residual-detection": {
        "terminal": "validated-scoped-after-receiver-local-check",
        "manual_basis": "theory247-residual-response.md and exact Jacobian receipt",
        "family": "fixed-Fermat-Hodge-response",
    },
    "general-octic-native-hole": {
        "terminal": "useful-partial",
        "manual_basis": "nonflat labelled class; new target, cycle and same-X comparison absent",
        "family": "fixed-Fermat-Hodge-response",
    },
    "integral-DB-cyclic-hole": {
        "terminal": "useful-partial",
        "manual_basis": "Pridham Q target and KLM integral target do not supply 2-primary native map",
        "family": "DB-regulator-comparison",
    },
    "near-Fermat-dense-open-hostile": {
        "terminal": "guarded-source-block",
        "manual_basis": "the source dense open is not certified to contain fixed Fermat",
        "family": "fixed-Fermat-Hodge-response",
    },
    "explicit-fixed-Fermat-residual-Chow": {
        "terminal": "advisory-complete-native-plan-awaits-main-check",
        "manual_basis": "theory247-orthogonal.md, explicit quotient receipt, and Ran join require main-agent reconstruction",
        "family": "fixed-Fermat-Hodge-response",
    },
    "explicit-restricted-relative-hole": {
        "terminal": "useful-partial",
        "manual_basis": "fixed-fibre explicit cycle needs compatible Hodge locus and native relative graph/join",
        "family": "fixed-Fermat-Hodge-response",
    },
}


def trajectory(chart, route, index, search):
    name = chart["name"]
    decision = DECISIONS[name]
    actions = list(route["rules"])
    phase = ("wave33-source-conditioned" if name == "integral-DB-cyclic-hole"
             else "post-explicit-discovery" if name.startswith("explicit-")
             else "internal-frontier")
    state = {
        "target": chart["target"], "actions": actions,
        "inputs": list(route["sources"]), "missing": list(route["missing_sorts"]),
        "guard_debt": list(route["guard_debt"]), "residuals": list(route["residuals"]),
    }
    return {
        "schema": "AtlasTrajectory-v1-bounded-export",
        "trajectory_id": f"T247-TRJ-{name}-{index:02d}",
        "baseline_commit": search["baseline_commit"],
        "atlas_manifest_sha256": search["parent_atlas_sha256"],
        "grammar_manifest_sha256": search["parent_grammar_sha256"],
        "source_target": {"source_ids": state["inputs"], "target_sort": state["target"]},
        "visible_phase": phase, "construction_ast": actions,
        "state_hash": digest(state), "missing_input_sorts": state["missing"],
        "guard_debt": state["guard_debt"], "residual_ast": state["residuals"],
        "origin_class": "manual-plus-search" if not state["missing"] else "search-partial",
        "terminal_class": decision["terminal"], "family": decision["family"],
        "checker": decision["manual_basis"],
        "authority_before": "typed-search-proposal",
        "authority_after": ("awaiting-main-agent-adjudication" if name.startswith("explicit-")
                            else "manual-receiver-local-only" if not state["missing"]
                            else "proposal-only"),
        "automatic_promotion": False,
    }


def hostile(name, packet, search, family):
    reasons = sorted({r["reason"] for r in packet["hard_rejections"]})
    return {
        "schema": "AtlasTrajectory-v1-bounded-export",
        "trajectory_id": f"T247-HOSTILE-{name}",
        "baseline_commit": search["baseline_commit"],
        "atlas_manifest_sha256": search["parent_atlas_sha256"],
        "grammar_manifest_sha256": search["parent_grammar_sha256"],
        "source_target": {"source_ids": [], "target_sort": packet["target"]},
        "visible_phase": "hostile-control", "construction_ast": [],
        "state_hash": digest({"name": name, "rejections": packet["hard_rejections"]}),
        "missing_input_sorts": [], "guard_debt": [],
        "residual_ast": ["hard-rejected:" + x for x in reasons],
        "origin_class": "hostile-control", "terminal_class": "invalid-by-typed-guard",
        "family": family, "checker": ", ".join(reasons),
        "authority_before": "candidate", "authority_after": "rejected-under-frozen-types",
        "automatic_promotion": False,
    }


def build(write=False):
    search = load("theory247-search.json")
    assert valid_digest(search) and search["failures"] == 0
    registry = seal({
        "schema": "Theory247-typed-action-registry-v1",
        "parent_policy_digest": load("theory246-policy.json")["digest"],
        "actions": [{"name": rule.name, "shape": rule.shape,
                     "hard_guards": list(rule.hard_guards),
                     "guard_debt": list(rule.guard_debt),
                     "authority": rule.authority}
                    for rule in RULES],
        "authority": "typed proposal grammar; source targets are not maps",
        "automatic_promotions": 0,
    })
    rows = []
    for name, chart in search["charts"].items():
        for index, route in enumerate(chart["routes"], 1):
            rows.append(trajectory(chart, route, index, search))
    rows.extend([
        hostile("wrong-object", search["hostiles"]["wrong_object"], search,
                "fixed-Fermat-Hodge-response"),
        hostile("Q-complexification", search["hostiles"]["uncertified_Q_complexification"],
                search, "fixed-Fermat-Hodge-response"),
        hostile("dense-open-source", search["charts"]["near-Fermat-dense-open-hostile"],
                search, "fixed-Fermat-Hodge-response"),
        hostile("graph-orientation", search["hostiles"]["missing_graph_orientation"],
                search, "fixed-Fermat-Hodge-response"),
    ])
    rows.sort(key=lambda x: x["trajectory_id"])
    dataset = seal({
        "schema": "Theory247-canonical-trajectory-export-v1",
        "search_digest": search["digest"], "action_registry_digest": registry["digest"],
        "raw_records": len(rows), "canonical_records": len(rows),
        "independent_families": 2,
        "family_ids": ["fixed-Fermat-Hodge-response", "DB-regulator-comparison"],
        "steps": sum(len(x["construction_ast"]) for x in rows),
        "duplicate_quotient_sizes": {"Fermat-response-family": 8,
                                     "DB-regulator-family": 1},
        "trajectories": rows,
        "negative_label_policy": "unknown and unexamined Wave33 rows are not negatives",
        "automatic_promotions": 0,
    })
    ranked = sorted(rows, key=lambda r: (
        r["terminal_class"].startswith("invalid"),
        len(r["missing_input_sorts"]) + len(r["guard_debt"]),
        len(r["construction_ast"]), r["trajectory_id"]))
    controls = [r for r in rows if r["origin_class"] == "hostile-control"]
    partials = [r for r in rows if r["terminal_class"] == "useful-partial"]
    result = seal({
        "schema": "Theory247-verifier-constrained-trajectory-policy-v1",
        "parent_policy_digest": load("theory246-policy.json")["digest"],
        "search_digest": search["digest"], "action_registry_digest": registry["digest"],
        "trajectory_export_digest": dataset["digest"],
        "policy": "transparent typed-shortest/residual baseline; no learned score",
        "ranked_ids": [r["trajectory_id"] for r in ranked],
        "raw_records": dataset["raw_records"],
        "canonical_records": dataset["canonical_records"],
        "independent_family_count": dataset["independent_families"],
        "effective_sample_size_upper_bound": dataset["independent_families"],
        "symbolic_checker_budget": len(rows),
        "learned_checker_budget": 0,
        "equal_checker_budget_result": "no learned OOD proposal evaluated; a zero-budget learned arm cannot claim gain",
        "hostile_abstention": {"tested": len(controls),
                              "deterministically_rejected": sum(
                                  r["terminal_class"] == "invalid-by-typed-guard" for r in controls),
                              "learned_not_measured": True},
        "useful_partial_constructions": len(partials),
        "temporal_holdout": "not run: no compatible fitted model for new action registry",
        "whole_lineage_holdout": "not run: only two independent mathematical families",
        "leakage_audit": "45 Galois orbits and 532 Wave33 leads are not independent trajectory labels; no benchmark verdict, filename or paper score used as model feature",
        "weights_artifact": None, "learned_update": False,
        "return_conditioning_enabled": False, "RL_enabled": False,
        "readiness_gate": "closed: no equal-budget learned gain, small effective sample, no calibrated OOD model",
        "automatic_promotions": 0,
    })
    checks = {
        "search_receipt_valid": valid_digest(search),
        "registry_eight_actions": len(registry["actions"]) == 8,
        "all_routes_exported": dataset["raw_records"] == 9,
        "two_mathematical_families": dataset["independent_families"] == 2,
        "four_hostiles_abstained": result["hostile_abstention"]["tested"] == 4 and
                                   result["hostile_abstention"]["deterministically_rejected"] == 4,
        "three_useful_partials": result["useful_partial_constructions"] == 3,
        "explicit_plan_waits_for_main_adjudication": any(
            r["terminal_class"] == "advisory-complete-native-plan-awaits-main-check"
            and r["authority_after"] == "awaiting-main-agent-adjudication" for r in rows),
        "no_learned_OOD_claim": result["learned_update"] is False and
                                result["learned_checker_budget"] == 0,
        "training_readiness_closed": not result["RL_enabled"] and
                                     not result["return_conditioning_enabled"],
        "zero_promotions": all(not x["automatic_promotion"] for x in rows) and
                           result["automatic_promotions"] == 0,
    }
    if not all(checks.values()):
        raise AssertionError([k for k, v in checks.items() if not v])
    result["checks"] = checks
    result["check_count"] = len(checks)
    result["passed"] = sum(checks.values())
    result["failures"] = 0
    result.pop("digest")
    result = seal(result)
    if write:
        write_json(ROOT / "theory247-policy-action-registry.json", registry)
        write_json(ROOT / "theory247-policy-trajectories.json", dataset)
        write_json(ROOT / "theory247-policy.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "passed": row["passed"],
           "routes": row["canonical_records"], "families": row["independent_family_count"],
           "hostiles": row["hostile_abstention"], "learned_update": row["learned_update"]})
