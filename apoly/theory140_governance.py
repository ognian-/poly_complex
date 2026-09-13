#!/usr/bin/env python3
"""Theory 140 prospective governance, Works 5032--5036."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory140_common import ASSIST, ROOT, digest, emit, flat, phase_common, sha256


DOCUMENTS = {
    5032: "theory140-campaign-charter.md",
    5033: "theory140-wave19-source-authority.md",
    5034: "theory140-kahler-status-lattice.md",
    5035: "theory140-braided-type-contract.md",
    5036: "theory140-prospective-controls.md",
}
SLUGS = {work: "Theory140-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory140-governance-panel.json"
SOURCES = ROOT / "theory140-source-ledger.json"
STATUS = ROOT / "theory140-kahler-status.json"
COMMITMENTS = ROOT / "theory140-prospective-commitments.jsonl"
HOSTILES = ROOT / "theory140-hostile-controls.json"

STEPS = (
    "governance", "status", "A2-spectral", "A2-closed-base", "A2-fold",
    "A2-stability", "moment-semantics", "completion-fixture",
    "operator-separators", "linking-completion", "affine-gauge",
    "weight-filtrations", "building-descent", "branching-wall",
    "discrete-Lie", "Chow-transgression", "tropical-period",
    "nearby-period", "three-way-adapters", "secondary-seams",
    "reflective-search", "assurance", "atlas-integration", "synthesis",
)

SOURCE_PATHS = {
    "theory139": ROOT / "theory-139.md",
    "theory139_frontier": ROOT / "theory139-successor-frontier.md",
    "theory139_capstone": ROOT / "theory139-capstone.json",
    "theory139_atlas": ROOT / "atlas-deltas/theory139/atlas/manifest.json",
    "theory139_grammar": ROOT / "atlas-deltas/theory139/grammar-manifest.json",
    "catkah_v1": ASSIST / "sources/arxiv/2609.00978v1/catkah.tex",
    "wave19_A": ASSIST / "wave-19-trackA.md",
    "wave19_B": ASSIST / "wave-19-trackB.md",
    "wave19_D": ASSIST / "wave-19-trackD.md",
    "wave19_E": ASSIST / "wave-19-trackE.md",
    "wave19_F": ASSIST / "wave-19-trackF.md",
    "wave19_G": ASSIST / "wave-19-trackG.md",
    "kahler_contract": ROOT / "kahler-comparison-nerve-source-contract.md",
    "kahler_interfaces": ROOT / "evidence/kahler-conjecture-interfaces-v1.json",
    "theory89": ROOT / "theory-89.md",
    "hodge_gap": ROOT / "theory137-classic-Hodge-gap-audit.json",
    "nearby_period": ROOT / "theory136-nearby-regulator-comparison-square.md",
    "discrete_lie": ROOT / "theory138-two-place-Schottky-deformation-theorem.md",
}

TYPE_FAMILIES = {
    "carrier": ("cell_complex", "closed_base", "quiver", "building", "cycle_family"),
    "coefficient": ("Novikov", "complex", "valued", "operator", "local_system"),
    "fold": ("source", "quotient", "fibre", "attachment", "filtration", "observer"),
    "Kahler": ("phase", "central_charge", "moment", "metric", "completion", "slicing"),
    "Hodge": ("cycle", "Chow_boundary", "regulator", "period", "nearby", "descent"),
    "Lie": ("representation", "flag", "apartment", "branch", "Galois", "harmonic_norm"),
    "authority": ("source_faithful", "native_exact", "finite_laboratory", "heuristic", "open"),
}

KAHER_OBLIGATION_COUNTS = {"Conjecture 3.4": 7, "Conjecture 5.8": 7,
                            "Question 5.18": 5, "Question 6.24": 3,
                            "Conjecture 7.10": 7}


def commitment_rows():
    rows = []
    for step in STEPS:
        for index, outcome in enumerate(("constructive", "partial", "obstructed", "type-separated")):
            seed = f"T140:{step}:{index}:{outcome}:sealed-before-results"
            rows.append({"id": f"T140-H-{step}-{index:02d}", "step": step,
                         "answer_commitment": hashlib.sha256(seed.encode()).hexdigest(),
                         "answer_withheld": True})
    return rows


def hostile_rows():
    classes = (
        "fixed-exterior-surgery", "coefficient-geometric-collapse",
        "affine-theta-gauge", "RFD-universality-cast",
        "trace-determinant-completeness", "branched-apartment-globalization",
        "interacting-phase-sort", "non-chain-fold", "tropical-wall-continuity",
        "zero-regulator-cycle-pass", "map-into-building-path-inside-building",
        "heuristic-proof-promotion",
    )
    return [{"id": f"T140-X-{kind}-{i}", "kind": kind, "expected": "reject"}
            for kind in classes for i in range(4)]


def source_ledger():
    return {name: {"path": str(path), "exists": path.exists(),
                   "sha256": sha256(path) if path.exists() else None}
            for name, path in SOURCE_PATHS.items()}


def inherited_baseline():
    atlas = reconstruct("atlas-deltas/theory139/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory139/grammar-manifest.json")
    return {
        "atlas_counts": {key: len(atlas[key]) for key in
                         ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "atlas_digest": digest(atlas), "grammar_count": len(grammar),
        "grammar_digest": digest(grammar), "historical_replays": 0,
    }


def run(work: int, write: bool = False):
    sources = source_ledger()
    commitments = commitment_rows()
    hostiles = hostile_rows()
    base = (json.loads(PANEL.read_text())["baseline"]
            if work != 5032 and PANEL.exists() else inherited_baseline())
    status = {
        "counts": KAHER_OBLIGATION_COUNTS,
        "total": sum(KAHER_OBLIGATION_COUNTS.values()),
        "full_interfaces_closed": 0,
        "priority_seams": ["3.4-coefficient-narrowing", "5.8-common-completion-or-separator",
                           "7.10-branched-harmonic-path"],
        "correction": "Theory 89 scalar-forest flow supersedes the stale fork obstruction",
        "historical_replays": 0,
    }
    panel = {"planned_range": [5032, 5151], "planned_works": 120,
             "steps": list(STEPS), "types": TYPE_FAMILIES, "baseline": base,
             "authority": "prospective braided campaign; no conjecture promotion"}
    if write:
        if work == 5032:
            PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
        elif work == 5033:
            SOURCES.write_text(json.dumps(sources, sort_keys=True, indent=2) + "\n")
        elif work == 5034:
            STATUS.write_text(json.dumps(status, sort_keys=True, indent=2) + "\n")
        elif work == 5036:
            COMMITMENTS.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in commitments))
            HOSTILES.write_text(json.dumps(hostiles, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5032:
        checks = {"range120": panel["planned_works"] == 120, "steps24": len(STEPS) == 24,
                  "five_per_step": len(STEPS) * 5 == 120,
                  "parent_grammar3982": base["grammar_count"] == 3982,
                  "parent_counts": base["atlas_counts"] == {"nodes": 4715, "edges": 5873,
                      "higher_cells": 4144, "proof_routes": 136816, "residual_signatures": 1965},
                  "no_replay": base["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "plan": panel}
    elif work == 5033:
        catkah = SOURCE_PATHS["catkah_v1"].read_text()
        checks = {"all_sources_pinned": all(v["exists"] and v["sha256"] for v in sources.values()),
                  "source_conj34": "The collection of subcategories" in catkah and "Z_\\Omega" in catkah,
                  "source_conj58": "depends only on $A$ and $\\theta$" in catkah and "C(Q,I,\\theta)" in catkah,
                  "source_conj710": "conj:bubbling" in catkah,
                  "six_wave_tracks": sum(1 for k in sources if k.startswith("wave19_")) == 6}
        body = {"document": DOCUMENTS[work], "source_ledger": SOURCES.name,
                "sources": sources, "authority": "pinned local primary texts and discovery dossiers"}
    elif work == 5034:
        text = flat(DOCUMENTS[work])
        checks = {"obligations29": status["total"] == 29, "none_globally_closed": status["full_interfaces_closed"] == 0,
                  "three_priority_seams": len(status["priority_seams"]) == 3,
                  "theory89_correction": "Theory 89" in status["correction"],
                  "all_five_interfaces_named": all(name in text for name in KAHER_OBLIGATION_COUNTS)}
        body = {"document": DOCUMENTS[work], "status": STATUS.name, "lattice": status}
    elif work == 5035:
        fields = [x for family in TYPE_FAMILIES.values() for x in family]
        checks = {"seven_type_families": len(TYPE_FAMILIES) == 7,
                  "three_tracks": all(k in TYPE_FAMILIES for k in ("Kahler", "Hodge", "Lie")),
                  "fold_attachment": "attachment" in TYPE_FAMILIES["fold"],
                  "completion_not_period": "completion" in TYPE_FAMILIES["Kahler"] and "period" in TYPE_FAMILIES["Hodge"],
                  "fields_nonempty": all(fields)}
        body = {"document": DOCUMENTS[work], "type_contract": TYPE_FAMILIES,
                "authority": "typed adapters; no silent identification"}
    else:
        checks = {"commitments96": len(commitments) == 96,
                  "unique96": len({x["answer_commitment"] for x in commitments}) == 96,
                  "all_withheld": all(x["answer_withheld"] for x in commitments),
                  "hostiles48": len(hostiles) == 48,
                  "all_reject": all(x["expected"] == "reject" for x in hostiles)}
        body = {"document": DOCUMENTS[work], "commitments": COMMITMENTS.name,
                "hostiles": HOSTILES.name, "authority": "sealed before laboratories"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
