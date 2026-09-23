#!/usr/bin/env python3
"""Verifier-constrained trajectory-policy evaluation for Theory245, no training."""
from __future__ import annotations

import argparse
import hashlib

from atlas_delta_adapter import canonical
from theory241_common import ROOT, load, seal, write_json


def build(write=False):
    search = load("theory245-sketch-v3.json")
    rows = []
    family_counts = {name: chart["candidate_count"] for name, chart in search["charts"].items()}
    for family, chart in sorted(search["charts"].items()):
        for packet in chart["packets"]:
            rules = [edge["rule"] for edge in packet["operation_hyperedges"]]
            status = packet["status"]
            decision = ("admit-existing-selected-family-proof-route" if family == "selected-hodge-lift"
                        else "retain-blocked-missing-native-input" if family == "arbitrary-hodge-boundary"
                        else "retain-source-scoped-analytic-proposal")
            rows.append({
                "schema": "Theory245-trajectory-v1", "id": packet["identifier"],
                "parent_atlas": search["parent"]["atlas_manifest"],
                "parent_grammar": search["parent"]["grammar_manifest"],
                "family": family, "duplicate_family_size": family_counts[family],
                "target_sort": packet["targets"][0], "actions": rules,
                "construction_shape": packet["diagram_shape"],
                "missing_types": sorted({item["expected"][2][0][1]
                                         for item in packet["latent_objects"]}),
                "guard_debt": packet["missing_hypotheses"],
                "status": status, "manual_decision": decision,
                "checker_evidence": ("theory245-global-join.md" if family.startswith("selected")
                                     else "theory245-sketch-adjudication.md"),
                "promotion": False,
            })
    raw = "".join(canonical(row)+"\n" for row in rows).encode("ascii")
    hostile_pass = sum(row["rejected"] for row in search["hostile_controls"])
    packet = seal({
        "schema": "Theory245-verifier-constrained-trajectory-policy-v1",
        "parent": "theory244-policy.json",
        "search_sha256": hashlib.sha256((ROOT / "theory245-sketch-v3.json").read_bytes()).hexdigest(),
        "trajectory_sha256": hashlib.sha256(raw).hexdigest(),
        "exported_routes": len(rows), "mathematical_families": len(family_counts),
        "family_counts": family_counts,
        "effective_sample_size_upper_bound": len(family_counts),
        "checker_budget": len(rows), "symbolic_baseline_budget": len(rows),
        "equal_checker_budget_result": (
            "all routes admitted only to typed/manual triage; no learned proposal was evaluated; "
            "the same checker budget gives no demonstrated gain over the symbolic baseline"),
        "hostile_abstention": {"tested": len(search["hostile_controls"]), "rejected": hostile_pass},
        "useful_partial_constructions": sum(row["partial_count"] for row in search["charts"].values()),
        "temporal_holdout": "Theory245 data not used to train any model; no learned temporal evaluation",
        "whole_lineage_holdout": "not run: three mathematical families, no leakage-safe training sample",
        "leakage_audit": (
            "16 selected-lift routes and 16 arbitrary-boundary routes share the same join theorem; "
            "they are two mathematical families, not 32 independent positives/negatives"),
        "weights_artifact": None, "learned_update": False,
        "return_conditioning_enabled": False, "RL_enabled": False,
        "automatic_promotions": 0,
    })
    assert packet["exported_routes"] == sum(family_counts.values())
    assert hostile_pass == len(search["hostile_controls"])
    if write:
        (ROOT / "theory245-trajectories.jsonl").write_bytes(raw)
        write_json(ROOT / "theory245-policy.json", packet)
    return packet


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"routes": row["exported_routes"], "families": row["mathematical_families"],
           "hostiles": row["hostile_abstention"], "learned_update": row["learned_update"]})
