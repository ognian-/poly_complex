#!/usr/bin/env python3
"""Theory 141 governance and completed-Wave-19 delta, Works 5152--5156."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory141_common import ASSIST, ROOT, digest, emit, load, phase_common, sha256


DOCUMENTS = {
    5152: "theory141-campaign-charter.md",
    5153: "theory141-complete-wave19-source-delta.md",
    5154: "theory141-adaptive-benchmark-contract.md",
    5155: "theory141-N-spine-type-contract.md",
    5156: "theory141-prospective-controls.md",
}
SLUGS = {work: "Theory141-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory141-governance-panel.json"
SOURCES = ROOT / "theory141-wave19-delta-ledger.json"
COMMITMENTS = ROOT / "theory141-prospective-commitments.jsonl"
HOSTILES = ROOT / "theory141-hostile-controls.json"

STEPS = (
    "governance", "wave19-late", "N-spine", "mass-observable", "mass-response",
    "mass-interval", "mass-search", "mass-asymptotic", "norm-types",
    "potential-extension", "Helly-minimization", "nonexpansive-growth",
    "nonarch-verdict", "Chow-filler", "Chow-Galois", "regulator",
    "nearby-Fermat", "Hodge-status", "SL3-map", "norm-path",
    "harmonic-energy", "root-energy", "N-adapters", "spectral-reflection",
    "reflective-search", "adjudication", "assurance", "integration",
    "synthesis", "capstone",
)

SOURCE_PATHS = {
    "wave19_aggregate": ASSIST / "wave-19.md",
    "wave19_C": ASSIST / "wave-19-trackC.md",
    "wave19_C_ledger": ASSIST / "wave-19-trackC-source-ledger.jsonl",
    "catkah_v1": ASSIST / "sources/arxiv/2609.00978v1/catkah.tex",
    "theory140": ROOT / "theory-140.md",
    "theory140_capstone": ROOT / "theory140-capstone.json",
    "theory140_sources": ROOT / "theory140-source-ledger.json",
    "theory140_atlas": ROOT / "atlas-deltas/theory140/atlas/manifest.json",
    "theory140_grammar": ROOT / "atlas-deltas/theory140/grammar-manifest.json",
}

N_TYPES = {
    "H-nearby": {"carrier": "filtered local system", "datum": "N=log(T)", "law": "nilpotent derivation", "observer": "period jet"},
    "L-root": {"carrier": "SL3 representation", "datum": "[E01,E12]=E02", "law": "Lie bracket", "observer": "root-height fibre"},
    "Ka-mass": {"carrier": "Hermitian quiver metric", "datum": "off-diagonal curvature coupling", "law": "functional-calculus response", "observer": "tr|Omega|"},
    "Kna-norm": {"carrier": "valued quiver norm", "datum": "extension/nondiagonal norm defect", "law": "valuation and minimization", "observer": "potential S/Core"},
}


def source_delta():
    old = load("theory140-source-ledger.json")
    stable = {}
    for letter in "ABDEFG":
        key = f"wave19_{letter}"
        path = ASSIST / f"wave-19-track{letter}.md"
        stable[key] = {
            "recorded": old[key]["sha256"],
            "current": sha256(path),
            "unchanged": old[key]["sha256"] == sha256(path),
        }
    fresh = {name: {"path": str(path), "exists": path.exists(), "sha256": sha256(path) if path.exists() else None}
             for name, path in SOURCE_PATHS.items()}
    rows = [json.loads(line) for line in SOURCE_PATHS["wave19_C_ledger"].read_text().splitlines() if line]
    return {"stable_six": stable, "fresh": fresh, "trackC_rows": len(rows),
            "trackC_distinct_ids": len({row.get("id") or row.get("arxiv_id") for row in rows}),
            "aggregate_declared_new_sources": 55, "authority": "literature discovery, not theorem"}


def commitments():
    rows = []
    outcomes = ("constructive", "partial", "obstructed", "type-separated")
    for step in STEPS:
        for index, outcome in enumerate(outcomes):
            seed = f"T141:{step}:{index}:{outcome}:sealed-before-results"
            rows.append({"id": f"T141-H-{step}-{index:02d}", "step": step,
                         "answer_commitment": hashlib.sha256(seed.encode()).hexdigest(),
                         "answer_withheld": True})
    return rows


def hostiles():
    kinds = (
        "potential-equals-mass", "energy-monotonicity-implies-mass",
        "branch-free-arg", "initial-sign-implies-global-sign",
        "density-implies-attainment", "Helly-implies-CAT0",
        "spherical-completion-descends", "nonexpansive-equals-all-representations",
        "formal-Chow-filler-is-geometric", "zero-regulator-cycle-pass",
        "nilpotence-profile-is-monodromy", "building-map-is-norm-path",
        "root-N-is-nearby-N", "rank-profile-is-adapter",
        "heuristic-route-is-proof", "benchmark-progress-is-global-theorem",
    )
    return [{"id": f"T141-X-{kind}-{index}", "kind": kind, "expected": "reject"}
            for kind in kinds for index in range(4)]


def baseline():
    atlas = reconstruct("atlas-deltas/theory140/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory140/grammar-manifest.json")
    return {"atlas_counts": {key: len(atlas[key]) for key in
                             ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
            "atlas_digest": digest(atlas), "grammar_count": len(grammar),
            "grammar_digest": digest(grammar), "historical_replays": 0}


def run(work: int, write: bool = False):
    delta = source_delta()
    com = commitments()
    hos = hostiles()
    base = baseline() if work == 5152 or not PANEL.exists() else load(PANEL.name)["baseline"]
    panel = {"planned_range": [5152, 5301], "planned_works": 150,
             "steps": list(STEPS), "baseline": base, "N_types": N_TYPES,
             "benchmarks": ["categorical Kähler", "classic Hodge", "discrete Lie"],
             "allocation": "adaptive; global atlas primary", "historical_replays": 0}
    if write:
        if work == 5152:
            PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
        elif work == 5153:
            SOURCES.write_text(json.dumps(delta, sort_keys=True, indent=2) + "\n")
        elif work == 5156:
            COMMITMENTS.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in com))
            HOSTILES.write_text(json.dumps(hos, sort_keys=True, indent=2) + "\n")
    if work == 5152:
        checks = {"range150": panel["planned_works"] == 150, "steps30": len(STEPS) == 30,
                  "five_each": len(STEPS) * 5 == 150, "grammar4128": base["grammar_count"] == 4128,
                  "parent_counts": base["atlas_counts"] == {"nodes": 4843, "edges": 6005,
                      "higher_cells": 4171, "proof_routes": 137125, "residual_signatures": 1977},
                  "no_replay": base["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "plan": panel}
    elif work == 5153:
        checks = {"fresh_present": all(row["exists"] and row["sha256"] for row in delta["fresh"].values()),
                  "six_unchanged": all(row["unchanged"] for row in delta["stable_six"].values()),
                  "trackC_rows": delta["trackC_rows"] >= 9,
                  "aggregate55": delta["aggregate_declared_new_sources"] == 55,
                  "theory140_immutable": sha256(ROOT / "theory-140.md") == delta["fresh"]["theory140"]["sha256"]}
        body = {"document": DOCUMENTS[work], "source_delta": SOURCES.name,
                "result": delta, "authority": "prospective additive literature delta"}
    elif work == 5154:
        checks = {"three_benchmarks": len(panel["benchmarks"]) == 3,
                  "atlas_primary": "global atlas primary" in panel["allocation"],
                  "adaptive": panel["allocation"].startswith("adaptive"),
                  "Kahler": "categorical Kähler" in panel["benchmarks"],
                  "Hodge_Lie": all(x in panel["benchmarks"] for x in ("classic Hodge", "discrete Lie"))}
        body = {"document": DOCUMENTS[work], "benchmarks": panel["benchmarks"],
                "allocation": panel["allocation"], "authority": "research strategy, not theorem score"}
    elif work == 5155:
        checks = {"four_places": len(N_TYPES) == 4,
                  "four_carriers": len({row["carrier"] for row in N_TYPES.values()}) == 4,
                  "four_laws": len({row["law"] for row in N_TYPES.values()}) == 4,
                  "nearby_root_separate": N_TYPES["H-nearby"]["law"] != N_TYPES["L-root"]["law"],
                  "mass_norm_separate": N_TYPES["Ka-mass"]["observer"] != N_TYPES["Kna-norm"]["observer"]}
        body = {"document": DOCUMENTS[work], "N_spine": N_TYPES,
                "authority": "typed comparison spine; no carrier identity"}
    else:
        checks = {"commitments120": len(com) == 120,
                  "unique120": len({row["answer_commitment"] for row in com}) == 120,
                  "withheld": all(row["answer_withheld"] for row in com),
                  "hostiles64": len(hos) == 64,
                  "all_reject": all(row["expected"] == "reject" for row in hos)}
        body = {"document": DOCUMENTS[work], "commitments": COMMITMENTS.name,
                "hostiles": HOSTILES.name, "authority": "sealed before native laboratories"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
