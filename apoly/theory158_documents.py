#!/usr/bin/env python3
"""Cumulative typed-complex and roadmap integration, Works 8326--8327."""
from __future__ import annotations

import argparse
import json

from theory158_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
    8326: (
        "theory158-typed-complex-integration.md", "Theory 158 typed-complex integration",
        "The cumulative typed-complex map now records natural residual cones, exact-sequence composition, graded Schur reconstruction and its sharp failure, Kähler confinement architecture, Klyachko support--fibre polyvectors, Work2--Chow response relifts, branch-sheaf EML, the five residual kinds, bounded adjudicated reflection, and every global stop.",
    ),
    8327: (
        "theory158-roadmap-integration.md", "Theory 158 roadmap integration",
        "The roadmap now prioritizes a client-built residual bicategory, filtered elimination, Work2 presentation syzygies and higher-Chow realization, composable toric modifications, singular branch descent, Kähler proof-architecture transfer, discrete-Lie lattice coefficients, an actual classic-Hodge cycle experiment, and externally adjudicated reflection.",
    ),
}
SLUGS = {8326: "Theory158-typed-complex-integration", 8327: "Theory158-roadmap-integration"}
PANEL = ROOT / "theory158-document-integration-panel.json"


def compact(path):
    return " ".join((ROOT / path).read_text().split())


def typed_state():
    text = compact("typed-complex.md")
    return {
        "status": "through Theory 158" in text,
        "residual": all(x in text for x in ("observer--response calculus", "V\\xrightarrow{\\,T-I\\,}V", "commutator curvature", "not canonical")),
        "elimination": all(x in text for x in ("57/11", "pivot histories", "central coefficients $16$ and $17$", "does not factor through ordinary Kron")),
        "Kahler": all(x in text for x in ("arXiv:2609.14435v1", "relative Barlet space", "n+\\ell\\le n", "not the categorical Kähler paper")),
        "toric": all(x in text for x in ("arXiv:2609.14315v1", "$(1,15,45,35)$", "$(0,3,9,4)$", "many-ary ETP")),
        "Work2": all(x in text for x in ("$(-2,2,0,0,0,0)$", "1,6,20,10,1", "forgotten kernel", "not yet a higher-Chow cycle map")),
        "EML": all(x in text for x in ("$\\mathbb Z^3$ torsor", "54 tested chart sections", "rank-two relative branch lattice", "not permutation-invariant")),
        "interactions": all(x in text for x in ("five distinct residual kinds", "$\\mathfrak{sl}_4", "higher losses $(3,9,4)$", "$L^3=7/8$")),
        "reflection": all(x in text for x in ("16 candidates", "27 proof-compression views", "promoted exactly two finite statements", "Rank coincidences")),
        "atlas": all(x in text for x in ("8,728 productions", "8,851 nodes", "153,206 proof routes", "179,247 records")),
        "benchmarks": all(x in text for x in ("Classic Hodge", "Conjecture 5.8", "higher-rank discrete-Lie")),
        "governance": "Freeze evidence, not ontology" in text,
        "digest": sha256(ROOT / "typed-complex.md"),
    }


def roadmap_state():
    text = compact("global-relation-complex-roadmap.md")
    return {
        "status": "through Theory 158" in text,
        "bicategory": all(x in text for x in ("typed residual bicategory", "horizontal arrows", "coherence obstruction")),
        "filtered_elimination": all(x in text for x in ("Lift elimination to filtered and graded fibres", "$16\\ne17$", "coefficient bundles")),
        "Work2": all(x in text for x in ("relation syzygies", "q=5 four-term witness", "higher-Chow or regulator")),
        "toric": all(x in text for x in ("Make toric modifications functorial", "second star subdivision", "octahedral or additivity law")),
        "EML": all(x in text for x in ("Enlarge branch descent", "genuine discriminant strata", "Čech descent")),
        "Kahler": all(x in text for x in ("Transfer the Kähler proof architecture", "proper moduli object", "all-Hilbert linking completion")),
        "discrete_Lie": all(x in text for x in ("discrete-Lie local coefficient", "higher-rank lattice", "rigidity response")),
        "Hodge": all(x in text for x in ("classic Hodge a genuine cycle-production experiment", "chain-level higher-Chow", "arbitrary-class cycle pass")),
        "reflection": all(x in text for x in ("Make reflection test the new diagrams", "homological sieve", "zero automatic promotion")),
        "successor": all(x in text for x in ("three-stage residual-composition coherence test", "q=5 presentation-syzygy lift", "composable pair of toric fan modifications")),
        "governance": "Freeze evidence, not ontology" in text,
        "digest": sha256(ROOT / "global-relation-complex-roadmap.md"),
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    selected = typed_state() if work == 8326 else roadmap_state()
    data = {"document": "typed-complex.md" if work == 8326 else "global-relation-complex-roadmap.md",
            "state": selected, "historical_work_replays": 0}
    checks = {**phase_common(work, ENTRIES[work][0]),
              "all_markers": all(v for k, v in selected.items() if k != "digest"),
              "digest": len(selected["digest"]) == 64,
              "no_replay": data["historical_work_replays"] == 0}
    if write:
        prior = json.loads(PANEL.read_text()) if PANEL.exists() else {"documents": {}}
        prior["documents"]["typed" if work == 8326 else "roadmap"] = selected
        prior["historical_work_replays"] = 0
        PANEL.write_text(json.dumps(prior, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8326, 8327), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
