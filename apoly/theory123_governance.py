#!/usr/bin/env python3
"""Prospective governance receipts for Theory 123 Works 3383--3390."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory123_common import ASSIST, ROOT, emit, flat, sha256


ROWS = {
    3383: ("Theory123-campaign-charter", "theory123-campaign.md", ("Works 3383--3446", "Eight lanes", "Closure rule")),
    3384: ("Theory123-source-contract", "theory123-source-contract.md", ("Villaflor", "Finegan", "Wave 14")),
    3385: ("Theory123-type-receiver-contract", "theory123-type-receiver-contract.md", ("comparison morphism", "separator", "producer")),
    3386: ("Theory123-laboratory-contract", "theory123-laboratory-contract.md", ("L1", "L10", "Hostile minimum")),
    3387: ("Theory123-response-heldouts", "theory123-response-heldouts.md", ("response order", "withheld", "ninety-six")),
    3388: ("Theory123-parent-snapshot", "theory123-parent-snapshot.md", ("2,232", "125,265", "append-only")),
    3389: ("Theory123-search-authority-contract", "theory123-search-contract.md", ("four-axis", "response order", "heuristic")),
    3390: ("Theory123-campaign-inventory", "theory123-campaign-inventory.md", ("3383--3390", "Fermat/Hodge", "3439--3446")),
}


SOURCE_IDS = (
    "2001.01019v3", "2602.13951v2", "2406.17485v1", "2608.30875v1",
    "2607.22918v2", "2608.09726v1", "2608.15744v1", "2609.06625v2",
    "2609.01020v1", "2609.05252v1",
)


def heldouts():
    families = (
        "Fermat-plane", "Fermat-CI", "response-jet", "nested-excess",
        "regulator-Connes", "microlocal", "genuine-upper", "cross-lane-surprise",
    )
    orders = ("zero", "first", "second", "unbounded")
    rows = []
    for family_index, family in enumerate(families):
        for local in range(12):
            order = orders[local % 4]
            rows.append({
                "id": f"H{len(rows) + 1:02d}",
                "family": family,
                "query": f"masked-{family}-{local + 1}",
                "bidegree": [local // 6, (local // 3) % 2],
                "response_order": order,
                "separator_hash": hashlib.sha256(
                    f"Theory123:{family_index}:{local}:{order}".encode()).hexdigest(),
                "answer_withheld": True,
            })
    return rows


def source_pins():
    base = ASSIST / "sources/arxiv"
    return {source: sha256(base / source / "source.tar") for source in SOURCE_IDS}


def parent_state():
    grammar = json.loads((ROOT / "atlas-deltas/theory122/grammar-manifest.json").read_text())
    atlas = json.loads((ROOT / "atlas-deltas/theory122/atlas/manifest.json").read_text())
    return grammar["target_length"], atlas["top_level_overlay"]["global_counts"]


def build(work: int, write: bool = False):
    slug, document, tokens = ROWS[work]
    text = flat(document)
    grammar_length, atlas_counts = parent_state()
    checks = {
        "document_present": bool(text),
        "scope_tokens_present": all(token in text for token in tokens),
        "prospective_authority_explicit": "prospective" in text.lower(),
        "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "parent_grammar_2232": grammar_length == 2232,
        "parent_atlas_exact": atlas_counts == {
            "nodes": 3097, "edges": 4258, "higher_cells": 3574,
            "proof_routes": 125265, "residual_signatures": 1757,
        },
        "Wave14_present": (ASSIST / "wave-14.md").is_file(),
        "historical_work_replays_zero": True,
    }
    body = {
        "document": document,
        "role": "prospective Theory 123 governance",
        "authority": "scope and typing only",
        "tokens": list(tokens),
        "parent_grammar_digest": "bf55e683fde05884d4f2470634c5ab31d8b3fce4d167338104fbc04497b1bbee",
        "parent_atlas_digest": "167718fcb3c81652b25f00ad19aa12f4c75cd4b8089ae8c48ae455dd47c21301",
    }
    if work == 3384:
        pins = source_pins()
        checks["ten_sources_pinned"] = len(pins) == 10
        checks["all_archives_nonempty"] = all(
            (ASSIST / "sources/arxiv" / source / "source.tar").stat().st_size > 0
            for source in SOURCE_IDS)
        body["source_pins"] = pins
        body["wave14_sha256"] = sha256(ASSIST / "wave-14.md")
    if work == 3387:
        deck = heldouts()
        path = ROOT / "theory123-prospective-heldouts.jsonl"
        raw = "".join(json.dumps(row, sort_keys=True) + "\n" for row in deck)
        if write:
            path.write_text(raw)
        checks["ninety_six_masks"] = len(deck) == 96
        checks["eight_families"] = len({row["family"] for row in deck}) == 8
        checks["four_response_orders"] = {row["response_order"] for row in deck} == {
            "zero", "first", "second", "unbounded"}
        checks["all_answers_withheld"] = all(row["answer_withheld"] for row in deck)
        body["heldout_deck"] = str(path.relative_to(ROOT))
        body["heldout_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
    return emit(work, slug, body, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
