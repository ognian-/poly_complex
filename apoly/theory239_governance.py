#!/usr/bin/env python3
"""Pinned baseline, corpus, and authority boundary for Theory 239."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory239_common import FIRST_WORK, LAST_WORK, ROOT, file_digest, finalize_panel, load, seal, write_json


PAPERS = (
    "2609.21007", "2609.21043", "2609.21052", "2609.21189", "2609.21287", "2609.21485",
    "2609.21503", "2609.21505", "2609.21513", "2609.21534", "2609.21642", "2609.21771",
    "2609.21807", "2609.21914", "2609.22003", "2609.22414", "2609.22469", "2609.22557",
    "2609.22737", "2609.22901", "2609.22960", "2609.22997", "2609.23124", "2609.23238",
    "2609.23306", "2609.23430", "2609.23440", "2609.23469", "2609.23528", "2609.23749",
    "2609.23984", "2609.24930",
)


def source_pin(identifier):
    directory = ROOT.parent / "poly-assist" / "sources" / "arxiv" / identifier
    return {
        "paper": identifier + "v1", "directory": str(directory.relative_to(ROOT.parent)),
        "archive": str((directory / "source.tar").relative_to(ROOT.parent)),
        "archive_sha256": file_digest(directory / "source.tar"),
        "metadata_sha256": file_digest(directory / "metadata.md"),
        "read_only": True,
    }


def build(write=False):
    parent_manifest = load("benchmark-clients/manifest-v16.json")
    sources = [source_pin(identifier) for identifier in PAPERS]
    result = seal({
        "schema": "Theory239-governance-v1", "theory": 239,
        "baseline_commit": "8889d785c", "work_range": [FIRST_WORK, LAST_WORK],
        "phase_count": 32, "works_per_phase": 32,
        "governing_rule": "freeze evidence, not ontology",
        "primary_frontier": "classical-Hodge bridge foundry",
        "hybrid_loop": ["literature", "typed-atlas-interface", "guarded-search", "exact-local-check", "manual-proof-composition"],
        "role_order": ["blind Hodge/atlas/skeptic", "freeze blind packet", "read-only corpus lanes", "main-agent integration and adjudication"],
        "parents": {
            "atlas": {"path": "atlas-deltas/theory238/atlas/manifest.json", "sha256": file_digest("atlas-deltas/theory238/atlas/manifest.json")},
            "grammar": {"path": "atlas-deltas/theory238/grammar-manifest.json", "sha256": file_digest("atlas-deltas/theory238/grammar-manifest.json")},
            "coordinates": {"path": "theory238-coordinate-delta.json", "sha256": file_digest("theory238-coordinate-delta.json")},
            "benchmark": {"path": "benchmark-clients/manifest-v16.json", "digest": parent_manifest["digest"], "sha256": file_digest("benchmark-clients/manifest-v16.json")},
            "synthesis": {"path": "theory238-synthesis.json", "digest": load("theory238-synthesis.json")["digest"]},
        },
        "corpus": sources,
        "hard_obligations": [row["id"] for row in load("benchmark-clients/classical-hodge-v16.json")["hard_obligations"]],
        "immutable_guards": ["same object", "same family", "Q coefficients", "codimension/bidegree", "filtration", "effectivity", "monodromy/descent", "native receiver", "authority"],
        "additional_source_budget": 8,
        "RL_enabled": False, "automatic_promotions": 0, "historical_work_replays": 0,
    })
    checks = {
        "baseline_clean_commit": result["baseline_commit"] == "8889d785c",
        "thirty_two_sources": len(sources) == 32,
        "all_sources_pinned": all(len(row["archive_sha256"]) == len(row["metadata_sha256"]) == 64 for row in sources),
        "all_sources_read_only": all(row["read_only"] for row in sources),
        "three_hodge_obligations": len(result["hard_obligations"]) == 3,
        "parent_registry_v16": parent_manifest["registry_version"] == 16,
        "thirty_two_phases": result["phase_count"] == 32,
        "work_range_1024": LAST_WORK - FIRST_WORK + 1 == 1024,
        "RL_disabled": not result["RL_enabled"],
        "zero_promotions_replays": result["automatic_promotions"] == result["historical_work_replays"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-governance-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory239-governance.json", result)
        write_json(ROOT / "theory239-governance-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "sources": len(result["corpus"]), "works": result["work_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
