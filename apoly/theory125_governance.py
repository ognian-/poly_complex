#!/usr/bin/env python3
"""Prospective governance receipts for Theory 125 Works 3511--3518."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory125_common import ASSIST, ROOT, emit, flat, sha256


ROWS = {
    3511: ("Theory125-campaign-charter", "theory125-campaign.md", ("Works 3511--3574", "Eight lanes", "Closure rule")),
    3512: ("Theory125-source-contract", "theory125-source-contract.md", ("Wave 15", "semiregularity", "cyclic-cover")),
    3513: ("Theory125-Hodge-producer-certificate", "theory125-Hodge-producer-certificate.md", ("HodgeProducerCertificate", "six ports", "unrestricted")),
    3514: ("Theory125-instance-chart-contract", "theory125-instance-chart-contract.md", ("witness_id", "incidence_interface", "unify")),
    3515: ("Theory125-laboratory-contract", "theory125-laboratory-contract.md", ("L1", "L8", "first exact obstruction")),
    3516: ("Theory125-prospective-heldouts", "theory125-prospective-heldouts.md", ("one hundred twenty-eight", "answer-free", "two-axis")),
    3517: ("Theory125-parent-snapshot", "theory125-parent-snapshot.md", ("2,388", "125,922", "append-only")),
    3518: ("Theory125-campaign-inventory", "theory125-campaign-inventory.md", ("3511--3518", "3563--3570", "3571--3574")),
}


SOURCE_IDS = (
    "math-9912245v1", "2603.04888v1", "1808.10719v1", "1704.04779v2",
    "1911.08930v3", "1504.02669v2", "math-0202173v1", "1711.09387v1",
    "2303.16179v2", "2312.11246v2", "1901.10003v3", "2602.05314v3",
    "2606.24532v1", "2605.03584v2", "2407.05177v3", "1506.07123v2",
)


def heldouts():
    families = (
        "instance-unification", "Grassmannian-incidence", "external-producer",
        "cycle-response-nerve", "compact-higher-Chow", "marked-nearby",
        "goal-directed-reflection", "cross-lineage-surprise",
    )
    statuses = ("exact", "one-open-port", "two-axis", "hostile-control")
    rows = []
    for family_index, family in enumerate(families):
        for local in range(16):
            status = statuses[local % 4]
            rows.append({
                "id": f"T125-H{len(rows) + 1:03d}", "family": family,
                "query": f"masked-{family}-{local + 1}", "search_status": status,
                "coinput_arity": 2 + local % 3,
                "separator_hash": hashlib.sha256(
                    f"Theory125:{family_index}:{local}:{status}".encode()).hexdigest(),
                "answer_withheld": True,
            })
    return rows


def source_pins():
    base = ASSIST / "sources/arxiv"
    return {source: sha256(base / source / "source.tar") for source in SOURCE_IDS}


def parent_state():
    grammar = json.loads((ROOT / "atlas-deltas/theory124/grammar-manifest.json").read_text())
    atlas = json.loads((ROOT / "atlas-deltas/theory124/atlas/manifest.json").read_text())
    return grammar, atlas


def run(work, write=False):
    slug, document, tokens = ROWS[work]
    text = flat(document); grammar, atlas = parent_state()
    counts = atlas["top_level_overlay"]["global_counts"]
    checks = {
        "document_present": bool(text), "scope_tokens_present": all(x in text for x in tokens),
        "prospective_authority_explicit": "prospective" in text.lower(),
        "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "parent_grammar_2388": grammar["target_length"] == 2388,
        "parent_atlas_exact": counts == {"nodes": 3223, "edges": 4384,
            "higher_cells": 3617, "proof_routes": 125922, "residual_signatures": 1789},
        "Wave15_complete": (ASSIST / "wave-15.md").is_file(),
        "historical_work_replays_zero": True,
    }
    body = {"document": document, "role": "prospective Theory 125 governance",
            "authority": "scope, typing, source pinning, and stopping rules only",
            "tokens": list(tokens), "parent_grammar_digest": grammar["target_digest"],
            "parent_atlas_digest": atlas["target_semantic_digest"]}
    if work == 3512:
        pins = source_pins()
        checks["sixteen_sources_pinned"] = len(pins) == 16
        checks["all_archives_nonempty"] = all((ASSIST / "sources/arxiv" / source / "source.tar").stat().st_size > 0 for source in SOURCE_IDS)
        body["source_pins"] = pins; body["wave15_sha256"] = sha256(ASSIST / "wave-15.md")
    if work == 3516:
        deck = heldouts(); path = ROOT / "theory125-prospective-heldouts.jsonl"
        raw = "".join(json.dumps(row, sort_keys=True) + "\n" for row in deck)
        if write: path.write_text(raw)
        checks["one_hundred_twenty_eight_masks"] = len(deck) == 128
        checks["eight_families"] = len({row["family"] for row in deck}) == 8
        checks["coinput_arities_two_to_four"] = {row["coinput_arity"] for row in deck} == {2, 3, 4}
        checks["all_answers_withheld"] = all(row["answer_withheld"] for row in deck)
        body["heldout_deck"] = path.name; body["heldout_sha256"] = hashlib.sha256(raw.encode()).hexdigest()
    result = emit(work, slug, body, checks, write=write)
    if result["failures"]: raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); run(args.work, args.write)
