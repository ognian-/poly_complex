#!/usr/bin/env python3
"""Pinned governance and read-only Corpus Observatory intake for Theory228."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory228_common import (FIRST_WORK, LAST_WORK, ROOT, file_digest,
                              finalize_panel, load, seal, tree_digest,
                              valid_digest, write_json)


BASELINE_COMMIT = "229fde0cd"
ASSIST = (ROOT / "../poly-assist").resolve()
ASSIST_ADDRESS = Path("../poly-assist")
TARGETS = {
    "2609.21356v1": "sources/arxiv/2609.21356",
    "2609.21034v1": "sources/arxiv/2609.21034",
    "2609.20903v1": "sources/arxiv/2609.20903",
}
WAVE_FILES = (
    "wave-31.md", "wave-31-track4-screening.md",
    "wave-31-track5-distant.md", "wave-31-track6-assembly.md",
)


def source_pin(version, relative):
    directory = ASSIST / relative
    source = directory / "source"
    tree, files = tree_digest(source)
    tar = directory / "source.tar"
    metadata = directory / "metadata.md"
    return {
        "version": version, "logical_id": version.removesuffix("v1"),
        "read_only_path": str(ASSIST_ADDRESS / relative), "source_tree_sha256": tree,
        "source_file_count": files, "source_tar_sha256": file_digest(tar),
        "metadata_sha256": file_digest(metadata),
    }


def build(write=False):
    baseline_full = subprocess.run(("git", "rev-parse", BASELINE_COMMIT), cwd=ROOT,
                                   text=True, capture_output=True, check=True).stdout.strip()
    benchmark_path = "benchmark-clients/manifest-v5.json"
    if not (ROOT / benchmark_path).is_file():
        raise FileNotFoundError("Theory228 requires the immutable benchmark v5 archive")
    pins = {
        "baseline_commit": baseline_full,
        "parent_closure": {"path": "theory227-closure-panel.json",
                           "sha256": file_digest("theory227-closure-panel.json"),
                           "digest": load("theory227-closure-panel.json")["digest"]},
        "atlas": {"path": "atlas-deltas/theory227/atlas/manifest.json",
                  "sha256": file_digest("atlas-deltas/theory227/atlas/manifest.json"),
                  "semantic_digest": digest_value(fast_materialize(
                      "atlas-deltas/theory227/atlas/manifest.json"))},
        "grammar": {"path": "atlas-deltas/theory227/grammar-manifest.json",
                    "sha256": file_digest("atlas-deltas/theory227/grammar-manifest.json"),
                    "semantic_digest": digest_value(reconstruct_grammar(
                        "atlas-deltas/theory227/grammar-manifest.json"))},
        "benchmarks": {"path": benchmark_path,
                       "sha256": file_digest(benchmark_path),
                       "digest": load(benchmark_path)["digest"],
                       "registry_version": load(benchmark_path)["registry_version"]},
    }
    sources = {version: source_pin(version, relative) for version, relative in TARGETS.items()}
    waves = {name: {"path": str(ASSIST_ADDRESS / name), "sha256": file_digest(ASSIST / name)}
             for name in WAVE_FILES}
    roles = [
        {"role_id": "t228_exact_source_reader", "role": "exact-source-reader",
         "allowed_inputs": list(sources),
         "task": "reconstruct exact claims, hypotheses, proof mechanisms, and corrections",
         "authority_ceiling": "advisory until main-agent reconstruction and adjudication"},
        {"role_id": "t228_atlas_adapter_reader", "role": "atlas-adapter-reader",
         "allowed_inputs": ["Wave31", "Theory227", "typed atlas and grammar"],
         "task": "propose typed adapters, residuals, guards, hostile controls, and cheap pilots",
         "authority_ceiling": "proposal-only"},
        {"role_id": "t228_cross_paper_reader", "role": "cross-paper-surprise-reader",
         "allowed_inputs": ["Wave31", "Theory227 successor frontier"],
         "task": "seek multi-paper constructions, distant relations, negatives, and reopenings",
         "authority_ceiling": "proposal-only"},
        {"role_id": "t228_blind_benchmark_sentinel", "role": "blind-sentinel",
         "allowed_inputs": ["benchmark v5", "Theory227 closure and successor"],
         "blind_to": ["Theory228 frontier", "Wave31", "mirrored literature", "reader reports"],
         "authority_ceiling": "proposal-only"},
        {"role_id": "t228_literature_challenger", "role": "literature-conditioned-challenger",
         "allowed_inputs": ["frozen blind output", "validated Theory228 frontier", "adjudicated corpus delta"],
         "authority_ceiling": "advisory; no automatic promotion"},
    ]
    result = seal({
        "schema": "Theory228-governance-and-corpus-intake-v1", "theory": 228,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "pins": pins, "corpus_sources": sources,
        "wave31": waves, "roles": roles,
        "pipeline": ["mirrored", "screened", "deep-read", "source-verified",
                     "typed", "adjudicated", "atlas"],
        "ownership": {"poly-assist": "mirroring, throttling, metadata, checksums, coarse triage",
                      "poly_complex": "read-only deep reading, mathematics, adjudication, atlas admission"},
        "halo_order": ["blind baseline", "internal frontier conditioning",
                       "literature delta challenge", "manual adjudication"],
        "deep_attack_budget": 2, "hard_obligations": 15,
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "baseline_is_ancestor": subprocess.run(
            ("git", "merge-base", "--is-ancestor", BASELINE_COMMIT, "HEAD"), cwd=ROOT).returncode == 0,
        "parent_closure_valid": valid_digest(load("theory227-closure-panel.json"))
            and load("theory227-closure-panel.json")["failures"] == 0,
        "three_target_sources": len(sources) == 3,
        "all_source_trees_nonempty": all(row["source_file_count"] > 0 for row in sources.values()),
        "all_source_hashes_distinct": len({row["source_tar_sha256"] for row in sources.values()}) == 3,
        "four_wave_files_pinned": len(waves) == 4 and all(len(row["sha256"]) == 64 for row in waves.values()),
        "three_reader_roles": sum("reader" in row["role"] for row in roles) == 3,
        "blind_role_excludes_literature": "mirrored literature" in roles[3]["blind_to"],
        "literature_challenge_after_blind": result["halo_order"][0] == "blind baseline"
            and result["halo_order"][2] == "literature delta challenge",
        "read_only_boundary": result["ownership"]["poly_complex"].startswith("read-only"),
        "six_hundred_forty_works": LAST_WORK - FIRST_WORK + 1 == 640,
        "zero_replays_and_promotions": result["historical_work_replays"] == 0
            and result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-governance-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-governance.json", result)
        write_json(ROOT / "theory228-governance-computation-panel.json", panel)
        lines = [
            "# 2026 Corpus Observatory", "",
            "The observatory is the read-only mathematical intake boundary between `poly-assist` and `poly_complex`.", "",
            "`poly-assist` owns downloads, API throttling, metadata, source archives, checksums, and coarse triage. Campaign agents here never redownload or mutate that corpus. They consume pinned mirrored sources and return advisory packets; the main mathematical campaign alone verifies claims, constructs adapters, and admits atlas deltas.", "",
            "## Recurring roles", "",
            "1. **Exact-source reader:** reconstructs theorem statements, hypotheses, proof mechanisms, and counterexamples from mirrored TeX.",
            "2. **Atlas-adapter reader:** proposes typed interfaces, guards, hostile projections, and exact pilots.",
            "3. **Cross-paper/surprise reader:** searches for multi-paper constructions, distant relations, and historical reopenings.", "",
            "## Authority pipeline", "",
            "`mirrored -> screened -> deep-read -> source-verified -> typed -> adjudicated -> atlas`", "",
            "Mirroring and candidate generation are greedy. Promotion is selective and manual. Every admitted result retains paper version, content digest, exact scope, missing hypotheses, and a cheapest falsifier.", "",
            "## Benchmark separation", "",
            "The benchmark order is `blind baseline -> internal-frontier conditioning -> literature challenge -> manual adjudication`. A fresh literature challenger is used only after the blind packet is frozen; the blind sentinel never sees corpus suggestions.", "",
            "## Theory 228 pinned pilot", "",
        ]
        lines += [f"- `{version}`: `{row['source_tar_sha256']}`" for version, row in sources.items()]
        lines += ["", "These pins identify discovery inputs, not theorem authority.", ""]
        (ROOT / "corpus-observatory.md").write_text("\n".join(lines))
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "sources": len(result["corpus_sources"]),
                      "roles": len(result["roles"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
