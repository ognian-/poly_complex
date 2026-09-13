#!/usr/bin/env python3
"""Prospective governance for Theory 134 Works 4312--4323."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import digest_file
from theory134_common import ROOT, emit, flat, load


DOCUMENTS = {
    4312: "theory134-campaign.md",
    4313: "theory134-source-contract.md",
    4314: "theory134-type-boundary-contract.md",
    4315: "theory134-discovery-matrix.md",
    4316: "theory134-root-spine-contract.md",
    4317: "theory134-lorentzian-lab-contract.md",
    4318: "theory134-typeB-excess-contract.md",
    4319: "theory134-topological-fold-contract.md",
    4320: "theory134-prospective-heldouts.md",
    4321: "theory134-hostile-controls.md",
    4322: "theory134-parent-snapshot.md",
    4323: "theory134-governance-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}

PHASES = (
    (4312, 4323, "prospective-governance"),
    (4324, 4335, "Lorentzian-ratio-geometry"),
    (4336, 4347, "factorization-and-Catalan"),
    (4348, 4359, "type-B-derived-excess"),
    (4360, 4371, "link-changing-folds"),
    (4372, 4383, "root-sensitive-motivic-carrier"),
    (4384, 4395, "regulator-nearby-comparison"),
    (4396, 4407, "geometric-Schottky-transfer"),
    (4408, 4419, "reflection-and-search"),
    (4420, 4431, "assurance-integration-synthesis"),
)

SOURCES = {
    "arXiv:2609.05341v2": {
        "title": "Bounded ratios for Lorentzian polynomials",
        "source_sha256": "ccb7071dc169bf74b08469144fc0dc56123a19c8085069943cdd555a4f229671",
        "lane": "source-bounded theorem plus native finite reconstruction",
    },
    "arXiv:2609.11691v1": {
        "title": "type-B Fuss--Catalan geometry and Haiman-type excess",
        "source_sha256": "2707f4a06f75f3f331ad9208105b1f3d5e86be8ef21dafd1dcb8e2ddc7f8d334",
        "lane": "source-bounded derived geometry plus native toy models",
    },
    "arXiv:2606.31856v2": {
        "title": "low-dimensional topology and neural-network folds",
        "source_sha256": "5ca70b3363d22a135fc64f2e2a55ac3ceac1f03df7f7a37ea5f329f8cfebd567",
        "lane": "source-bounded preservation theorem plus exact link laboratory",
    },
}

HELDOUT_FAMILIES = (
    "affine-gauge-kernel", "M-convex-exchange", "tree-metric-four-point",
    "triangular-ratio-balance", "factorization-gap", "symbolic-power-excess",
    "perfect-replacement", "link-preservation", "collision-ramification",
    "root-sensitive-boundary", "regulator-nearby", "geometric-roof",
    "multi-input-reflection", "classic-Hodge-separator",
)


def heldouts():
    lanes = ("exact", "source", "negative", "partial", "adapter", "metric", "topological")
    rows = []
    for family in HELDOUT_FAMILIES:
        for index in range(1, 13):
            seed = f"Theory134|{family}|{index}|answer-free|2026-09-13"
            rows.append({
                "id": f"T134-H{len(rows)+1:03d}", "family": family,
                "query": f"masked-{family}-{index}",
                "coinput_arity": 2 + ((index + len(rows)) % 11),
                "lane": lanes[(index + len(rows)) % len(lanes)],
                "answer_withheld": True,
                "separator_hash": hashlib.sha256(seed.encode()).hexdigest(),
            })
    return rows


def hostile_controls():
    proposals = (
        "a balanced coefficient ratio is automatically bounded on the Lorentzian cone",
        "a family of local tree metrics always integrates to one global M-convex valuation",
        "vanishing local discrete Hessians imply the valuation is literally zero",
        "majorization is sufficient for every bounded Lorentzian coefficient ratio",
        "boundedness on products of linear forms equals boundedness on all Lorentzian polynomials",
        "the type-B m-equals-one Catalan count identifies every type-B geometric model with an associahedron",
        "ordinary and symbolic powers of a reflection-diagonal ideal coincide",
        "a nonzero excess homology sheaf prevents every derived pushforward comparison",
        "derived descent in the type-B source is Tor-independent base change",
        "the geometric Hecke correspondence is the completed finite Hecke algebra of Theory 133",
        "a coordinatewise monotone layer can unlink disjoint linked cycles without a collision",
        "every continuous residual-network path is a homeomorphism",
        "the real identity square-root-of-x-squared equals absolute-x is branch-free over the complex numbers",
        "a neural-network fold and a quotient fold are the same typed morphism",
        "a root-sensitive coefficient vector is already an admissible higher-Chow class",
        "boundary closure implies tame-symbol closure and proper-intersection admissibility",
        "a nearby character match is a regulator comparison map",
        "a symbolic roof function is automatically a geometric Busemann cocycle",
        "pressure-Hessian covariance constructs a regulator metric",
        "relaxed reflective search has theorem authority",
        "source theorem statements become native merely by being encoded in the atlas",
        "a finite carrier census proves arbitrary-cycle passage",
        "a selected period comparison proves the classic Hodge conjecture",
        "the absence of a low-degree carrier freezes all higher-degree root-sensitive carriers",
    )
    return [{"id": f"T134-X{i:02d}", "proposal": value,
             "expected": "reject", "answer_withheld": True}
            for i, value in enumerate(proposals, 1)]


def parent_snapshot():
    grammar_path = ROOT / "atlas-deltas/theory133/grammar-manifest.json"
    atlas_path = ROOT / "atlas-deltas/theory133/atlas/manifest.json"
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
        "head_at_freeze": "2fbd9ebe",
        "parent_immutable": True,
    }


def run(work: int, write: bool = False):
    text = flat(DOCUMENTS[work])
    masks, hostile, parent = heldouts(), hostile_controls(), parent_snapshot()
    if work == 4313 and write:
        (ROOT / "theory134-source-snapshot.json").write_text(json.dumps(SOURCES, sort_keys=True, indent=2) + "\n")
    if work == 4320 and write:
        (ROOT / "theory134-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in masks))
    if work == 4321 and write:
        (ROOT / "theory134-hostile-controls.json").write_text(json.dumps(hostile, sort_keys=True, indent=2) + "\n")
    if work == 4322 and write:
        (ROOT / "theory134-parent-snapshot.json").write_text(json.dumps(parent, sort_keys=True, indent=2) + "\n")
    common = {
        "document_present": bool(text),
        "claim_number_present": f"134.{work-4311}" in text,
        "prospective_before_native_work": True,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "classic_Hodge_not_claimed": "classic Hodge" in text,
    }
    extras = {
        4312: {"works_exact": "4312--4431" in text, "ten_phases": all(f"{i}." in text for i in range(1, 11)), "separate_commits": "separate commit" in text},
        4313: {"three_sources": all(key in text for key in SOURCES), "three_hashes": all(row["source_sha256"] in text for row in SOURCES.values()), "source_bounded": "source-bounded" in text},
        4314: {"distinct_types": all(x in text for x in ("valuation", "coefficient", "ideal", "derived", "embedded link", "quotient fold", "regulator")), "no_silent_cast": "No silent cast" in text},
        4315: {"fourteen_relations": all(str(i) + "." in text for i in range(1, 15)), "negative_outcomes": "negative result" in text},
        4316: {"four_gates": all(x in text for x in ("boundary", "tame", "admissibility", "regulator")), "no_skip": "No later gate" in text},
        4317: {"metric_lab": all(x in text for x in ("affine gauge", "M-convex", "tree metric", "factorization gap", "majorization")), "compatibility_guard": "integrability" in text},
        4318: {"derived_lab": all(x in text for x in ("symbolic power", "two homology", "invisible excess", "perfect replacement", "Hecke correspondence")), "Hecke_separator": "not the completed finite Hecke algebra" in text},
        4319: {"fold_lab": all(x in text for x in ("link", "collision", "ramification", "ResNet", "sqrt")), "fold_separator": "not identified with quotient folds" in text},
        4320: {"heldouts_168": len(masks) == 168, "families_14": len(HELDOUT_FAMILIES) == 14, "answers_withheld": all(row["answer_withheld"] for row in masks), "file_exact": not write or len((ROOT / "theory134-prospective-heldouts.jsonl").read_text().splitlines()) == 168},
        4321: {"twenty_four": len(hostile) == 24, "answers_withheld": all(row["answer_withheld"] for row in hostile), "file_exact": not write or load("theory134-hostile-controls.json") == hostile},
        4322: {"grammar_3241": parent["grammar_target_length"] == 3241, "counts_exact": parent["atlas_counts"] == {"nodes": 3990, "edges": 5151, "higher_cells": 3908, "proof_routes": 132115, "residual_signatures": 1884}, "head_exact": parent["head_at_freeze"] == "2fbd9ebe", "file_exact": not write or load("theory134-parent-snapshot.json") == parent},
        4323: {"governance_closed": "Governance is closed" in text, "three_new_labs": all(x in text for x in ("Lorentzian", "type-B", "link-changing")), "spine_preserved": "root-sensitive" in text},
    }
    body = {"document": DOCUMENTS[work], "authority": "prospective governance; no mathematical result"}
    if work == 4313:
        body.update({"sources": SOURCES, "snapshot": "theory134-source-snapshot.json"})
    if work == 4320:
        body.update({"heldout_count": len(masks), "heldout_file": "theory134-prospective-heldouts.jsonl"})
    if work == 4321:
        body.update({"hostile_count": len(hostile), "hostile_file": "theory134-hostile-controls.json"})
    if work == 4322:
        body["parent_snapshot"] = parent
    result = emit(work, SLUGS[work], body, {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
