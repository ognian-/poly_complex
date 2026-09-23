#!/usr/bin/env python3
"""Theory244 verifier-constrained trajectory-policy evaluation, no training."""

from __future__ import annotations

import argparse
import hashlib

from atlas_delta_adapter import canonical
from theory241_common import ROOT, load, seal, write_json


def build(write=False):
    search = load("theory244-search.json")
    rows = []
    for route in search["routes"]:
        rows.append({
            "schema": "Theory244-trajectory-v1", "id": route["id"],
            "parent_atlas": "atlas-deltas/theory243/atlas/manifest.json",
            "parent_grammar": "atlas-deltas/theory243/grammar-manifest.json",
            "seed_sort": route["seed"], "target_sort": route["target"],
            "actions": route["rules"], "guard_debt": route["guard_debt"],
            "checker_outcome": route["status"], "family": route["seed"],
            "promotion": False,
        })
    raw = "".join(canonical(row) + "\n" for row in rows).encode("ascii")
    sha = hashlib.sha256(raw).hexdigest()
    guarded = sum(bool(row["guard_debt"]) for row in rows)
    packet = seal({
        "schema": "Theory244-verifier-constrained-trajectory-policy-v1",
        "parent": "theory243-policy.json", "search_sha256": hashlib.sha256(
            (ROOT / "theory244-search.json").read_bytes()).hexdigest(),
        "trajectory_sha256": sha, "exported_routes": len(rows),
        "seed_families": len(set(row["family"] for row in rows)),
        "effective_sample_size_upper_bound": len(set(row["family"] for row in rows)),
        "checker_budget": len(rows), "symbolic_guard_baseline_budget": len(rows),
        "equal_checker_budget_result": f"all {len(rows)} routes typed and guarded; {guarded} blocked; no learned proposal evaluated",
        "hostile_abstention_targets": ["LocalRay49-to-EdgeChow49",
                                       "MilnorOdd301-to-SmoothOcticChow",
                                       "RawThirdJet-to-FullHodgeScheme"],
        "useful_partial_targets": ["HalfDifferenceChow49", "MilnorOdd301",
                                   "LocalAlgebraic175"],
        "temporal_holdout": "not run: no new trained model",
        "whole_lineage_holdout": "not run: dependent single-campaign routes are not independent families",
        "leakage_audit": "all routes share Theory244 mathematical families; no generated companion is counted as independent training data",
        "weights_artifact": None, "learned_update": False,
        "return_conditioning_enabled": False, "RL_enabled": False,
        "automatic_promotions": 0,
    })
    if write:
        (ROOT / "theory244-trajectories.jsonl").write_bytes(raw)
        write_json(ROOT / "theory244-policy.json", packet)
    return packet


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({"routes": result["exported_routes"], "training": result["learned_update"]})
