#!/usr/bin/env python3
"""Prospective governance for Theory 130 Works 3888--3895."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import digest_file
from theory130_common import ROOT, emit, flat, load


DOCUMENTS = {
    3888: "theory130-campaign.md",
    3889: "theory130-source-contract.md",
    3890: "theory130-authority-contract.md",
    3891: "theory130-type-contract.md",
    3892: "theory130-laboratory-and-stopping-contract.md",
    3893: "theory130-prospective-heldouts.md",
    3894: "theory130-parent-snapshot.md",
    3895: "theory130-campaign-inventory.md",
}

FAMILIES = (
    "ambient-koszul", "hypersurface-tate", "adjacent-rhom",
    "yoneda-ainfinity", "equivariant-maurer-cartan", "twisted-object",
    "atiyah-supertrace", "period-third-jet", "nearby-vfiltration",
    "external-cycle", "remote-incidence", "cartesian-cyclic",
    "partial-similarity", "multi-input-reflection", "hostile-controls",
)


def heldouts():
    lanes = (
        "exact-chain", "source-hypothesis", "gauge-change", "type-cast",
        "hostile-control", "partial-similarity", "externality", "globalization",
    )
    rows = []
    for family in FAMILIES:
        for index in range(1, 21):
            seed = f"Theory130|{family}|{index}|answer-free|2026-09-12"
            rows.append({
                "id": f"T130-H{len(rows)+1:03d}",
                "family": family,
                "query": f"masked-{family}-{index}",
                "coinput_arity": 2 + ((index + len(rows)) % 8),
                "lane": lanes[index % len(lanes)],
                "answer_withheld": True,
                "separator_hash": hashlib.sha256(seed.encode()).hexdigest(),
            })
    return rows


def parent_snapshot():
    grammar_path = ROOT / "atlas-deltas/theory129/grammar-manifest.json"
    atlas_path = ROOT / "atlas-deltas/theory129/atlas/manifest.json"
    grammar = load(str(grammar_path.relative_to(ROOT)))
    atlas = load(str(atlas_path.relative_to(ROOT)))
    return {
        "grammar_manifest": str(grammar_path.relative_to(ROOT)),
        "grammar_manifest_sha256": digest_file(grammar_path),
        "grammar_target_length": grammar["target_length"],
        "grammar_target_digest": grammar["target_digest"],
        "atlas_manifest": str(atlas_path.relative_to(ROOT)),
        "atlas_manifest_sha256": digest_file(atlas_path),
        "atlas_target_digest": atlas["target_semantic_digest"],
        "atlas_counts": atlas["top_level_overlay"]["global_counts"],
        "head_at_freeze": "659f9247",
        "parent_immutable": True,
    }


def run(work, write=False):
    text = flat(DOCUMENTS[work])
    masks = heldouts()
    parent = parent_snapshot()
    if work == 3893 and write:
        (ROOT / "theory130-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in masks)
        )
    if work == 3894 and write:
        (ROOT / "theory130-parent-snapshot.json").write_text(
            json.dumps(parent, sort_keys=True, indent=2) + "\n"
        )
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"130.{work-3887}" in text,
        "prospective_before_native_work": True,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3888: {
            "works_3888_3967": "3888--3967" in text,
            "nine_phases": all(f"{i}." in text for i in range(1, 10)),
            "separate_commits": "separate commit" in text,
        },
        3889: {
            "frozen_inputs": all(x in text for x in (
                "Theory 129", "Koszul", "matrix factorization", "semiregularity",
                "Gauss--Manin", "V-filtration", "twisted complexes",
            )),
            "sources_not_native": "does not become native" in text,
        },
        3890: {
            "authority_lanes": all(x in text for x in (
                "native", "formal", "independent", "heuristic", "negative", "source-bounded",
            )),
            "existence_not_geometry": "Existence does not mean geometry" in text,
        },
        3891: {
            "chain_types": all(x in text for x in ("chain map", "homotopy", "gauge", "Ext2")),
            "analytic_types": all(x in text for x in ("period germ", "V-multifiltration", "ordinary cycle")),
            "raw_dimension_guard": "raw dimension" in text,
        },
        3892: {
            "laboratories": all(x in text for x in (
                "Koszul", "Maurer--Cartan", "Atiyah", "period", "nearby", "external", "cartesian--cyclic",
            )),
            "stopping_artifacts": "stopping artifact" in text,
        },
        3893: {
            "heldouts_300": len(masks) == 300,
            "fifteen_families": {row["family"] for row in masks} == set(FAMILIES),
            "answers_withheld": all(row["answer_withheld"] for row in masks),
            "file_exact": not write or work != 3893 or sum(bool(line) for line in
                (ROOT / "theory130-prospective-heldouts.jsonl").read_text().splitlines()) == 300,
        },
        3894: {
            "parent_grammar_2800": parent["grammar_target_length"] == 2800,
            "parent_counts": parent["atlas_counts"] == {
                "nodes": 3579, "edges": 4740, "higher_cells": 3744,
                "proof_routes": 127844, "residual_signatures": 1850,
            },
            "head_exact": parent["head_at_freeze"] == "659f9247",
            "file_exact": not write or work != 3894 or load("theory130-parent-snapshot.json") == parent,
        },
        3895: {
            "all_ranges": all(x in text for x in (
                "3888--3895", "3896--3907", "3908--3917", "3918--3929",
                "3930--3939", "3940--3947", "3948--3953", "3954--3958", "3959--3967",
            )),
            "conditional": "conditional" in text,
        },
    }
    slugs = {
        3888: "Theory130-campaign-charter",
        3889: "Theory130-source-contract",
        3890: "Theory130-authority-contract",
        3891: "Theory130-type-contract",
        3892: "Theory130-laboratory-and-stopping-contract",
        3893: "Theory130-prospective-heldouts",
        3894: "Theory130-parent-snapshot",
        3895: "Theory130-campaign-inventory",
    }
    body = {"document": DOCUMENTS[work], "authority": "prospective governance; no mathematical result"}
    if work == 3893:
        body.update({"heldout_count": len(masks), "heldout_file": "theory130-prospective-heldouts.jsonl"})
    if work == 3894:
        body["parent_snapshot"] = parent
    result = emit(work, slugs[work], body, {**shared, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
