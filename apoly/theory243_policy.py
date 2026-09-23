#!/usr/bin/env python3
"""Export guarded search trajectories; no learned ranking or promotion."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    search_path = ROOT / "theory243-search.json"
    search = json.loads(search_path.read_text())
    trajectories = []
    for r in search["routes"]:
        if r["target"] == "classical_Hodge":
            decision = "reject-as-benchmark-solution"
        elif r["target"] == "native_FoxH":
            decision = "reject-native-guard"
        elif r["guard_debt"]:
            decision = "retain-conditional"
        elif r["target"] == "proper_filtered_GM":
            decision = "retain-source-scoped"
        else:
            decision = "validated-in-native-receiver"
        semantic = [r["seed"], r["target"], r["rules"], r["guard_debt"]]
        trajectories.append({
            "schema": "AtlasTrajectory/Theory243-v1",
            "candidate_id": r["id"],
            "semantic_key": json.dumps(semantic, separators=(",", ":")),
            "seed_type": r["seed"],
            "output_type": r["target"],
            "calls_postorder": r["rules"],
            "missing_types": r["guard_debt"],
            "authority_ceiling": r["authority_ceiling"],
            "manual_decision": decision,
            "provenance": {"search_sha256": sha256(search_path), "evidence": r["last_evidence"]},
            "trajectory_environment_valid": True,
            "automatic_promotion": False,
        })
    out = ROOT / "theory243-trajectories.jsonl"
    out.write_text("".join(json.dumps(t, sort_keys=True) + "\n" for t in trajectories))
    # The 21 routes belong to five seed families; overlapping derivations
    # are not independent training examples or a readiness signal.
    receipt = {
        "schema": "Theory243-verifier-constrained-trajectory-policy-v1",
        "parent": "theory242-policy.json",
        "search_sha256": sha256(search_path),
        "trajectory_sha256": sha256(out),
        "exported_routes": len(trajectories),
        "seed_families": len(set(t["seed_type"] for t in trajectories)),
        "effective_sample_size_upper_bound": len(set(t["seed_type"] for t in trajectories)),
        "checker_budget": len(trajectories),
        "symbolic_guard_baseline_budget": len(trajectories),
        "equal_budget_result": "same 21 typed routes checked against their explicit guards; no learned ranking tested or advantage claimed",
        "hostile_abstention_targets": ["native_FoxH", "classical_Hodge", "rational_period_Chow_map", "global_Chow_complement"],
        "useful_partial_targets": ["Chow_Gram_shape49", "proper_filtered_GM", "rational_Hodge175", "line_span127"],
        "temporal_holdout": "not run: no trained update or new split",
        "whole_lineage_holdout": "not run: five dependent seed families are insufficient for a new generalization claim",
        "leakage_audit": "no training performed; candidate IDs and benchmark verdicts are excluded from policy features",
        "learned_update": False,
        "RL_enabled": False,
        "return_conditioning_enabled": False,
        "weights_artifact": None,
        "automatic_promotions": 0,
    }
    (ROOT / "theory243-policy.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    return receipt


if __name__ == "__main__":
    r = run()
    print(json.dumps({"routes": r["exported_routes"], "families": r["seed_families"], "learned_update": False}))
