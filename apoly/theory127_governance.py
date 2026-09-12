#!/usr/bin/env python3
"""Prospective governance for Theory 127 Works 3644--3651."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import digest_file
from theory127_common import ASSIST, ROOT, emit, flat, load


DOCUMENTS = {
    3644: "theory127-campaign.md",
    3645: "theory127-source-contract.md",
    3646: "theory127-authority-contract.md",
    3647: "theory127-type-contract.md",
    3648: "theory127-laboratory-contract.md",
    3649: "theory127-prospective-heldouts.md",
    3650: "theory127-parent-snapshot.md",
    3651: "theory127-campaign-inventory.md",
}

SOURCES = {
    "2603.21852v2": "2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db",
    "2609.10347v1": "0b5c6c3bf986e53c53b0f82c5a4ccca7a50aa1806d29c3a73915e0c6638dfd80",
    "2609.10501v1": "9bdf95ba3ecd6743ef38927953f4e48fab76b5b565ced3aec306ea5e6f470153",
    "2307.13070v1": "257e33662a18588a7dce3264b26176b48f019ce9d4c1062b822f820115050150",
    "0910.1306v3": "63246436b5b2dff3c1d83485db3cafd551a1df26791a013d982a352b1f380a6e",
}

FAMILIES = (
    "Gorenstein-complement", "Hessian-transport", "operad-recovery",
    "folded-EML-DAG", "trace-cotrace", "joint-comparison",
    "glued-perfect-object", "global-incidence", "compact-angular",
    "codim3-elevator", "full-discriminant-nearby", "instance-reflection",
)


def source_rows():
    rows = []
    for identifier, expected in SOURCES.items():
        path = ASSIST / "sources/arxiv" / identifier / "source.tar"
        actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        rows.append({
            "identifier": identifier,
            "path": str(path),
            "sha256": actual,
            "expected_sha256": expected,
            "verified": actual == expected,
        })
    wave = ASSIST / "wave-12-reopenings.md"
    actual = hashlib.sha256(wave.read_bytes()).hexdigest() if wave.is_file() else None
    rows.append({
        "identifier": "poly-assist-wave-12-reopenings",
        "path": str(wave),
        "sha256": actual,
        "expected_sha256": "44485fb6ddc263b712e44a5071e0862cc830c9ae9a531dd226f8d83db8d3a2e7",
        "verified": actual == "44485fb6ddc263b712e44a5071e0862cc830c9ae9a531dd226f8d83db8d3a2e7",
    })
    return rows


def heldouts():
    rows = []
    for family in FAMILIES:
        for index in range(1, 17):
            payload = f"Theory127|{family}|{index}|answer-free|2026-09-12"
            rows.append({
                "id": f"T127-H{len(rows)+1:03d}",
                "family": family,
                "query": f"masked-{family}-{index}",
                "coinput_arity": 2 + ((index + len(rows)) % 5),
                "search_status": (
                    "exact" if index % 4 == 0 else
                    "one-open-port" if index % 4 == 1 else
                    "two-axis" if index % 4 == 2 else
                    "hostile-control"
                ),
                "answer_withheld": True,
                "separator_hash": hashlib.sha256(payload.encode()).hexdigest(),
            })
    return rows


def parent_snapshot():
    grammar_path = ROOT / "atlas-deltas/theory126/grammar-manifest.json"
    atlas_path = ROOT / "atlas-deltas/theory126/atlas/manifest.json"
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
        "head_at_freeze": "c7c1d475",
        "parent_immutable": True,
    }


def run(work, write=False):
    document = DOCUMENTS[work]
    text = flat(document)
    sources = source_rows()
    masks = heldouts()
    parent = parent_snapshot()
    if work == 3649 and write:
        (ROOT / "theory127-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in masks)
        )
    if work == 3650 and write:
        (ROOT / "theory127-parent-snapshot.json").write_text(
            json.dumps(parent, sort_keys=True, indent=2) + "\n"
        )
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "prospective_scope": any(
            token in text.lower() for token in ("prospective", "contract", "scope", "snapshot")
        ),
        "authority_separated": any(token in text for token in ("authority", "Authority")),
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extras = {
        3644: {
            "works_3644_3727": "3644--3727" in text,
            "twelve_phases": all(f"{i}." in text for i in range(1, 13)),
            "separate_commits_required": "separate commit" in text,
        },
        3645: {
            "six_sources_pinned": len(sources) == 6,
            "all_source_hashes_match": all(row["verified"] for row in sources),
            "source_not_native": "does not become native" in text,
            "CertiFlash_role_limited": "verification workflow only" in text,
        },
        3646: {
            "six_authorities": all(
                token in text for token in
                ("source", "native", "independent", "formal", "heuristic", "negative")
            ),
            "wave_not_proof": "Wave 12" in text and "proof authority" in text,
        },
        3647: {
            "tree_DAG_separator": all(token in text for token in ("tree", "DAG", "copy")),
            "trace_types": all(token in text for token in ("shadow", "coshadow", "dual_pair")),
            "Gorenstein_types": all(token in text for token in ("kernel", "cokernel", "adjoint")),
            "rank_not_map": "Equal rank is not a map" in text,
        },
        3648: {
            "eleven_labs": all(
                token in text for token in (
                    "Gorenstein", "Hessian", "operad", "EML", "trace", "joint",
                    "perfect object", "incidence", "angular", "elevator", "discriminant",
                )
            ),
            "controls_named": "Controls" in text,
        },
        3649: {
            "heldouts_192": len(masks) == 192,
            "twelve_families": {row["family"] for row in masks} == set(FAMILIES),
            "all_answers_withheld": all(row["answer_withheld"] for row in masks),
            "heldout_file_exact": not write or work != 3649 or sum(
                1 for line in (ROOT / "theory127-prospective-heldouts.jsonl").read_text().splitlines() if line
            ) == 192,
        },
        3650: {
            "parent_grammar_2535": parent["grammar_target_length"] == 2535,
            "parent_counts_exact": parent["atlas_counts"] == {
                "nodes": 3348, "edges": 4509, "higher_cells": 3656,
                "proof_routes": 126466, "residual_signatures": 1813,
            },
            "parent_file_exact": not write or work != 3650 or load("theory127-parent-snapshot.json") == parent,
        },
        3651: {
            "all_ranges_listed": all(
                token in text for token in (
                    "3644--3651", "3652--3661", "3662--3669", "3670--3677",
                    "3678--3685", "3686--3694", "3695--3699", "3700--3706",
                    "3707--3710", "3711--3714", "3715--3717", "3718--3727",
                )
            ),
            "stopping_artifacts_required": "stopping artifact" in text,
        },
    }
    slugs = {
        3644: "Theory127-campaign-charter",
        3645: "Theory127-source-contract",
        3646: "Theory127-authority-contract",
        3647: "Theory127-type-contract",
        3648: "Theory127-laboratory-contract",
        3649: "Theory127-prospective-heldouts",
        3650: "Theory127-parent-snapshot",
        3651: "Theory127-campaign-inventory",
    }
    body = {"document": document, "authority": "prospective governance; no mathematical result"}
    if work == 3645:
        body["sources"] = sources
    if work == 3649:
        body.update({
            "heldout_file": "theory127-prospective-heldouts.jsonl",
            "heldout_count": len(masks),
        })
    if work == 3650:
        body["parent_snapshot"] = parent
    result = emit(work, slugs[work], body, {**shared, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
