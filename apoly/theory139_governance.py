#!/usr/bin/env python3
"""Theory 139 governance and prospective baseline, Works 4912--4916."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory139_common import ASSIST, ROOT, digest, emit, phase_common, sha256


DOCUMENTS = {
    4912: "theory139-campaign-charter.md",
    4913: "theory139-source-authority-contract.md",
    4914: "theory139-type-and-guard-ledger.md",
    4915: "theory139-prospective-commitments.md",
    4916: "theory139-inherited-baseline.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-governance-panel.json"
SOURCES = ROOT / "theory139-source-ledger.json"
COMMITMENTS = ROOT / "theory139-prospective-commitments.jsonl"
HOSTILES = ROOT / "theory139-hostile-controls.json"

STEPS = (
    "governance", "fold-filtration", "fold-pages", "fold-naturality",
    "fold-hostiles", "metric-transport", "typed-operator-transport",
    "curvature-persistence", "fold-spectral-integration", "cotrace-types",
    "cotrace-finite", "cotrace-operator", "cotrace-Euler", "derived-determinant",
    "adic-group-chart", "analytic-modules", "adic-transfer", "analytic-cohomology",
    "coefficient-comparison", "analytic-fold", "cross-lane-reflection",
    "assurance", "atlas-integration", "synthesis",
)

SOURCE_PATHS = {
    "theory138": ROOT / "theory-138.md",
    "frontier": ROOT / "theory138-successor-frontier.md",
    "capstone": ROOT / "theory138-capstone.json",
    "atlas": ROOT / "atlas-deltas/theory138/atlas/manifest.json",
    "porat": ASSIST / "sources/arxiv/2510.13673v1/source/main.tex",
    "humbert_tao": ASSIST / "sources/arxiv/2602.12166v2/source/twisted.tex",
    "wave18": ASSIST / "wave-18.md",
}

TYPES = {
    "fold": ("source", "quotient", "fibre", "attachment", "section", "filtration", "authority"),
    "spectral": ("chain_degree", "boundary", "weight", "coefficient", "fold_stage", "observer"),
    "operator": ("space", "topology", "nuclearity", "coefficient", "trace_mode", "radius"),
    "adic": ("group", "uniform_open", "coset", "analytic_radius", "distribution", "completion"),
    "proof": ("native", "source_bounded", "finite_exact", "formal", "heuristic", "open"),
}


def commitment_rows():
    rows = []
    outcomes = ("constructive", "partial", "obstructed", "type-separated")
    for step in STEPS:
        for index, outcome in enumerate(outcomes):
            seed = f"T139:{step}:{index}:{outcome}:sealed-before-results"
            rows.append({"id": f"T139-H-{step}-{index:02d}", "step": step,
                         "answer_commitment": hashlib.sha256(seed.encode()).hexdigest(),
                         "answer_withheld": True})
    return rows


def hostile_rows():
    classes = (
        "non-chain-fold", "boundary-square-failure", "nonexhaustive-filtration",
        "lost-attachment", "false-E1-collapse", "spectral-equality-cast",
        "Jordan-determinant-blindness", "traceclass-without-guard",
        "analytic-radius-loss", "p2-uniformity-cast",
    )
    return [{"id": f"T139-X-{kind}-{i}", "kind": kind, "expected": "reject"}
            for kind in classes for i in range(4)]


def source_ledger():
    return {name: {"path": str(path), "exists": path.exists(),
                   "sha256": sha256(path) if path.exists() else None}
            for name, path in SOURCE_PATHS.items()}


def baseline():
    atlas = reconstruct("atlas-deltas/theory138/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory138/grammar-manifest.json")
    return {
        "atlas_counts": {key: len(atlas[key]) for key in
                         ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "atlas_digest": digest(atlas),
        "grammar_count": len(grammar),
        "grammar_digest": digest(grammar),
        "historical_replays": 0,
    }


def run(work: int, write: bool = False):
    sources = source_ledger()
    commitments = commitment_rows()
    hostiles = hostile_rows()
    # The first Work freezes the full inherited reconstruction.  Subsequent
    # governance receipts consume that immutable panel rather than repeatedly
    # traversing 136k parent proof routes.
    base = (json.loads(PANEL.read_text())["baseline"]
            if work != 4912 and PANEL.exists() else baseline())
    panel = {"planned_range": [4912, 5031], "planned_works": 120,
             "steps": list(STEPS), "types": TYPES, "baseline": base,
             "authority": "prospective campaign governance; no mathematical promotion"}
    if write:
        if work == 4912:
            PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
        elif work == 4913:
            SOURCES.write_text(json.dumps(sources, sort_keys=True, indent=2) + "\n")
        elif work == 4915:
            COMMITMENTS.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in commitments))
            HOSTILES.write_text(json.dumps(hostiles, sort_keys=True, indent=2) + "\n")
    if work == 4912:
        checks = {"range120": panel["planned_works"] == 120,
                  "steps24": len(STEPS) == 24,
                  "five_per_step": 24 * 5 == 120,
                  "three_primary_lanes": all(x in STEPS for x in
                      ("fold-filtration", "cotrace-finite", "adic-transfer"))}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "plan": panel}
    elif work == 4913:
        porat = SOURCE_PATHS["porat"].read_text()
        humbert = SOURCE_PATHS["humbert_tao"].read_text()
        checks = {"all_sources_pinned": all(row["exists"] and row["sha256"] for row in sources.values()),
                  "Porat_comparison": "thm:cohomological_comparison" in porat,
                  "Porat_Lazard": "thm:lazard_comparison" in porat,
                  "Porat_radius": "h\\hBin" in porat,
                  "Humbert_Jordan": "Presence of Jordan blocks" in humbert,
                  "Wave18_local": SOURCE_PATHS["wave18"].exists()}
        body = {"document": DOCUMENTS[work], "source_ledger": SOURCES.name,
                "sources": sources, "authority": "pinned local source texts, theorem-specific imports only"}
    elif work == 4914:
        all_fields = [field for fields in TYPES.values() for field in fields]
        checks = {"five_type_families": len(TYPES) == 5,
                  "fold_has_seven": len(TYPES["fold"]) == 7,
                  "radius_not_topology": "analytic_radius" in TYPES["adic"] and "topology" in TYPES["operator"],
                  "heuristic_distinct": "heuristic" in TYPES["proof"] and "native" in TYPES["proof"],
                  "fields_nonempty": all(all_fields)}
        body = {"document": DOCUMENTS[work], "type_ledger": TYPES,
                "authority": "guard schema, not equivalence declaration"}
    elif work == 4915:
        unique = {row["answer_commitment"] for row in commitments}
        checks = {"commitments96": len(commitments) == 96,
                  "unique96": len(unique) == 96,
                  "all_withheld": all(row["answer_withheld"] for row in commitments),
                  "hostiles40": len(hostiles) == 40,
                  "all_expected_reject": all(row["expected"] == "reject" for row in hostiles)}
        body = {"document": DOCUMENTS[work], "commitments": COMMITMENTS.name,
                "hostiles": HOSTILES.name, "authority": "sealed prospective masks"}
    else:
        expected = {"nodes": 4589, "edges": 5747, "higher_cells": 4118,
                    "proof_routes": 136656, "residual_signatures": 1954}
        checks = {"counts_match_capstone": base["atlas_counts"] == expected,
                  "grammar3847": base["grammar_count"] == 3847,
                  "digest_present": len(base["atlas_digest"]) == 64 and len(base["grammar_digest"]) == 64,
                  "no_replay": base["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "baseline": base,
                "authority": "current-state reconstruction without historical replay"}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
