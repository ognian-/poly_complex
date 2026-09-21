#!/usr/bin/env python3
"""Freeze Theory231 inputs, source scope, roles, and campaign contract."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory231_common import (FIRST_WORK, LAST_WORK, ROOT, file_digest,
                              finalize_panel, load, seal, tree_digest, write_json)


BASELINE_COMMIT = "8d59efdcffb0f46ff115eb0b935c97e6002dc097"
SOURCES = {
    "2403.01951v2": "../poly-assist/sources/arxiv/2403.01951v2",
    "2609.03784v1": "../poly-assist/sources/arxiv/2609.03784v1",
    "2609.05123v1": "../poly-assist/sources/arxiv/2609.05123v1",
    "2609.18665v1": "../poly-assist/sources/arxiv/2609.18665v1",
    "2609.19692v1": "../poly-assist/sources/arxiv/2609.19692v1",
    "2609.21034v1": "../poly-assist/sources/arxiv/2609.21034",
    "math/0408389v4": "../poly-assist/sources/arxiv/math-0408389v4",
}
SOURCE_FILES = {
    "2609.06625v2-microlocal-Radon": "../poly-assist/sources/arxiv/2609.06625v2/source/Microlocal-0909-3.tex",
}


def source_pin(version, relative):
    base = (ROOT / relative).resolve(); source = base / "source"
    tree, count = tree_digest(source)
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
    source_files = {name: {"path": path, "sha256": file_digest(path)}
                    for name, path in SOURCE_FILES.items()}
    parent_paths = {
        "parent_closure": "theory230-closure-panel.json",
        "benchmarks": "benchmark-clients/manifest-v8.json",
        "grammar": "atlas-deltas/theory230/grammar-manifest.json",
        "atlas": "atlas-deltas/theory230/atlas/manifest.json",
        "halo_protocol": "benchmark-halo-protocol.md",
    }
    pins = {name: {"path": path, "sha256": file_digest(path),
                   **({"digest": load(path)["digest"]} if path.endswith(".json") and "digest" in load(path) else {})}
            for name, path in parent_paths.items()}
    pins["baseline_commit"] = BASELINE_COMMIT
    result = seal({
        "schema": "Theory231-governance-v1", "theory": 231,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20, "works_per_phase": 32,
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states, not one commit per work item",
        "pins": pins, "source_pins": source_pins, "source_file_pins": source_files,
        "roles": [
            {"role": "blind benchmark baseline", "allowed_inputs": ["benchmark v8", "Theory230 closure"],
             "blind_to": ["Theory231 constructions", "conditioned source synthesis"],
             "authority_ceiling": "proposal-only"},
            {"role": "exact-source reconstruction", "allowed_inputs": list(SOURCES),
             "authority_ceiling": "source-scoped until independently reconstructed"},
            {"role": "cross-lineage corpus reader", "allowed_inputs": ["read-only poly-assist mirror", "Theory230 residuals"],
             "authority_ceiling": "proposal-only"},
            {"role": "manual adjudicator", "allowed_inputs": ["frozen blind packet", "validated Theory231 outputs"],
             "authority_ceiling": "scoped admission; no automatic theorem promotion"},
        ],
        "pipeline": ["freeze blind baseline", "construct exact clients", "run hostile controls",
                     "read pinned sources", "search", "manual adjudication", "formalize stable kernels",
                     "publish append-only deltas", "deterministic closure"],
        "hard_obligations": 15, "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "parent_closure_green": load("theory230-closure-panel.json")["failures"] == 0,
        "benchmark_v8_valid": load("benchmark-clients/manifest-v8.json")["registry_version"] == 8,
        "seven_source_trees_pinned": len(source_pins) == 7 and all(row["source_file_count"] > 0 for row in source_pins.values()),
        "source_tree_hashes_present": all(len(row["source_tree_sha256"]) == 64 for row in source_pins.values()),
        "microlocal_file_pinned": len(source_files) == 1 and all(len(row["sha256"]) == 64 for row in source_files.values()),
        "twenty_phases_640_works": result["phase_count"] * result["works_per_phase"] == LAST_WORK - FIRST_WORK + 1 == 640,
        "blind_role_precedes_conditioning": result["pipeline"][0] == "freeze blind baseline",
        "zero_replays_and_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-governance-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-governance.json", result)
        write_json(ROOT / "theory231-governance-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "sources": len(result["source_pins"]),
                      "works": result["work_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
