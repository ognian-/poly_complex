#!/usr/bin/env python3
"""Cumulative document integration for the Theory 158 supplement, Works 8357--8358."""
from __future__ import annotations

import argparse
import json

from theory158_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
    8357: ("theory158-supplement-typed-integration.md", "Theory 158 supplement typed-complex integration",
           "The cumulative typed-complex map now includes five uniform Klyachko clients, exact minimal-curve receivers, the integral Gr(2,5) Chow--Weyl/Koszul packet, rational-versus-integral Lefschetz residue, guarded branch-cost realizations, supplement reflection, and the zero-copy current root."),
    8358: ("theory158-supplement-roadmap-integration.md", "Theory 158 supplement roadmap integration",
           "The roadmap now prioritizes functorial fan restriction, a Work2-to-Gr(2,5) presentation map, integral Lefschetz transport, singular costed EML descent, minimal-curve Kähler tests, adversarial Hodge and discrete-Lie receivers, delayed reflection, and default zero-copy federation."),
}
SLUGS = {8357: "Theory158-supplement-typed-integration",
         8358: "Theory158-supplement-roadmap-integration"}
PANEL = ROOT / "theory158-supplement-document-integration-panel.json"


def compact(path):
    return " ".join((ROOT / path).read_text().split())


def typed_state():
    text = compact("typed-complex.md")
    return {
        "status": "through the Theory 158 completion supplement" in text,
        "five_toric": all(x in text for x in ("(1,2)", "(1,6,3)", "(1,4,4)", "(1,12,18,4)", "(1,9,15,6)")),
        "minimal_curve": all(x in text for x in ("$T_{\\mathbb P^n}|_{\\mathbb P^1}", "$(0,3,6)$", "$(0,8,34,30)$")),
        "nontoric": all(x in text for x in ("$\\operatorname{Gr}(2,5)$", "\\mathbb Z[c_1,c_2]/(h_4,h_5)", "Smith invariant $(5)$", "cokernel $\\mathbb Z/5$")),
        "Weyl": all(x in text for x in ("Weyl factorization", "=(x_1-x_2)s_{(a,b)}", "divided differences")),
        "EML_cost": all(x in text for x in ("cost $64$ versus $135$", "$39$ versus $120$", "rank-two relative branch lattice", "hardware-epoch")),
        "reflection": all(x in text for x in ("nine candidates", "later-round re-entry", "two masked targets", "promotes nothing automatically")),
        "atlas": all(x in text for x in ("8,880 productions", "8,910 nodes", "153,358 proof routes", "179,605 records", "358 supplement records")),
        "assurance": all(x in text for x in ("501 read-free", "64 warning-free Lean", "18 scope")),
        "benchmarks": all(x in text for x in ("Classic Hodge", "Conjecture 5.8", "higher-rank discrete-Lie")),
        "governance": "Freeze evidence, not ontology" in text,
        "digest": sha256(ROOT / "typed-complex.md")}


def roadmap_state():
    text = compact("global-relation-complex-roadmap.md")
    return {
        "status": "through the Theory 158 completion supplement" in text,
        "fan": all(x in text for x in ("Make the Klyachko formula functorial", "second star subdivision", "minimal rational curves")),
        "Work2": all(x in text for x in ("Construct the Work2-to-presentation map", "$\\mathbb Z[c_1,c_2]/(h_4,h_5)$", "first integral kernel/cokernel")),
        "integral": all(x in text for x in ("Transport the integral Lefschetz residual", "$\\mathbb Z/5$", "integral Smith")),
        "EML": all(x in text for x in ("Extend branch-cost extraction", "three-chart discriminant", "composable error residuals")),
        "Kahler": all(x in text for x in ("Use minimal curves as the Kähler benchmark interface", "all-Hilbert dagger comparison")),
        "benchmarks": all(x in text for x in ("Keep classic Hodge and discrete-Lie adversarial", "arbitrary-class cycle-production", "higher-rank lattice")),
        "reflection": all(x in text for x in ("Exploit, but do not trust, delayed reflection", "two masked targets", "only external proofs")),
        "federation": all(x in text for x in ("Keep the zero-copy federation", "lazy handle", "source-pinned semantic object")),
        "successor": all(x in text for x in ("three-way square", "Work2 presentation observer", "minimal-curve receiver", "integral-to-rational Lefschetz map")),
        "governance": "Freeze evidence, not ontology" in text,
        "digest": sha256(ROOT / "global-relation-complex-roadmap.md")}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    selected = typed_state() if work == 8357 else roadmap_state()
    data = {"document": "typed-complex.md" if work == 8357 else "global-relation-complex-roadmap.md",
            "state": selected, "historical_work_replays": 0}
    checks = {**phase_common(work, ENTRIES[work][0]),
              "all_markers": all(v for k, v in selected.items() if k != "digest"),
              "digest": len(selected["digest"]) == 64,
              "no_replay": data["historical_work_replays"] == 0}
    if write:
        prior = json.loads(PANEL.read_text()) if PANEL.exists() else {"documents": {}}
        prior["documents"]["typed" if work == 8357 else "roadmap"] = selected
        prior["historical_work_replays"] = 0
        PANEL.write_text(json.dumps(prior, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8357, 8358), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
