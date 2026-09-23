#!/usr/bin/env python3
"""Freeze new typed actions and audit the verifier-constrained policy lane.

No model is trained or evaluated OOD.  Symbolic routes are canonical data
for a future leakage-safe comparison, not positive training examples.
"""
from __future__ import annotations

import argparse
import hashlib

from atlas_delta_adapter import canonical
from theory241_common import ROOT, load, seal, write_json


def build(write: bool = False):
    search = load("theory246-sketch-v3.json")
    actions = [
        {"name": "RanCurveJoin", "sort": "CurveJoinCH2Image180",
         "guard": "same Fermat X; rational H11 divisor; Ran injectivity"},
        {"name": "PairCurveClosure", "sort": "FullFermatHodgeSpan",
         "guard": "character support union 5701+180=5881"},
        {"name": "FilteredFermatSquare", "sort": "SameXFermatChowFilteredSpan",
         "guard": "Q(1)/Q(2), F1/F2, same object"},
        {"name": "RequestNonsplitLift", "sort": "GeneralOcticChow",
         "guard": "NonsplitHodgePersistence and NativeReplacementCycle required"},
        {"name": "AdaptivePrimeNormality", "sort": "AdaptivePrimeTowerNormality",
         "guard": "uniform exceptional mass not supplied"},
        {"name": "GammaTowerEncoding", "sort": "RisingFactorialTower",
         "guard": "gamma ratio identity, not digit normality"},
    ]
    registry = seal({
        "schema": "Theory246-trajectory-action-registry-v1",
        "parent_action_registry": "Theory245 ConstructionSketch V3",
        "parent_synthesis_digest": load("theory245-synthesis.json")["digest"],
        "actions": actions, "count": len(actions),
        "authority": "typed proposal actions; mathematical semantics supplied receiver-locally",
        "automatic_promotions": 0,
    })
    decisions = {
        "same-X-Fermat-closure": "manual-special-fibre-proof-exists",
        "general-octic-native-hole": "retain-open-nonsplit-native-debt",
        "prime-adaptive-hole": "retain-open-uniform-analytic-debt",
        "rising-factorial-encoding": "exact-algebraic-encoding-only",
    }
    rows = []
    for family, chart in sorted(search["charts"].items()):
        for index, route in enumerate(chart["routes"], 1):
            rows.append({
                "schema": "Theory246-trajectory-v1", "id": f"T246-TRJ-{family}-{index:02d}",
                "atlas_manifest": search["atlas"]["manifest"],
                "grammar_manifest": "atlas-deltas/theory245/grammar-manifest.json",
                "action_registry_digest": registry["digest"],
                "family": family, "actions": route["rules"],
                "missing_types": route["missing_sorts"], "guard_debt": route["guard_debt"],
                "manual_decision": decisions[family], "checker": "manual receiver-local mathematics",
                "promotion": False,
            })
    raw = "".join(canonical(row) + "\n" for row in rows).encode("ascii")
    hostiles = search["hostiles"]
    rejected = sum(hostiles[key]["complete_count"] == 0 for key in hostiles)
    receipt = seal({
        "schema": "Theory246-verifier-constrained-trajectory-policy-v1",
        "parent_policy_digest": load("theory245-policy.json")["digest"],
        "action_registry_digest": registry["digest"],
        "search_digest": search["digest"],
        "trajectory_sha256": hashlib.sha256(raw).hexdigest(),
        "exported_routes": len(rows), "mathematical_families": len(decisions),
        "effective_sample_size_upper_bound": len(decisions),
        "symbolic_checker_budget": len(rows), "learned_checker_budget": len(rows),
        "equal_checker_budget_result": "no learned Theory246 proposals evaluated; no measured gain over symbolic V3",
        "useful_partial_constructions": sum(x["partial_count"] for x in search["charts"].values()),
        "hostile_abstention": {"tested": len(hostiles), "rejected": rejected},
        "temporal_holdout": "not run: new action registry has no fitted model",
        "whole_lineage_holdout": "not run: four families are too few independent samples",
        "leakage_audit": "15 coordinate pairs and 45 residual Galois orbits are one Fermat proof family, not 60 training examples",
        "frozen_old_model": "Theory236 model weights retained by digest only; action registry ends at Theory235",
        "weights_artifact": None, "learned_update": False,
        "return_conditioning_enabled": False, "RL_enabled": False,
        "automatic_promotions": 0,
    })
    assert registry["count"] == 6 and len(rows) == 4 and rejected == 2
    if write:
        write_json(ROOT / "theory246-action-registry.json", registry)
        (ROOT / "theory246-trajectories.jsonl").write_bytes(raw)
        write_json(ROOT / "theory246-policy.json", receipt)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"routes": row["exported_routes"], "families": row["mathematical_families"],
           "hostiles": row["hostile_abstention"], "learned_update": row["learned_update"]})
