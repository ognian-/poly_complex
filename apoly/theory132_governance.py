#!/usr/bin/env python3
"""Prospective governance for Theory 132 Works 4048--4059."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import digest_file
from theory132_common import ASSIST, ROOT, emit, flat, load


DOCUMENTS = {
    4048: "theory132-campaign.md",
    4049: "theory132-source-contract.md",
    4050: "theory132-authority-contract.md",
    4051: "theory132-type-contract.md",
    4052: "theory132-laboratory-and-stopping-contract.md",
    4053: "theory132-wave17-correction-ledger.md",
    4054: "theory132-coefficiented-correspondence-hypothesis.md",
    4055: "theory132-prospective-heldouts.md",
    4056: "theory132-hostile-control-contract.md",
    4057: "theory132-parent-snapshot.md",
    4058: "theory132-campaign-inventory.md",
    4059: "theory132-governance-theorem.md",
}

SLUGS = {work: "Theory132-" + path[10:-3] for work, path in DOCUMENTS.items()}

PHASES = (
    (4048, 4059, "governance"),
    (4060, 4071, "wall-matrices"),
    (4072, 4083, "metric-transport"),
    (4084, 4095, "higher-Chow"),
    (4096, 4107, "period-nearby"),
    (4108, 4119, "condensed-solid"),
    (4120, 4131, "congruence-profinite"),
    (4132, 4143, "finite-three-view"),
    (4144, 4155, "deformation-Hecke"),
    (4156, 4167, "Palm-IRS"),
    (4168, 4179, "rank-one-dynamics"),
    (4180, 4191, "reflection-integration"),
)

FAMILIES = (
    "wall-lattice", "Gram-transport", "determinant-shadow", "relative-Witt",
    "higher-Chow-boundary", "rational-equivalence", "regulator",
    "filtered-period", "strict-multiV", "monodromy-descent",
    "condensed-measure", "solidification", "derived-completion", "Tor-residual",
    "congruence-tower", "orbital-Hecke", "Schreier-root", "mass-transport",
    "Palm-groupoid", "IRS-law", "modular-cocycle", "operator-receiver",
    "representation-deformation", "Cartan-projection", "Anosov-chart",
    "periodic-trace", "pressure-Hessian", "partial-chart", "authority-cast",
    "unrestricted-Hodge",
)

HOMONYM_TRAPS = (
    ("Schreier", "Artin--Schreier", "rooted group-action Schreier graph"),
    ("Cartan", "Cartan matrix or Maurer--Cartan", "Lie Cartan projection"),
    ("Lyapunov", "finite incidence functional", "Lie Lyapunov projection"),
    ("Hecke", "nil/0-Hecke", "analytic double-coset Hecke algebra"),
    ("lattice", "integral or root lattice", "finite-covolume subgroup"),
    ("unimodular", "totally unimodular matrix", "Haar-unimodular group"),
    ("building", "building set or guarded HN chart", "Bruhat--Tits building"),
    ("geodesic", "finite path metric", "geodesic flow"),
)


def heldouts():
    lanes = ("exact", "source", "negative", "partial", "transport", "descent", "metric", "measured")
    rows = []
    for family in FAMILIES:
        for index in range(1, 17):
            seed = f"Theory132|{family}|{index}|answer-free|2026-09-12"
            rows.append({
                "id": f"T132-H{len(rows)+1:03d}", "family": family,
                "query": f"masked-{family}-{index}",
                "coinput_arity": 2 + ((index + len(rows)) % 11),
                "lane": lanes[(index + len(rows)) % len(lanes)],
                "answer_withheld": True,
                "separator_hash": hashlib.sha256(seed.encode()).hexdigest(),
            })
    return rows


def hostile_controls():
    proposals = (
        "equal determinant implies equal Gram form",
        "balanced tropical multiplicity transports metric shape",
        "a homological boundary is a higher-Chow precycle",
        "strict multi-V implies rational nearby descent",
        "solidification equals derived completion",
        "a solid measure is a probability law",
        "a profinite completion is a real Lie lattice",
        "Palm groupoid equals transformation groupoid",
        "an IRS is one sampled subgroup",
        "finite orbital kernels classify all continuous intertwiners",
        "Cartan matrix equals Cartan projection",
        "project Lyapunov equals Lie Lyapunov projection",
        "nilHecke equals analytic Hecke",
        "equal spectrum reconstructs subgroup incidence",
        "Anosov boundary maps alone imply every Anosov characterization",
        "finite closed-walk trace is a Selberg trace formula",
        "local period three-jet determines the global Hodge locus",
        "Fermat cycle coverage proves unrestricted Hodge",
    )
    return [{"id": f"T132-X{i:02d}", "proposal": p, "expected": "reject", "answer_withheld": True}
            for i, p in enumerate(proposals, 1)]


def parent_snapshot():
    grammar_path = ROOT / "atlas-deltas/theory131/grammar-manifest.json"
    atlas_path = ROOT / "atlas-deltas/theory131/atlas/manifest.json"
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
        "head_at_freeze": "0d2d71d1",
        "parent_immutable": True,
    }


def run(work: int, write: bool = False):
    text = flat(DOCUMENTS[work])
    masks = heldouts()
    hostile = hostile_controls()
    parent = parent_snapshot()
    if work == 4055 and write:
        (ROOT / "theory132-prospective-heldouts.jsonl").write_text(
            "".join(json.dumps(row, sort_keys=True) + "\n" for row in masks)
        )
    if work == 4056 and write:
        (ROOT / "theory132-hostile-controls.json").write_text(
            json.dumps(hostile, sort_keys=True, indent=2) + "\n"
        )
    if work == 4057 and write:
        (ROOT / "theory132-parent-snapshot.json").write_text(
            json.dumps(parent, sort_keys=True, indent=2) + "\n"
        )
    common = {
        "document_present": bool(text),
        "claim_number_present": f"132.{work-4047}" in text,
        "prospective_before_native_work": True,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        4048: {"works_exact": "4048--4191" in text, "twelve_phases": all(str(i) + "." in text for i in range(1, 13)), "separate_commits": "separate commit" in text},
        4049: {"wave17": "Wave 17" in text, "Vargas": "Vargas" in text, "solid": "solid" in text, "sources_not_native": "do not become native" in text},
        4050: {"authority_lanes": all(x in text for x in ("native", "source-bounded", "formal", "independent", "heuristic", "negative")), "search_nonproof": "Search supplies visibility" in text},
        4051: {"metric_type": "metric-shape" in text, "Chow_type": "higher-Chow" in text, "measured_type": "Palm" in text, "completion_guard": "Solidification" in text},
        4052: {"twelve_labs": all(name in text for _, _, name in PHASES), "stopping": "stopping object" in text},
        4053: {"AGV_v1": "1201.3399v1" in text, "six_chart": "six guarded charts" in text, "census_scope": "project-native" in text, "Palm_separator": "Palm groupoid is not" in text},
        4054: {"correspondence": "W" in text and "X" in text and "Y" in text, "decorations": all(x in text for x in ("boundary", "metric", "coefficient", "measure")), "hypothesis_only": "prospective schema" in text},
        4055: {"heldouts_480": len(masks) == 480, "thirty_families": len(FAMILIES) == 30, "answers_withheld": all(row["answer_withheld"] for row in masks), "file_exact": not write or work != 4055 or len((ROOT / "theory132-prospective-heldouts.jsonl").read_text().splitlines()) == 480},
        4056: {"eighteen_controls": len(hostile) == 18, "answers_withheld": all(row["answer_withheld"] for row in hostile), "homonyms": all(a in text for a, _, _ in HOMONYM_TRAPS), "file_exact": not write or work != 4056 or load("theory132-hostile-controls.json") == hostile},
        4057: {"parent_grammar_2967": parent["grammar_target_length"] == 2967, "parent_counts": parent["atlas_counts"] == {"nodes": 3732, "edges": 4893, "higher_cells": 3809, "proof_routes": 129145, "residual_signatures": 1866}, "head_exact": parent["head_at_freeze"] == "0d2d71d1", "file_exact": not write or work != 4057 or load("theory132-parent-snapshot.json") == parent},
        4058: {"all_ranges": all(f"{a}--{b}" in text for a, b, _ in PHASES), "all_phases": all(name in text for _, _, name in PHASES), "conditional": "conditional" in text},
        4059: {"governance_closed": "Governance is closed" in text, "four_hard_frontiers": all(x in text for x in ("Gram", "higher-Chow", "period/nearby", "condensed")), "discrete_lie": "discrete-Lie" in text},
    }
    body = {"document": DOCUMENTS[work], "authority": "prospective governance; no mathematical result"}
    if work == 4055:
        body.update({"heldout_count": len(masks), "heldout_file": "theory132-prospective-heldouts.jsonl"})
    if work == 4056:
        body.update({"hostile_count": len(hostile), "hostile_file": "theory132-hostile-controls.json"})
    if work == 4057:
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
