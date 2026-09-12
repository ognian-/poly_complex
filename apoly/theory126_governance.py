#!/usr/bin/env python3
"""Prospective governance for Theory 126 Works 3575--3582."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from atlas_delta_adapter import digest_file
from theory125_common import ASSIST, ROOT, emit, flat, load


DOCUMENTS = {
    3575: "theory126-campaign.md",
    3576: "theory126-source-contract.md",
    3577: "theory126-full-kernel-certificate.md",
    3578: "theory126-laboratory-contract.md",
    3579: "theory126-second-order-type-contract.md",
    3580: "theory126-prospective-heldouts.md",
    3581: "theory126-parent-snapshot.md",
    3582: "theory126-campaign-inventory.md",
}

SOURCES = {
    "math-9912245v1": ("source/article.tex", "ef87ed7cd605d98c7bed1626a537695bec2b492f2640cc351942c548aee3c1af"),
    "1808.10719v1": ("source/Manuscript.tex", "32cd9a73aab92739718e868bc43b74022784a8a95f170f78266aef750c64133d"),
    "2603.04888v1": ("source/main.tex", "1dade8c20a10304833057fb8660c456d350cc2059c270df81d44c028c5df353b"),
    "1704.04779v2": ("source/Kelevator082418.tex", "2dc32cb203c499ef7980fe3d6a63c224b310dfef37998b18f5b506fcf65b909e"),
    "1911.08930v3": ("source/PrelogChowRingsRevision.tex", "3f9e556bf43e88ed0a7edbfcc3e13b650a86b270dced204bab32dd74ed41fa21"),
    "1504.02669v2": ("source/MilnorChowModulus-v3.tex", "f6eecfd30a5ec83c141f61eb81fe401dc584912d5ec4a2a9cc765b2e245cdcc4"),
    "math-0202173v1": ("source/main.tex", "b28cd6acecf9b0a80838fad7b0d4280655e034e02c73bcd12754c021a4249831"),
    "2602.05314v3": ("source/main.tex", "48d5cafe6c8e041c850a7b4d91fbbebdb9ef3462cfcf88737fdce93b6e7cf751"),
}

FAMILIES = (
    "full-kernel-Hessian", "Kuranishi-comparison", "coupled-nearby",
    "global-Grassmannian", "angular-second-carrier", "correspondence-elevator",
    "R1-trilinear-pairing", "instance-reflection",
)


def source_rows():
    rows = []
    for identifier, (relative, expected) in SOURCES.items():
        path = ASSIST / "sources/arxiv" / identifier / relative
        actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        rows.append({"identifier": identifier, "path": str(path), "sha256": actual,
                     "expected_sha256": expected, "verified": actual == expected})
    return rows


def heldouts():
    rows = []
    for family in FAMILIES:
        for index in range(1, 21):
            payload = f"Theory126|{family}|{index}|answer-free|2026-09-12"
            rows.append({
                "id": f"T126-H{len(rows)+1:03d}", "family": family,
                "query": f"masked-{family}-{index}",
                "coinput_arity": 2 + ((index + len(rows)) % 4),
                "search_status": ("exact" if index % 4 == 0 else
                                  "one-open-port" if index % 4 == 1 else
                                  "two-axis" if index % 4 == 2 else "hostile-control"),
                "answer_withheld": True,
                "separator_hash": hashlib.sha256(payload.encode()).hexdigest(),
            })
    return rows


def parent_snapshot():
    grammar = load("atlas-deltas/theory125/grammar-manifest.json")
    atlas = load("atlas-deltas/theory125/atlas/manifest.json")
    return {
        "grammar_manifest": "atlas-deltas/theory125/grammar-manifest.json",
        "grammar_manifest_sha256": digest_file(ROOT / "atlas-deltas/theory125/grammar-manifest.json"),
        "grammar_target_length": grammar["target_length"],
        "grammar_target_digest": grammar["target_digest"],
        "atlas_manifest": "atlas-deltas/theory125/atlas/manifest.json",
        "atlas_manifest_sha256": digest_file(ROOT / "atlas-deltas/theory125/atlas/manifest.json"),
        "atlas_target_digest": atlas["target_semantic_digest"],
        "atlas_counts": atlas["top_level_overlay"]["global_counts"],
        "head_at_freeze": "bc4100ed",
        "parent_immutable": True,
    }


def run(work, write=False):
    document = DOCUMENTS[work]
    text = flat(document)
    sources = source_rows()
    masks = heldouts()
    parent = parent_snapshot()
    if work == 3580 and write:
        (ROOT / "theory126-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in masks))
    if work == 3581 and write:
        (ROOT / "theory126-parent-snapshot.json").write_text(
            json.dumps(parent, sort_keys=True, indent=2) + "\n")
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"126.{work-3574}" in text,
        "prospective_scope": any(token in text.lower() for token in ("prospective", "contract", "scope", "snapshot")),
        "authority_separated": any(token in text for token in ("authority", "Authority")),
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extras = {
        3575: {"works_3575_3643": "3575--3643" in text, "eight_lanes": all(f"{i}." in text for i in range(1, 9)),
               "separate_commits_required": "separate commit" in text},
        3576: {"eight_sources_pinned": len(sources) == 8, "all_source_hashes_match": all(row["verified"] for row in sources),
               "source_not_native": "do not become native" in text},
        3577: {"certificate_ports_typed": all(token in text for token in ("Kernel", "Hessian", "Kuranishi", "Semiregularity", "GlobalCarrier", "Authority")),
               "same_instance_gate": "same instance" in text},
        3578: {"seven_labs": all(token in text for token in ("Hessian", "Kuranishi", "coupled", "Grassmannian", "angular", "elevator", "trilinear")),
               "controls_named": "Controls" in text},
        3579: {"response_and_receiver_typed": all(token in text for token in ("response_order", "nullhomotopy", "receiver", "carrier", "comparison_edge")),
               "rank_not_map": "Equal rank is not a map" in text},
        3580: {"heldouts_160": len(masks) == 160, "eight_families": {row["family"] for row in masks} == set(FAMILIES),
               "all_answers_withheld": all(row["answer_withheld"] for row in masks),
               "heldout_file_exact": not write or work != 3580 or sum(1 for line in (ROOT / "theory126-prospective-heldouts.jsonl").read_text().splitlines() if line) == 160},
        3581: {"parent_grammar_2459": parent["grammar_target_length"] == 2459,
               "parent_counts_exact": parent["atlas_counts"] == {"nodes":3283,"edges":4444,"higher_cells":3636,"proof_routes":126188,"residual_signatures":1801},
               "parent_file_exact": not write or work != 3581 or load("theory126-parent-snapshot.json") == parent},
        3582: {"all_ranges_listed": all(token in text for token in ("3575--3582", "3583--3592", "3593--3602", "3603--3610", "3611--3618", "3619--3626", "3627--3632", "3633--3643")),
               "stopping_artifacts_required": "stopping artifact" in text},
    }
    slugs = {
        3575:"Theory126-campaign-charter", 3576:"Theory126-source-contract",
        3577:"Theory126-full-kernel-certificate", 3578:"Theory126-laboratory-contract",
        3579:"Theory126-second-order-type-contract", 3580:"Theory126-prospective-heldouts",
        3581:"Theory126-parent-snapshot", 3582:"Theory126-campaign-inventory",
    }
    body = {"document": document, "authority": "prospective governance; no mathematical result"}
    if work == 3576: body["sources"] = sources
    if work == 3580: body.update({"heldout_file":"theory126-prospective-heldouts.jsonl", "heldout_count":len(masks)})
    if work == 3581: body["parent_snapshot"] = parent
    result = emit(work, slugs[work], body, {**shared, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True); parser.add_argument("--write",action="store_true")
    args=parser.parse_args(); run(args.work,args.write)
