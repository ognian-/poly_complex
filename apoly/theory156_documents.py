#!/usr/bin/env python3
"""Cumulative typed-complex and roadmap integration, Works 7858--7859."""
from __future__ import annotations

import argparse
import json

from theory156_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
    7858: (
        "theory156-typed-complex-integration.md",
        "Theory 156 typed-complex integration",
        "The cumulative typed-complex map now records the categorical obstruction, resolved finite nearby charts, compact/log metric fold, Fano-quiver degree laboratories, stable-tree Work2 complex, exact same-graph tree--cotree unifier, and bounded reflection loop with all scope boundaries.",
    ),
    7859: (
        "theory156-roadmap-integration.md",
        "Theory 156 roadmap integration",
        "The roadmap now prioritizes a lax or relative collision comparison, derived multi-nearby descent, completion-sensitive metric transport, below-top and integral Fano tests, Work2 three-cells, folded EML DAGs, and adjudicated feedback depth across the three continuing benchmark tracks.",
    ),
}
SLUGS = {7858: "Theory156-typed-complex-integration", 7859: "Theory156-roadmap-integration"}
PANEL = ROOT / "theory156-document-integration-panel.json"


def compact(path):
    return " ".join((ROOT / path).read_text().split())


def documents():
    typed = compact("typed-complex.md")
    road = compact("global-relation-complex-roadmap.md")
    return {
        "typed": {
            "status": "through Theory 156" in typed,
            "categorical": all(x in typed for x in ("four-dimensional", "two reflection sections", "not strong monoidal", "flip half-braiding")),
            "nearby": all(x in typed for x in ("rank-two commutator", "$(2,4,2)$", "$(1,2,1)$", "modulo three")),
            "metric": all(x in typed for x in ("\\operatorname{diag}(p)-pp^{\\mathsf T}", "finite radial length", "infinite cylinder", "\\binom q2")),
            "Fano": all(x in typed for x in ("12128256", "4678810092768240", "23548", "through $q=13$")),
            "source_separators": all(x in typed for x in ("$24$ instead of", "$2$ where", "$8$")),
            "Work2": all(x in typed for x in ("multipermutohedral", "H_1=0", "0,9,209", "Work2-50")),
            "unifier": all(x in typed for x in ("C_G(w)", "ab(a+b)^{q-1}", "same-graph", "Weyl anti-invariant")),
            "search": all(x in typed for x in ("guarded recursive fixed point", "one meta-grammar layer", "Five masked", "zero promotions")),
            "lineages": all(x in typed for x in ("poly complex", "factorization", "ETP", "object-per-dimension", "fold", "EML", "Work2")),
            "benchmarks": all(x in typed for x in ("classic-Hodge", "Conjecture 5.8", "higher-rank")),
        },
        "roadmap": {
            "status": "through Theory 156" in road,
            "categorical": all(x in road for x in ("bimodule", "derived quotient", "relative or lax monoidal")),
            "nearby": all(x in road for x in ("two-parameter derived nearby", "mixed filtration", "descent")),
            "metric": all(x in road for x in ("Gromov--Hausdorff", "measured comparison", "finite cap/infinite-cylinder")),
            "Fano": all(x in road for x in ("integral torsion", "below top degree", "non-toric")),
            "Work2": all(x in road for x in ("native three-cell", "$H_2$", "Work2-50")),
            "EML": all(x in road for x in ("folded EML DAGs", "Jacobian", "recomputation")),
            "feedback": all(x in road for x in ("second meta layer", "false-positive", "formal reconstructions")),
            "benchmarks": all(x in road for x in ("classic Hodge", "categorical Kähler", "discrete Lie")),
            "transport": all(x in road for x in ("same-carrier", "changes of graph", "relative residual")),
        },
        "digests": {
            "typed": sha256(ROOT / "typed-complex.md"),
            "roadmap": sha256(ROOT / "global-relation-complex-roadmap.md"),
        },
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = {"documents": documents(), "historical_work_replays": 0}
    selected = data["documents"]["typed" if work == 7858 else "roadmap"]
    checks = {
        **phase_common(work, ENTRIES[work][0]), **selected,
        "all_markers": all(selected.values()),
        "digests": all(len(x) == 64 for x in data["documents"]["digests"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7858, 7859), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
