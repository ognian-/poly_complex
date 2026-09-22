#!/usr/bin/env python3
"""Freeze Theory234 inputs, source claims, roles, and campaign authority."""
from __future__ import annotations

import argparse
import json

from theory234_common import (FIRST_WORK, LAST_WORK, ROOT, file_digest,
                              finalize_panel, load, seal, write_json)


BASELINE_COMMIT = "0aee6e1134c18e1b4c2dd36b8fd552674a6d0ade"
SOURCES = {
    "2609.24931v1": {
        "title": "A Proof of the Most Informative Boolean Function Conjecture",
        "authors": ["Zijie Chen", "Amin Gohari", "Adel Javanmard", "Honghao Lin",
                    "Vahab Mirrokni", "Chandra Nair", "David P. Woodruff"],
        "submitted": "2026-09-21T17:26:28Z",
        "abs_url": "https://arxiv.org/abs/2609.24931v1",
        "source_tar_sha256": "6f368926e2a0ae59e8af54a332f4c31a13b7678d6bffa83d410e37d1cba196c6",
        "pdf_sha256": "2bc70eaee2fd3b4f757020779a5d3c61e9236308fc37186019471d4a7babfae1",
        "method": "unrestricted four-moment Bellman inequality plus differential induction",
        "artifact": "external Google Drive certificate archive named by the paper",
    },
    "2609.24184v1": {
        "title": "Dictators are most informative",
        "authors": ["Vu Khac Ky", "Tuan Tran"],
        "submitted": "2026-09-21T06:56:11Z",
        "abs_url": "https://arxiv.org/abs/2609.24184v1",
        "source_tar_sha256": "4fc709a610b42371c65033346aaad552178e0ff99d71c2159b0c00c881c560d2",
        "pdf_sha256": "f2fd9b100b8855a3affd042a1857b9a297372ead2126ec55a36c43b1fae195b6",
        "method": "entropy production, profile clocks, and response-complete spectral projection",
        "artifact": "https://github.com/vukhacky/courtade-kumar-conjecture/",
    },
}


def build(write=False):
    parents = {
        "parent_closure": "theory233-closure-panel.json",
        "benchmarks": "benchmark-clients/manifest-v11.json",
        "grammar": "atlas-deltas/theory233/grammar-manifest.json",
        "atlas": "atlas-deltas/theory233/atlas/manifest.json",
        "coordinates": "theory233-coordinate-delta.json",
        "parent_synthesis": "theory-233.md",
        "roadmap": "theory233-roadmap-update.md",
    }
    pins = {name: {"path": path, "sha256": file_digest(path),
                   **({"digest": load(path)["digest"]}
                      if path.endswith(".json") and "digest" in load(path) else {})}
            for name, path in parents.items()}
    pins["baseline_commit"] = BASELINE_COMMIT
    result = seal({
        "schema": "Theory234-governance-v1", "theory": 234,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states, not one commit per work item",
        "pins": pins, "source_pins": SOURCES,
        "source_report": {"path": "theory234-source-report.md",
                          "sha256": file_digest("theory234-source-report.md")},
        "authority_ladder": ["kernel-checked", "finite-exact", "certified-numerical",
                             "source-authorized-preprint", "conditional", "proposal", "negative"],
        "roles": [
            {"role": "blind benchmark baseline", "allowed_inputs": ["benchmark v11", "Theory233 closure"],
             "blind_to": ["Theory234 constructions", "conditioned source synthesis"],
             "authority_ceiling": "proposal-only"},
            {"role": "exact fold constructor", "allowed_inputs": ["finite sets", "ordered costs", "exact matrices"],
             "authority_ceiling": "finite exact theorem"},
            {"role": "Courtade--Kumar source reader", "allowed_inputs": list(SOURCES),
             "authority_ceiling": "source-authorized-preprint until external artifacts replay"},
            {"role": "read-only corpus reader", "allowed_inputs": ["poly-assist mirror", "frozen residuals"],
             "authority_ceiling": "proposal-only"},
            {"role": "manual adjudicator", "allowed_inputs": ["blind packet", "validated Theory234 outputs"],
             "authority_ceiling": "scoped admission; no automatic promotion"},
        ],
        "pipeline": ["freeze blind baseline", "pin source versions", "prove finite fold kernels",
                     "construct native clients", "run hostile controls", "recursive search",
                     "manual adjudication", "formalize stable kernels", "publish append-only deltas"],
        "hard_obligations": 15, "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "parent_closure_green": load("theory233-closure-panel.json")["failures"] == 0,
        "benchmark_v11_valid": load("benchmark-clients/manifest-v11.json")["registry_version"] == 11,
        "two_source_versions_pinned": set(SOURCES) == {"2609.24931v1", "2609.24184v1"},
        "four_source_hashes": all(len(row["source_tar_sha256"]) == len(row["pdf_sha256"]) == 64
                                  for row in SOURCES.values()),
        "source_authority_guarded": "preprint" in result["roles"][2]["authority_ceiling"],
        "twenty_phases_640_works": result["phase_count"] * result["works_per_phase"] == LAST_WORK - FIRST_WORK + 1 == 640,
        "baseline_exact": result["pins"]["baseline_commit"] == BASELINE_COMMIT,
        "blind_first": result["pipeline"][0] == "freeze blind baseline",
        "zero_replays_and_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-governance-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-governance.json", result)
        write_json(ROOT / "theory234-governance-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "sources": len(result["source_pins"]),
                      "works": result["work_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
