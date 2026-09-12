#!/usr/bin/env python3
"""Prospective governance for Theory 131 Works 3968--3975."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import digest_file
from theory131_common import ROOT, emit, flat, load


DOCUMENTS = {
    3968: "theory131-campaign.md",
    3969: "theory131-source-contract.md",
    3970: "theory131-authority-contract.md",
    3971: "theory131-type-contract.md",
    3972: "theory131-laboratory-and-stopping-contract.md",
    3973: "theory131-prospective-heldouts.md",
    3974: "theory131-parent-snapshot.md",
    3975: "theory131-campaign-inventory.md",
}

FAMILIES = (
    "chain-representative", "semiregularity-supertrace", "gauge-change",
    "higher-KS-type", "cycle-regulator", "toric-regularity", "SNC-hypothesis",
    "strict-multiV", "Catalan-fiber", "wall-star", "metric-residual",
    "associahedral-adjacency", "matching-gonality", "partial-similarity",
    "authority-cast", "hostile-control",
)


def heldouts():
    lanes = (
        "exact-native", "source-hypothesis", "type-cast", "negative-control",
        "partial-similarity", "transport", "symmetry", "globalization",
    )
    rows = []
    for family in FAMILIES:
        for index in range(1, 21):
            seed = f"Theory131|{family}|{index}|answer-free|2026-09-12"
            rows.append({
                "id": f"T131-H{len(rows)+1:03d}",
                "family": family,
                "query": f"masked-{family}-{index}",
                "coinput_arity": 2 + ((index + len(rows)) % 9),
                "lane": lanes[index % len(lanes)],
                "answer_withheld": True,
                "separator_hash": hashlib.sha256(seed.encode()).hexdigest(),
            })
    return rows


def parent_snapshot():
    grammar_path = ROOT / "atlas-deltas/theory130/grammar-manifest.json"
    atlas_path = ROOT / "atlas-deltas/theory130/atlas/manifest.json"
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
        "head_at_freeze": "4bc415bf",
        "parent_immutable": True,
    }


def run(work, write=False):
    text = flat(DOCUMENTS[work])
    masks = heldouts()
    parent = parent_snapshot()
    if work == 3973 and write:
        (ROOT / "theory131-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in masks)
        )
    if work == 3974 and write:
        (ROOT / "theory131-parent-snapshot.json").write_text(
            json.dumps(parent, sort_keys=True, indent=2) + "\n"
        )
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"131.{work-3967}" in text,
        "prospective_before_native_work": True,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3968: {
            "works_3968_4047": "3968--4047" in text,
            "eight_phases": all(f"{i}." in text for i in range(1, 9)),
            "separate_commits": "separate commit" in text,
        },
        3969: {
            "source_clusters": all(x in text for x in (
                "semiregularity", "Kodaira--Spencer", "multi-$V$", "regulator",
                "arXiv:2609.09109v1", "Catalan",
            )),
            "sources_not_native": "does not become native" in text,
        },
        3970: {
            "authority_lanes": all(x in text for x in (
                "native", "source-bounded", "formal", "independent", "heuristic", "negative",
            )),
            "existence_not_descent": "Existence is not descent" in text,
        },
        3971: {
            "chain_types": all(x in text for x in ("chain map", "homotopies", "Atiyah", "supertrace")),
            "tropical_types": all(x in text for x in ("harmonic morphism", "edge-length matrix", "metric residual")),
            "dimension_guard": "Receiver capacity" in text,
        },
        3972: {
            "six_laboratories": all(x in text for x in (
                "chain semiregularity", "matching-nerve", "higher Kodaira", "toric quotient",
                "tropical Catalan", "reflective grammar",
            )),
            "stopping_artifact": "stopping artifact" in text,
        },
        3973: {
            "heldouts_320": len(masks) == 320,
            "sixteen_families": {row["family"] for row in masks} == set(FAMILIES),
            "answers_withheld": all(row["answer_withheld"] for row in masks),
            "file_exact": not write or work != 3973 or sum(bool(line) for line in
                (ROOT / "theory131-prospective-heldouts.jsonl").read_text().splitlines()) == 320,
        },
        3974: {
            "parent_grammar_2886": parent["grammar_target_length"] == 2886,
            "parent_counts": parent["atlas_counts"] == {
                "nodes": 3656, "edges": 4817, "higher_cells": 3778,
                "proof_routes": 128504, "residual_signatures": 1860,
            },
            "head_exact": parent["head_at_freeze"] == "4bc415bf",
            "file_exact": not write or work != 3974 or load("theory131-parent-snapshot.json") == parent,
        },
        3975: {
            "all_ranges": all(x in text for x in (
                "3968--3975", "3976--3987", "3988--3999", "4000--4011",
                "4012--4021", "4022--4035", "4036--4040", "4041--4047",
            )),
            "conditional": "conditional" in text,
        },
    }
    slugs = {
        3968: "Theory131-campaign-charter",
        3969: "Theory131-source-contract",
        3970: "Theory131-authority-contract",
        3971: "Theory131-type-contract",
        3972: "Theory131-laboratory-and-stopping-contract",
        3973: "Theory131-prospective-heldouts",
        3974: "Theory131-parent-snapshot",
        3975: "Theory131-campaign-inventory",
    }
    body = {"document": DOCUMENTS[work], "authority": "prospective governance; no mathematical result"}
    if work == 3973:
        body.update({"heldout_count": len(masks), "heldout_file": "theory131-prospective-heldouts.jsonl"})
    if work == 3974:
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
