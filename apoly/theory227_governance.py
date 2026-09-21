#!/usr/bin/env python3
"""Pinned governance and fresh-role assignments for Theory227."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory227_common import (FIRST_WORK, LAST_WORK, ROOT, file_digest,
                              finalize_panel, load, seal, valid_digest, write_json)


BASELINE_COMMIT = "90d7725b0"
ROLE_IDS = ("harmonic-attacker", "building-planar-attacker", "blind-four-client-sentinel")


def build(write=False):
    baseline_full = subprocess.run(("git", "rev-parse", BASELINE_COMMIT), cwd=ROOT,
                                   text=True, capture_output=True, check=True).stdout.strip()
    atlas_manifest = "atlas-deltas/theory226/atlas/manifest.json"
    grammar_manifest = "atlas-deltas/theory226/grammar-manifest.json"
    # Pin the immutable pre-campaign registry.  The conventional manifest path
    # advances to v5 during this campaign and therefore cannot be a baseline
    # input for deterministic reconstruction.
    benchmark_manifest = "benchmark-clients/manifest-v4.json"
    pins = {
        "baseline_commit": BASELINE_COMMIT,
        "construction_boundary_commit": baseline_full,
        "Theory226_closure": {
            "path": "theory226-closure-panel.json",
            "sha256": file_digest("theory226-closure-panel.json"),
            "digest": load("theory226-closure-panel.json")["digest"],
        },
        "atlas": {
            "path": atlas_manifest, "sha256": file_digest(atlas_manifest),
            "semantic_digest": digest_value(fast_materialize(atlas_manifest)),
        },
        "grammar": {
            "path": grammar_manifest, "sha256": file_digest(grammar_manifest),
            "semantic_digest": digest_value(reconstruct_grammar(grammar_manifest)),
        },
        "benchmarks": {
            "path": benchmark_manifest, "sha256": file_digest(benchmark_manifest),
            "digest": load(benchmark_manifest)["digest"], "registry_version": 4,
        },
        "successor": {
            "path": "theory226-successor-ranking.json",
            "sha256": file_digest("theory226-successor-ranking.json"),
            "digest": load("theory226-successor-ranking.json")["digest"],
        },
    }
    assignments = [
        {
            "role_id": "harmonic-attacker", "role": "attacker",
            "allowed_inputs": ["theory226-harmonic-native.json", "theory226-harmonic-extension.json",
                               "theory225-harmonic.json"],
            "question": "Does the 24-address packet admit a source-licensed native receiver?",
            "authority_ceiling": "advisory until independently reconstructed",
        },
        {
            "role_id": "building-planar-attacker", "role": "attacker",
            "allowed_inputs": ["theory226-lie-w2.json", "theory226-planar-completion.json"],
            "question": "Can D8 source replacement, q=3 overlap, and contextual completion be made exact?",
            "authority_ceiling": "advisory until independently reconstructed",
        },
        {
            "role_id": "blind-four-client-sentinel", "role": "sentinel",
            "allowed_inputs": [benchmark_manifest, "theory226-closure-panel.json",
                               "theory226-successor-ranking.json"],
            "question": "What typed inputs and triggers are visible before the Theory227 frontier?",
            "blind_to": ["Theory227 conclusions", "Theory227 conditioned deltas"],
            "authority_ceiling": "proposal-only",
        },
    ]
    result = seal({
        "schema": "Theory227-governance-v1", "theory": 227,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "topics_per_phase": 8,
        "pins": pins, "assignments": assignments,
        "deep_attack_budget": 2, "hard_obligations": 15,
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "semantic validated phase boundaries",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "baseline_commit_is_ancestor": subprocess.run(
            ("git", "merge-base", "--is-ancestor", BASELINE_COMMIT, "HEAD"), cwd=ROOT).returncode == 0,
        "Theory226_closure_valid": valid_digest(load("theory226-closure-panel.json"))
            and load("theory226-closure-panel.json")["failures"] == 0,
        "atlas_digest_matches": pins["atlas"]["semantic_digest"]
            == load(atlas_manifest)["target_semantic_digest"],
        "grammar_digest_matches": pins["grammar"]["semantic_digest"]
            == load(grammar_manifest)["target_digest"],
        "four_v4_clients": len(load(benchmark_manifest)["clients"]) == 4
            and load(benchmark_manifest)["registry_version"] == 4,
        "fifteen_hard_obligations": result["hard_obligations"] == 15,
        "three_fresh_roles": [row["role_id"] for row in assignments] == list(ROLE_IDS),
        "two_deep_attacks_max": result["deep_attack_budget"] == 2,
        "six_hundred_forty_works": LAST_WORK - FIRST_WORK + 1 == 640,
        "no_historical_replay": result["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-governance-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-governance.json", result)
        write_json(ROOT / "theory227-governance-computation-panel.json", panel)
        write_json(ROOT / "theory227-campaign-contract.json", seal({
            "schema": "Theory227-campaign-contract-v1", "theory": 227,
            "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
            "works_per_phase": 32, "topics_per_phase": 8,
            "governing_rule": result["governing_rule"],
            "commit_policy": result["commit_policy"],
            "hard_obligations": 15, "automatic_promotions": 0,
        }))
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "roles": len(result["assignments"]),
                      "baseline": BASELINE_COMMIT}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
