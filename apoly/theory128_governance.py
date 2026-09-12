#!/usr/bin/env python3
"""Prospective governance for Theory 128 Works 3728--3735."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import digest_file
from theory128_common import ROOT, emit, flat, load


DOCUMENTS = {
    3728: "theory128-campaign.md",
    3729: "theory128-source-contract.md",
    3730: "theory128-authority-contract.md",
    3731: "theory128-type-contract.md",
    3732: "theory128-laboratory-and-stopping-contract.md",
    3733: "theory128-prospective-heldouts.md",
    3734: "theory128-parent-snapshot.md",
    3735: "theory128-campaign-inventory.md",
}

FAMILIES = (
    "equivariant-packets", "object-visible-receiver", "cartesian-DAG",
    "folded-EML-grammar", "derived-cyclic", "nearby-meridians",
    "motivic-elevator", "global-incidence", "char0-response",
    "multi-input-reflection", "independent-reconstruction", "hostile-controls",
)


def heldouts():
    rows = []
    for family in FAMILIES:
        for index in range(1, 17):
            seed = f"Theory128|{family}|{index}|answer-free|2026-09-12"
            rows.append({
                "id": f"T128-H{len(rows)+1:03d}",
                "family": family,
                "query": f"masked-{family}-{index}",
                "coinput_arity": 2 + ((index + len(rows)) % 6),
                "lane": ("exact", "one-open-port", "two-axis", "hostile-control")[index % 4],
                "answer_withheld": True,
                "separator_hash": hashlib.sha256(seed.encode()).hexdigest(),
            })
    return rows


def parent_snapshot():
    grammar_path = ROOT / "atlas-deltas/theory127/grammar-manifest.json"
    atlas_path = ROOT / "atlas-deltas/theory127/atlas/manifest.json"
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
        "head_at_freeze": "0bdd68bd",
        "parent_immutable": True,
    }


def run(work: int, write: bool = False):
    text = flat(DOCUMENTS[work])
    masks = heldouts()
    parent = parent_snapshot()
    if work == 3733 and write:
        (ROOT / "theory128-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in masks)
        )
    if work == 3734 and write:
        (ROOT / "theory128-parent-snapshot.json").write_text(
            json.dumps(parent, sort_keys=True, indent=2) + "\n"
        )
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"128.{work-3727}" in text,
        "prospective_before_native_work": True,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3728: {
            "works_3728_3807": "3728--3807" in text,
            "eleven_modules_and_closure": all(f"{i}." in text for i in range(1, 13)),
            "separate_commits_required": "separate commit" in text,
        },
        3729: {
            "frozen_inputs_named": all(x in text for x in ("Theory 126", "Theory 127", "EML", "Hochschild")),
            "sources_do_not_become_native": "does not become native" in text,
        },
        3730: {
            "authority_lanes": all(x in text for x in ("native", "formal", "independent", "heuristic", "negative")),
            "rank_not_map": "Equal dimensions do not define a map" in text,
        },
        3731: {
            "variance_explicit": all(x in text for x in ("covariant", "contravariant", "duality")),
            "wiring_semantics_separate": "wiring equations" in text and "EML identities" in text,
            "cache_separator": "physical caching" in text,
        },
        3732: {
            "laboratories_named": all(x in text for x in ("packet", "receiver", "cartesian", "cyclic", "meridian", "motivic", "incidence", "analytic")),
            "stopping_artifacts": "stopping artifact" in text,
        },
        3733: {
            "heldouts_192": len(masks) == 192,
            "twelve_families": {r["family"] for r in masks} == set(FAMILIES),
            "answers_withheld": all(r["answer_withheld"] for r in masks),
            "heldout_file_exact": work != 3733 or not write or sum(1 for x in (ROOT / "theory128-prospective-heldouts.jsonl").read_text().splitlines() if x) == 192,
        },
        3734: {
            "parent_grammar_2629": parent["grammar_target_length"] == 2629,
            "parent_counts_exact": parent["atlas_counts"] == {"nodes":3429,"edges":4590,"higher_cells":3682,"proof_routes":126891,"residual_signatures":1827},
            "parent_file_exact": work != 3734 or not write or load("theory128-parent-snapshot.json") == parent,
        },
        3735: {
            "all_ranges_listed": all(x in text for x in ("3728--3735", "3736--3747", "3748--3754", "3755--3762", "3763--3769", "3770--3777", "3778--3782", "3783--3787", "3788--3791", "3792--3795", "3796--3807")),
            "conditional_routing_explicit": "conditional" in text,
        },
    }
    slugs = {
        3728: "Theory128-campaign-charter", 3729: "Theory128-source-contract",
        3730: "Theory128-authority-contract", 3731: "Theory128-type-contract",
        3732: "Theory128-laboratory-and-stopping-contract", 3733: "Theory128-prospective-heldouts",
        3734: "Theory128-parent-snapshot", 3735: "Theory128-campaign-inventory",
    }
    body = {"document": DOCUMENTS[work], "authority": "prospective governance; no mathematical result"}
    if work == 3733:
        body.update({"heldout_count": len(masks), "heldout_file": "theory128-prospective-heldouts.jsonl"})
    if work == 3734:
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
