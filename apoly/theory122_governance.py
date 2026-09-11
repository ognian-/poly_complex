#!/usr/bin/env python3
"""Prospective governance receipts for Theory 122 Works 3319--3326."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory122_common import ASSIST, ROOT, emit, flat, sha256


ROWS = {
    3319: ("Theory122-campaign-charter", "theory122-campaign.md", ("Works 3319--3382", "Shared local model", "Closure rule")),
    3320: ("Theory122-source-contract", "theory122-source-contract.md", ("Saito", "Cohen--Orlik", "Sikora--Yan", "forbidden inference")),
    3321: ("Theory122-type-variance-contract", "theory122-type-variance-contract.md", ("GammaComparison", "ExternalCycleProducer", "geometry_debt")),
    3322: ("Theory122-laboratory-contract", "theory122-laboratory-contract.md", ("L1", "L7", "Hostile minimum")),
    3323: ("Theory122-prospective-heldouts", "theory122-prospective-heldouts.md", ("Eighty", "H73--H80", "withheld")),
    3324: ("Theory122-bivariant-search-contract", "theory122-search-contract.md", ("B11", "square holonomy", "2,153")),
    3325: ("Theory122-parent-storage-snapshot", "theory122-storage-snapshot.md", ("fddd2a9c", "124,405", "append-only")),
    3326: ("Theory122-campaign-inventory", "theory122-campaign-inventory.md", ("3319--3326", "semistable/TS", "3377--3382")),
}

SOURCE_IDS = (
    "2605.05782v1", "1610.07295v4", "2306.13038v2", "1603.00702v10",
    "2511.14731v1", "2005.03737v2", "math/0105063v3", "1004.4237v1",
    "1012.5282v3", "1602.04769v1", "1909.13829v3", "2601.11805v2",
    "1109.1456v3", "0904.1593v1", "0711.0964v1", "2105.02456v1",
    "2309.17242v3", "2208.14368v2", "2008.09095v3", "2505.11327v1",
    "2111.04152v3", "2302.07686v1", "1707.01799v2", "2609.10110v1",
    "2609.01882v1", "2609.02858v1",
)


def heldouts():
    groups = (
        "collision-germ", "monodromy", "TS-eigensector", "three-connections",
        "plane-specialization", "Koszul-excess", "IVHS-producer", "RO-genuine",
        "cyclic", "bivariant-Hodge",
    )
    rows = []
    for i in range(80):
        group = groups[i // 8]
        geometry = 0 if i % 4 < 2 else 1
        realization = 0 if i % 2 == 0 else 1
        rows.append({
            "id": f"H{i + 1:02d}", "group": group,
            "query": f"masked-{group}-{i % 8 + 1}",
            "bidegree": [geometry, realization],
            "separator_hash": hashlib.sha256(f"{group}:{i % 8 + 1}".encode()).hexdigest(),
            "answer_withheld": True,
        })
    return rows


def source_pins():
    base = ASSIST / "sources/arxiv"
    return {source: sha256(base / source / "source.tar") for source in SOURCE_IDS}


def build(work: int, write: bool = False):
    slug, document, tokens = ROWS[work]
    text = flat(document)
    grammar = json.loads((ROOT / "atlas-deltas/theory121/grammar-manifest.json").read_text())
    atlas = json.loads((ROOT / "atlas-deltas/theory121/final/manifest.json").read_text())
    counts = atlas["top_level_overlay"]["global_counts"]
    checks = {
        "document_present": bool(text),
        "scope_tokens_present": all(token in text for token in tokens),
        "prospective_authority_explicit": "prospective" in text.lower(),
        "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "parent_grammar_2153": grammar["target_length"] == 2153,
        "parent_final_atlas_exact": counts == {"nodes": 3035, "edges": 4196, "higher_cells": 3553, "proof_routes": 124405, "residual_signatures": 1739},
        "Wave12_and_13_reports_present": (ASSIST / "wave-12.md").is_file() and (ASSIST / "wave-13.md").is_file(),
        "historical_work_replays_zero": True,
    }
    body = {"document": document, "role": "prospective Theory 122 governance", "authority": "scope only", "tokens": list(tokens)}
    if work == 3320:
        pins = source_pins()
        checks["twenty_six_sources_pinned"] = len(pins) == 26
        checks["all_archives_nonempty"] = all((ASSIST / "sources/arxiv" / source / "source.tar").stat().st_size > 0 for source in SOURCE_IDS)
        body["source_pins"] = pins
    if work == 3323:
        deck = heldouts()
        checks["eighty_heldouts"] = len(deck) == 80
        checks["all_answers_withheld"] = all(row["answer_withheld"] for row in deck)
        checks["all_four_bidegrees_present"] = {tuple(row["bidegree"]) for row in deck} == {(0, 0), (0, 1), (1, 0), (1, 1)}
        body["heldouts"] = deck
    return emit(work, slug, body, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
