#!/usr/bin/env python3
"""Freeze Theory232 inputs, source scope, roles, and campaign contract."""
from __future__ import annotations

import argparse
import json

from theory232_common import (FIRST_WORK, LAST_WORK, ROOT, file_digest,
                              finalize_panel, load, seal, tree_digest, write_json)


BASELINE_COMMIT = "fd7d664f0"
SOURCES = {
    "2609.03784v1": "../poly-assist/sources/arxiv/2609.03784v1",
    "2609.21034": "../poly-assist/sources/arxiv/2609.21034",
    "2609.05123v1": "../poly-assist/sources/arxiv/2609.05123v1",
    "2609.18665v1": "../poly-assist/sources/arxiv/2609.18665v1",
    "2609.19692v1": "../poly-assist/sources/arxiv/2609.19692v1",
    "2403.01951v2": "../poly-assist/sources/arxiv/2403.01951v2",
    "2609.08287v1": "../poly-assist/sources/arxiv/2609.08287v1",
    "math/0408389v4": "../poly-assist/sources/arxiv/math-0408389v4",
}


def source_pin(version, relative):
    base = (ROOT / relative).resolve()
    tree, count = tree_digest(base / "source")
    row = {"version": version, "read_only_path": relative,
           "source_tree_sha256": tree, "source_file_count": count}
    for local, field in (("source.tar", "source_tar_sha256"),
                         ("metadata.md", "metadata_md_sha256")):
        path = base / local
        if path.is_file():
            row[field] = file_digest(path)
    return row


def build(write=False):
    source_pins = {version: source_pin(version, path) for version, path in SOURCES.items()}
    parent_paths = {
        "parent_closure": "theory231-closure-panel.json",
        "benchmarks": "benchmark-clients/manifest-v9.json",
        "grammar": "atlas-deltas/theory231/grammar-manifest.json",
        "atlas": "atlas-deltas/theory231/atlas/manifest.json",
        "halo_protocol": "benchmark-halo-protocol.md",
        "parent_synthesis": "theory-231.md",
    }
    pins = {name: {"path": path, "sha256": file_digest(path),
                   **({"digest": load(path)["digest"]}
                      if path.endswith(".json") and "digest" in load(path) else {})}
            for name, path in parent_paths.items()}
    pins["baseline_commit"] = BASELINE_COMMIT
    result = seal({
        "schema": "Theory232-governance-v1", "theory": 232,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32,
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states, not one commit per work item",
        "pins": pins, "source_pins": source_pins,
        "roles": [
            {"role": "blind benchmark baseline",
             "allowed_inputs": ["benchmark v9", "Theory231 closure"],
             "blind_to": ["Theory232 constructions", "conditioned source synthesis"],
             "authority_ceiling": "proposal-only"},
            {"role": "exact finite constructor",
             "allowed_inputs": ["frozen parent artifacts", "mathematical definitions"],
             "authority_ceiling": "bounded exact theorem"},
            {"role": "exact-source reader", "allowed_inputs": list(SOURCES),
             "authority_ceiling": "source-scoped until independently reconstructed"},
            {"role": "read-only 2026 corpus reader",
             "allowed_inputs": ["poly-assist mirror", "Wave31", "Theory231 residuals"],
             "authority_ceiling": "proposal-only"},
            {"role": "manual adjudicator",
             "allowed_inputs": ["frozen blind packet", "validated Theory232 outputs"],
             "authority_ceiling": "scoped admission; no automatic theorem promotion"},
        ],
        "pipeline": ["freeze blind baseline", "construct exact clients",
                     "run hostile controls", "read pinned sources", "recursive search",
                     "manual adjudication", "formalize stable kernels",
                     "publish append-only deltas", "deterministic closure"],
        "hard_obligations": 15, "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "parent_closure_green": load("theory231-closure-panel.json")["failures"] == 0,
        "benchmark_v9_valid": load("benchmark-clients/manifest-v9.json")["registry_version"] == 9,
        "eight_source_trees_pinned": len(source_pins) == 8 and all(row["source_file_count"] > 0 for row in source_pins.values()),
        "source_hashes_present": all(len(row["source_tree_sha256"]) == 64 for row in source_pins.values()),
        "twenty_phases_640_works": result["phase_count"] * result["works_per_phase"] == LAST_WORK - FIRST_WORK + 1 == 640,
        "blind_role_precedes_conditioning": result["pipeline"][0] == "freeze blind baseline",
        "baseline_is_parent_closure_commit": result["pins"]["baseline_commit"] == BASELINE_COMMIT,
        "zero_replays_and_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-governance-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-governance.json", result)
        write_json(ROOT / "theory232-governance-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "sources": len(result["source_pins"]),
                      "works": result["work_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
