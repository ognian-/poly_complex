#!/usr/bin/env python3
"""Cumulative typed-complex and roadmap integration, Works 7664--7665."""
from __future__ import annotations

import argparse
import json

from theory155_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    7664: ("theory155-typed-complex-integration.md", "Theory 155 typed-complex integration", "The cumulative typed-complex map now includes the proper-even parity object, proper cubic overlap, exact Hecke--collision module-category equivalence, affine projective receiver, wonderful metric fold, winding quotient, coherent V3 search, and the one-face strong residual with their exact type boundaries."),
    7665: ("theory155-roadmap-integration.md", "Theory 155 roadmap integration", "The roadmap now prioritizes the missing diagrammatic collision functor and half-braiding, derived multi-nearby comparison, compact metric transport, categorical winding, current-root coherent search, and the continuing classic-Hodge, categorical-Kähler, and discrete-Lie benchmark tracks."),
}
SLUGS = {7664: "Theory155-typed-complex-integration", 7665: "Theory155-roadmap-integration"}
PANEL = ROOT / "theory155-document-integration-panel.json"


def documents():
    typed = " ".join((ROOT / "typed-complex.md").read_text().split())
    road = " ".join((ROOT / "global-relation-complex-roadmap.md").read_text().split())
    return {
        "typed": {
            "status": "through Theory 155" in typed,
            "parity": all(x in typed for x in ("proper-even", "before $K_0$", "nonsplit")),
            "cubic": all(x in typed for x in ("proper cubic", "three pair", "negative $A_2$")),
            "category": all(x in typed for x in ("H_1(\\mathbb F_2)", "module categories", "\\operatorname{Proj}(A_K)")),
            "metric": all(x in typed for x in ("pair of pants", "Schur", "radial coefficient")),
            "winding": all(x in typed for x in ("\\omega(\\beta)=2\\,\\exp(\\beta)", "full twist", "weight twelve")),
            "lineages": all(x in typed for x in ("poly/factorization", "object-per-dimension", "ETP", "EML", "fold")),
            "search": all(x in typed for x in ("digest-keyed", "commuting cube", "cannot promote")),
            "scope": all(x in typed for x in ("strong monoidal horn", "classic Hodge", "Conjecture 5.8")),
        },
        "roadmap": {
            "status": "through Theory 155" in road,
            "functor": "diagrammatic affine-to-collision" in road,
            "half_braiding": "half-braiding" in road,
            "nearby": "derived multi-parameter nearby" in road,
            "metric": "compact stratified Kähler" in road,
            "winding": "categorical central winding" in road,
            "search": all(x in road for x in ("current-root V3", "registered commuting cubes", "external adjudication")),
            "benchmarks": all(x in road for x in ("classic Hodge", "categorical-Kähler", "discrete-Lie")),
            "ontology": "non-fillability" in road,
        },
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = {"documents": documents(), "historical_work_replays": 0}
    selected = data["documents"]["typed" if work == 7664 else "roadmap"]
    checks = {**phase_common(work, ENTRIES[work][0]), **selected,
              "all_markers": all(selected.values()),
              "no_replay": data["historical_work_replays"] == 0}
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7664, 7665), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
