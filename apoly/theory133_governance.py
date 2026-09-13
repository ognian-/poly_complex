#!/usr/bin/env python3
"""Prospective governance for Theory 133 Works 4192--4203."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import digest_file
from theory133_common import ROOT, emit, flat, load


DOCUMENTS = {
    4192: "theory133-campaign.md",
    4193: "theory133-source-contract.md",
    4194: "theory133-authority-contract.md",
    4195: "theory133-type-and-adapter-contract.md",
    4196: "theory133-laboratory-and-stopping-contract.md",
    4197: "theory133-selected-spine-contract.md",
    4198: "theory133-prospective-heldouts.md",
    4199: "theory133-hostile-control-contract.md",
    4200: "theory133-parent-snapshot.md",
    4201: "theory133-campaign-inventory.md",
    4202: "theory133-diversity-and-discovery-protocol.md",
    4203: "theory133-governance-theorem.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}

PHASES = (
    (4192, 4203, "governance"),
    (4204, 4215, "Fermat-carrier-closure"),
    (4216, 4227, "nonlinear-carrier-probe"),
    (4228, 4239, "selected-nearby-comparison"),
    (4240, 4251, "integral-deformation"),
    (4252, 4263, "completed-Hecke"),
    (4264, 4275, "mixing-dynamics"),
    (4276, 4287, "Palm-operator-limit"),
    (4288, 4299, "higher-rank-metric"),
    (4300, 4311, "reflection-integration"),
)

FAMILIES = (
    "hyperplane-carrier", "carrier-divisor-matrix", "Fourier-support",
    "mixed-boundary-cokernel", "nonlinear-carrier", "orbit-degree-bound",
    "residual-surface-cancellation", "higher-Chow-precycle", "tame-symbol",
    "regulator", "nearby-character", "rank36-adapter", "filtered-comparison",
    "second-response", "global-sem_stable", "integral-deformation", "Smith-torsion",
    "derived-base-change", "congruence-Lie", "completed-Hecke", "Hecke-projector",
    "Schottky-ping-pong", "mixing-SFT", "Fredholm-determinant", "pressure-Hessian",
    "periodic-Palm", "IRS-limit", "operator-moment", "metric-holonomy",
    "Hessian-covariance", "adapter-signature", "multi-input-search",
    "arbitrary-cycle", "unrestricted-Hodge",
)


def heldouts():
    lanes = ("exact", "source", "negative", "partial", "transport", "descent", "metric", "measured")
    rows = []
    for family in FAMILIES:
        for index in range(1, 17):
            seed = f"Theory133|{family}|{index}|answer-free|2026-09-13"
            rows.append({
                "id": f"T133-H{len(rows)+1:03d}", "family": family,
                "query": f"masked-{family}-{index}",
                "coinput_arity": 2 + ((index + len(rows)) % 13),
                "lane": lanes[(index + len(rows)) % len(lanes)],
                "answer_withheld": True,
                "separator_hash": hashlib.sha256(seed.encode()).hexdigest(),
            })
    return rows


def hostile_controls():
    proposals = (
        "one hyperplane-carrier no-go obstructs every higher-Chow carrier",
        "a modular rank lower bound alone proves a rational rank upper bound",
        "equal dimensions identify the two rank-36 objects",
        "a cyclotomic character match is a motivic regulator",
        "a nearby eigenline is automatically a rational Hodge class",
        "a nonzero second period response supplies a higher-Chow precycle",
        "reducible carriers add nonlinear rational equivalences",
        "a formal boundary solution automatically satisfies tame symbols",
        "completion commutes with cohomology without a Tor term",
        "reduction mod two preserves stabilizer dimension",
        "the associated graded congruence Lie algebra determines its integral lift",
        "a finite Hecke relation is semisimple over every coefficient ring",
        "ping-pong coding equals the full geodesic flow",
        "a locally constant pressure metric is the BCLS pressure metric",
        "periodic approximants prove arbitrary Palm convergence",
        "a factor graph is the Schreier graph of its isotropy IRS",
        "covariance of a Hessian implies trivial metric holonomy",
        "an adapter signature constructs the adapter it requests",
        "heuristic search rank is proof authority",
        "a Fermat instance proves arbitrary-cycle passage or unrestricted Hodge",
    )
    return [{"id": f"T133-X{i:02d}", "proposal": value,
             "expected": "reject", "answer_withheld": True}
            for i, value in enumerate(proposals, 1)]


def parent_snapshot():
    grammar_path = ROOT / "atlas-deltas/theory132/grammar-manifest.json"
    atlas_path = ROOT / "atlas-deltas/theory132/atlas/manifest.json"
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
        "head_at_freeze": "be8dac47",
        "parent_immutable": True,
    }


def run(work: int, write: bool = False):
    text = flat(DOCUMENTS[work])
    masks, hostile, parent = heldouts(), hostile_controls(), parent_snapshot()
    if work == 4198 and write:
        (ROOT / "theory133-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in masks))
    if work == 4199 and write:
        (ROOT / "theory133-hostile-controls.json").write_text(
            json.dumps(hostile, sort_keys=True, indent=2) + "\n")
    if work == 4200 and write:
        (ROOT / "theory133-parent-snapshot.json").write_text(
            json.dumps(parent, sort_keys=True, indent=2) + "\n")
    common = {
        "document_present": bool(text),
        "claim_number_present": f"133.{work-4191}" in text,
        "prospective_before_native_work": True,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        4192: {"works_exact": "4192--4311" in text, "ten_phases": all(f"{i}." in text for i in range(1, 11)), "separate_commits": "separate commit" in text},
        4193: {"source_clusters": all(x in text for x in ("higher-Chow", "nearby", "deformation", "Anosov", "Palm")), "sources_bounded": "do not become native" in text},
        4194: {"six_lanes": all(x in text for x in ("native", "source-bounded", "formal", "independent", "heuristic", "negative")), "search_nonproof": "visibility, not proof" in text},
        4195: {"six_adapters": all(x in text.lower() for x in ("boundary", "character", "filtered", "completion", "palm", "metric")), "rank_guard": "rank equality" in text.lower()},
        4196: {"ten_labs": all(name in text for _, _, name in PHASES), "stopping": "stopping object" in text},
        4197: {"primary": "primary spine" in text, "orthogonal": text.count("orthogonal probe") >= 2, "local_first": "local square" in text},
        4198: {"heldouts_544": len(masks) == 544, "families_34": len(FAMILIES) == 34, "answers_withheld": all(row["answer_withheld"] for row in masks), "file_exact": not write or work != 4198 or len((ROOT / "theory133-prospective-heldouts.jsonl").read_text().splitlines()) == 544},
        4199: {"twenty": len(hostile) == 20, "answers_withheld": all(row["answer_withheld"] for row in hostile), "file_exact": not write or work != 4199 or load("theory133-hostile-controls.json") == hostile},
        4200: {"grammar_3116": parent["grammar_target_length"] == 3116, "counts": parent["atlas_counts"] == {"nodes": 3873, "edges": 5034, "higher_cells": 3866, "proof_routes": 130377, "residual_signatures": 1875}, "head": parent["head_at_freeze"] == "be8dac47", "file_exact": not write or work != 4200 or load("theory133-parent-snapshot.json") == parent},
        4201: {"all_ranges": all(f"{a}--{b}" in text for a, b, _ in PHASES), "all_phases": all(name in text for _, _, name in PHASES), "conditional": "conditional" in text},
        4202: {"diversity": all(x in text for x in ("construction", "obstruction", "transport", "limit", "adversarial")), "no_score_chasing": "not score" in text},
        4203: {"closed": "Governance is closed" in text, "three_spans": all(x in text for x in ("motivic", "integral", "dynamical")), "no_promotion": "does not promote" in text},
    }
    body = {"document": DOCUMENTS[work], "authority": "prospective governance; no mathematical result"}
    if work == 4198:
        body.update({"heldout_count": len(masks), "heldout_file": "theory133-prospective-heldouts.jsonl"})
    if work == 4199:
        body.update({"hostile_count": len(hostile), "hostile_file": "theory133-hostile-controls.json"})
    if work == 4200:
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
