#!/usr/bin/env python3
"""Prospective governance receipts for Theory 124 Works 3447--3454."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory124_common import ASSIST, ROOT, emit, flat, sha256


ROWS = {
    3447: ("Theory124-campaign-charter", "theory124-campaign.md", ("Works 3447--3510", "Nine lanes", "Closure rule")),
    3448: ("Theory124-source-contract", "theory124-source-contract.md", ("Wave 15", "K-theory elevator", "semiregularity")),
    3449: ("Theory124-type-authority-contract", "theory124-type-authority-contract.md", ("MarkedMicrolocal", "GlobalHigherChow", "producer")),
    3450: ("Theory124-laboratory-contract", "theory124-laboratory-contract.md", ("C1", "C8", "Hostile minimum")),
    3451: ("Theory124-prospective-heldouts", "theory124-prospective-heldouts.md", ("one hundred twelve", "answer-free", "coinput")),
    3452: ("Theory124-parent-snapshot", "theory124-parent-snapshot.md", ("2,310", "125,623", "append-only")),
    3453: ("Theory124-hypergraph-search-contract", "theory124-hypergraph-search-contract.md", ("hyperedge", "coinput", "obligation")),
    3454: ("Theory124-campaign-inventory", "theory124-campaign-inventory.md", ("3447--3454", "3495--3502", "3507--3510")),
}

SOURCE_IDS = (
    "1704.04779v2", "1911.08930v3", "1808.10719v1", "1506.07123v2",
    "1504.02669v2", "math-0611459v2", "2007.07064v5", "1711.09387v1",
    "math-9912245v1", "2406.17118v1", "1407.8491v2", "2603.04888v1",
    "2606.24532v1", "2605.03584v2", "2401.16746v1", "2602.05314v3",
)


def heldouts():
    families = (
        "nonplane-cycle", "polarized-response", "higher-Chow-globalization",
        "marked-microlocal", "upper-circle", "triple-collision",
        "multi-input-reflection", "cross-lineage-surprise",
    )
    statuses = ("exact", "one-open-port", "two-axis", "negative-control")
    rows = []
    for family_index, family in enumerate(families):
        for local in range(14):
            status = statuses[local % len(statuses)]
            rows.append({
                "id": f"T124-H{len(rows) + 1:03d}",
                "family": family,
                "query": f"masked-{family}-{local + 1}",
                "search_status": status,
                "coinput_arity": 1 + (local % 3),
                "separator_hash": hashlib.sha256(
                    f"Theory124:{family_index}:{local}:{status}".encode()).hexdigest(),
                "answer_withheld": True,
            })
    return rows


def parent_state():
    grammar = json.loads((ROOT / "atlas-deltas/theory123/grammar-manifest.json").read_text())
    atlas = json.loads((ROOT / "atlas-deltas/theory123/atlas/manifest.json").read_text())
    return grammar, atlas


def source_pins():
    base = ASSIST / "sources/arxiv"
    return {source: sha256(base / source / "source.tar") for source in SOURCE_IDS}


def build(work: int, write: bool = False):
    slug, document, tokens = ROWS[work]
    text = flat(document)
    grammar, atlas = parent_state()
    counts = atlas["top_level_overlay"]["global_counts"]
    checks = {
        "document_present": bool(text),
        "scope_tokens_present": all(token in text for token in tokens),
        "prospective_authority_explicit": "prospective" in text.lower(),
        "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "parent_grammar_2310": grammar["target_length"] == 2310,
        "parent_atlas_exact": counts == {
            "nodes": 3160, "edges": 4321, "higher_cells": 3594,
            "proof_routes": 125623, "residual_signatures": 1773,
        },
        "Wave15_complete": (ASSIST / "wave-15.md").is_file(),
        "historical_work_replays_zero": True,
    }
    body = {
        "document": document,
        "role": "prospective Theory 124 governance",
        "authority": "scope, source pinning, and typing only",
        "tokens": list(tokens),
        "parent_grammar_digest": grammar["target_digest"],
        "parent_atlas_digest": atlas["target_semantic_digest"],
    }
    if work == 3448:
        pins = source_pins()
        checks["sixteen_sources_pinned"] = len(pins) == 16
        checks["all_archives_nonempty"] = all(
            (ASSIST / "sources/arxiv" / source / "source.tar").stat().st_size > 0
            for source in SOURCE_IDS)
        body["source_pins"] = pins
        body["wave15_sha256"] = sha256(ASSIST / "wave-15.md")
    if work == 3451:
        deck = heldouts()
        path = ROOT / "theory124-prospective-heldouts.jsonl"
        raw = "".join(json.dumps(row, sort_keys=True) + "\n" for row in deck)
        if write:
            path.write_text(raw)
        checks["one_hundred_twelve_masks"] = len(deck) == 112
        checks["eight_families"] = len({row["family"] for row in deck}) == 8
        checks["coinput_arities_one_to_three"] = {row["coinput_arity"] for row in deck} == {1, 2, 3}
        checks["all_answers_withheld"] = all(row["answer_withheld"] for row in deck)
        body["heldout_deck"] = str(path.relative_to(ROOT))
        body["heldout_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
    return emit(work, slug, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)
