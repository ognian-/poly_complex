#!/usr/bin/env python3
"""Pinned governance, recurrent roles, and corpus boundary for Theory230."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory230_common import (FIRST_WORK, LAST_WORK, ROOT, file_digest,
                              finalize_panel, load, seal, tree_digest,
                              valid_digest, write_json)


BASELINE_COMMIT = "b0b1f7bbc"
ASSIST = (ROOT / "../poly-assist").resolve()
ASSIST_ADDRESS = Path("../poly-assist")
TARGETS = {
    "2609.21034v1": "sources/arxiv/2609.21034",
    "math/0408389v4": "sources/arxiv/math-0408389v4",
    "2609.05123v1": "sources/arxiv/2609.05123v1",
    "2609.18665v1": "sources/arxiv/2609.18665v1",
    "2609.03784v1": "sources/arxiv/2609.03784v1",
    "2609.19692v1": "sources/arxiv/2609.19692v1",
    "2609.08287v1": "sources/arxiv/2609.08287v1",
    "2403.01951v2": "sources/arxiv/2403.01951v2",
    "2609.21356v1": "sources/arxiv/2609.21356",
    "2609.20903v1": "sources/arxiv/2609.20903",
}
WAVE_FILES = ("wave-31.md", "wave-31-track4-screening.md",
              "wave-31-track5-distant.md", "wave-31-track6-assembly.md")


def source_pin(version, relative):
    directory = ASSIST / relative; source = directory / "source"
    tree, files = tree_digest(source)
    row = {"version": version, "read_only_path": str(ASSIST_ADDRESS / relative),
           "source_tree_sha256": tree, "source_file_count": files}
    for name in ("source.tar", "metadata.md"):
        path = directory / name
        if path.is_file():
            row[name.replace(".", "_") + "_sha256"] = file_digest(path)
    return row


def build(write=False):
    baseline_full = subprocess.run(("git", "rev-parse", BASELINE_COMMIT), cwd=ROOT,
                                   text=True, capture_output=True, check=True).stdout.strip()
    benchmark_path = "benchmark-clients/manifest-v7.json"
    pins = {
        "baseline_commit": baseline_full,
        "parent_closure": {"path": "theory229-closure-panel.json",
                           "sha256": file_digest("theory229-closure-panel.json"),
                           "digest": load("theory229-closure-panel.json")["digest"]},
        "atlas": {"path": "atlas-deltas/theory229/atlas/manifest.json",
                  "sha256": file_digest("atlas-deltas/theory229/atlas/manifest.json"),
                  "semantic_digest": digest_value(fast_materialize("atlas-deltas/theory229/atlas/manifest.json"))},
        "grammar": {"path": "atlas-deltas/theory229/grammar-manifest.json",
                    "sha256": file_digest("atlas-deltas/theory229/grammar-manifest.json"),
                    "semantic_digest": digest_value(reconstruct_grammar("atlas-deltas/theory229/grammar-manifest.json"))},
        "benchmarks": {"path": benchmark_path, "sha256": file_digest(benchmark_path),
                       "digest": load(benchmark_path)["digest"], "registry_version": 7},
        "halo_protocol": {"path": "benchmark-halo-protocol.md",
                          "sha256": file_digest("benchmark-halo-protocol.md")},
    }
    sources = {version: source_pin(version, relative) for version, relative in TARGETS.items()}
    waves = {name: {"path": str(ASSIST_ADDRESS / name), "sha256": file_digest(ASSIST / name)}
             for name in WAVE_FILES}
    roles = [
        {"role_id": "t230_db_koszul", "role": "graded-chain exact-source reader",
         "allowed_inputs": ["2609.21034v1", "math/0408389v4", "Theory229"],
         "authority_ceiling": "advisory until main-agent reconstruction"},
        {"role_id": "t230_inertial_weil", "role": "normalizer-parahoric-Weil attacker",
         "allowed_inputs": ["2609.05123v1", "2609.18665v1", "Theory229"],
         "authority_ceiling": "proposal-only"},
        {"role_id": "t230_corpus_surprise", "role": "fresh mirrored-corpus liaison",
         "allowed_inputs": ["read-only mirror", "Wave31", "Theory229 successor frontier"],
         "authority_ceiling": "proposal-only"},
        {"role_id": "t230_blind_halo", "role": "blind benchmark sentinel",
         "allowed_inputs": ["benchmark v7", "Theory229 closure and successor"],
         "blind_to": ["Theory230", "mirrored literature", "other role reports"],
         "authority_ceiling": "proposal-only"},
        {"role_id": "t230_conditioned_halo", "role": "conditioned benchmark challenger",
         "allowed_inputs": ["frozen blind packet", "validated Theory230 delta"],
         "authority_ceiling": "advisory; no automatic promotion"},
    ]
    result = seal({
        "schema": "Theory230-governance-v1", "theory": 230,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "pins": pins, "source_pins": sources,
        "wave31": waves, "roles": roles,
        "pipeline": ["mirrored", "triaged", "deep-read", "source-verified", "typed",
                     "exact-pilot", "hostile-control", "adjudicated", "atlas"],
        "halo_order": ["blind baseline", "frontier validation", "internal conditioning",
                       "literature conditioning", "manual adjudication"],
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states",
        "hard_obligations": 15, "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "baseline_is_ancestor": subprocess.run(("git", "merge-base", "--is-ancestor", BASELINE_COMMIT, "HEAD"), cwd=ROOT).returncode == 0,
        "parent_closure_green": valid_digest(load("theory229-closure-panel.json")) and load("theory229-closure-panel.json")["failures"] == 0,
        "benchmark_v7_immutable_and_valid": valid_digest(load(benchmark_path)) and load(benchmark_path)["registry_version"] == 7,
        "ten_nonempty_source_trees": len(sources) == 10 and all(row["source_file_count"] > 0 for row in sources.values()),
        "four_wave_files_pinned": len(waves) == 4,
        "three_fresh_discovery_readers": sum("reader" in row["role"] or "liaison" in row["role"] or "attacker" in row["role"] for row in roles[:3]) == 3,
        "blind_role_excludes_frontier_and_mirror": set(roles[3]["blind_to"]) == {"Theory230", "mirrored literature", "other role reports"},
        "blind_first": result["halo_order"][0] == "blind baseline",
        "six_hundred_forty_works": LAST_WORK - FIRST_WORK + 1 == 640,
        "zero_replays_and_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-governance-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-governance.json", result)
        write_json(ROOT / "theory230-governance-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "sources": len(result["source_pins"]),
                      "roles": len(result["roles"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
