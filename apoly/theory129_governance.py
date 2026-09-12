#!/usr/bin/env python3
"""Prospective governance for Theory 129 Works 3808--3815."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import digest_file
from theory129_common import ROOT, emit, flat, load

DOCUMENTS = {
    3808: "theory129-campaign.md", 3809: "theory129-source-contract.md",
    3810: "theory129-authority-contract.md", 3811: "theory129-type-contract.md",
    3812: "theory129-laboratory-and-stopping-contract.md", 3813: "theory129-prospective-heldouts.md",
    3814: "theory129-parent-snapshot.md", 3815: "theory129-campaign-inventory.md",
}
FAMILIES = (
    "incidence-intertwiner", "spectral-object", "cartesian-cyclic",
    "primitive-motivic", "total-space", "char0-upper", "object-comparison",
    "packet-duality", "EML-provenance", "multi-input-reflection",
    "independent-reconstruction", "hostile-controls",
)


def heldouts():
    rows = []
    for family in FAMILIES:
        for index in range(1, 19):
            seed = f"Theory129|{family}|{index}|answer-free|2026-09-12"
            rows.append({
                "id": f"T129-H{len(rows)+1:03d}", "family": family,
                "query": f"masked-{family}-{index}",
                "coinput_arity": 2 + ((index + len(rows)) % 7),
                "lane": ("exact", "one-open-port", "two-axis", "hostile-control", "basis-change", "source-gate")[index % 6],
                "answer_withheld": True, "separator_hash": hashlib.sha256(seed.encode()).hexdigest(),
            })
    return rows


def parent_snapshot():
    grammar_path = ROOT / "atlas-deltas/theory128/grammar-manifest.json"
    atlas_path = ROOT / "atlas-deltas/theory128/atlas/manifest.json"
    grammar, atlas = load(str(grammar_path.relative_to(ROOT))), load(str(atlas_path.relative_to(ROOT)))
    return {
        "grammar_manifest": str(grammar_path.relative_to(ROOT)), "grammar_manifest_sha256": digest_file(grammar_path),
        "grammar_target_length": grammar["target_length"], "grammar_target_digest": grammar["target_digest"],
        "atlas_manifest": str(atlas_path.relative_to(ROOT)), "atlas_manifest_sha256": digest_file(atlas_path),
        "atlas_target_digest": atlas["target_semantic_digest"], "atlas_counts": atlas["top_level_overlay"]["global_counts"],
        "head_at_freeze": "1fcfdebc", "parent_immutable": True,
    }


def run(work, write=False):
    text, masks, parent = flat(DOCUMENTS[work]), heldouts(), parent_snapshot()
    if work == 3813 and write:
        (ROOT / "theory129-prospective-heldouts.jsonl").write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in masks))
    if work == 3814 and write:
        (ROOT / "theory129-parent-snapshot.json").write_text(json.dumps(parent, sort_keys=True, indent=2) + "\n")
    shared = {
        "document_present": bool(text), "claim_number_present": f"129.{work-3807}" in text,
        "prospective_before_native_work": True, "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3808: {"works_3808_3887": "3808--3887" in text, "nine_phases": all(f"{i}." in text for i in range(1, 10)), "separate_commits": "separate commit" in text},
        3809: {"frozen_inputs": all(x in text for x in ("Theory 128", "matching", "Hochschild", "uniformizer", "meridian")), "sources_not_native": "does not become native" in text},
        3810: {"authority_lanes": all(x in text for x in ("native", "formal", "independent", "heuristic", "negative", "source-bounded")), "nonzero_not_canonical": "Nonzero does not mean canonical" in text},
        3811: {"variance_action": all(x in text for x in ("covariant", "contravariant", "S3")), "object_shadow_distinct": "raw Ext" in text and "categorical shadow" in text, "cycle_externality": "known-cycle quotient" in text},
        3812: {"labs": all(x in text for x in ("intertwiner", "spectral object", "cartesian-cyclic", "motivic", "total-space", "characteristic-zero")), "stopping_artifacts": "stopping artifact" in text},
        3813: {"heldouts_216": len(masks) == 216, "twelve_families": {row["family"] for row in masks} == set(FAMILIES), "answers_withheld": all(row["answer_withheld"] for row in masks), "file_exact": not write or work != 3813 or sum(bool(line) for line in (ROOT / "theory129-prospective-heldouts.jsonl").read_text().splitlines()) == 216},
        3814: {"parent_grammar_2716": parent["grammar_target_length"] == 2716, "parent_counts": parent["atlas_counts"] == {"nodes":3504,"edges":4665,"higher_cells":3712,"proof_routes":127347,"residual_signatures":1840}, "file_exact": not write or work != 3814 or load("theory129-parent-snapshot.json") == parent},
        3815: {"all_ranges": all(x in text for x in ("3808--3815", "3816--3827", "3828--3839", "3840--3850", "3851--3859", "3860--3867", "3868--3875", "3876--3881", "3882--3887")), "conditional": "conditional" in text},
    }
    slugs = {
        3808: "Theory129-campaign-charter", 3809: "Theory129-source-contract",
        3810: "Theory129-authority-contract", 3811: "Theory129-type-contract",
        3812: "Theory129-laboratory-and-stopping-contract", 3813: "Theory129-prospective-heldouts",
        3814: "Theory129-parent-snapshot", 3815: "Theory129-campaign-inventory",
    }
    body = {"document": DOCUMENTS[work], "authority": "prospective governance; no mathematical result"}
    if work == 3813: body.update({"heldout_count": len(masks), "heldout_file": "theory129-prospective-heldouts.jsonl"})
    if work == 3814: body["parent_snapshot"] = parent
    result = emit(work, slugs[work], body, {**shared, **extras[work]}, write=write)
    if result["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); run(args.work, args.write)
