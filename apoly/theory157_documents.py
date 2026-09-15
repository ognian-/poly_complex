#!/usr/bin/env python3
"""Cumulative typed-complex and roadmap integration, Works 8093--8094."""
from __future__ import annotations

import argparse
import json

from theory157_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
    8093: (
        "theory157-typed-complex-integration.md", "Theory 157 typed-complex integration",
        "The cumulative typed-complex map records the relative categorical comparison, constructible residual cone, completion-sensitive metric fold, exact Schur graph transport, below-top Hodge laboratories, higher Work2 tower, folded EML DAG, guarded interaction theorems, and V2 reflection with every separator.",
    ),
    8094: (
        "theory157-roadmap-integration.md", "Theory 157 roadmap integration",
        "The roadmap now prioritizes natural residual-cone transport, a typed elimination operad, stability-preserving Schur reduction, a below-top chain-to-Chow map, integral and non-toric extensions, branch-sheaf EML DAGs, a maximal relative dagger sector, and benchmark-driven reflective search.",
    ),
}
SLUGS = {8093: "Theory157-typed-complex-integration", 8094: "Theory157-roadmap-integration"}
PANEL = ROOT / "theory157-document-integration-panel.json"


def compact(path):
    return " ".join((ROOT / path).read_text().split())


def documents():
    typed = compact("typed-complex.md")
    road = compact("global-relation-complex-roadmap.md")
    return {
        "typed": {
            "status": "through Theory 157" in typed,
            "categorical": all(x in typed for x in ("colax symmetric", "strong $\\operatorname{Rep}(C_2)$-module", "unitary translation")),
            "constructible": all(x in typed for x in ("three-chart circle", "mapping cone of $Z-I$", "rank-two Koszul")),
            "residual_cone": all(x in typed for x in ("V\\xrightarrow{\\,T-I\\,}V", "cyclic derived coinvariants", "cut-and-reglue excision")),
            "metric": all(x in typed for x in ("\\operatorname{sech}^2(t)", "radial length $\\pi$", "not a quasi-isometry")),
            "graph": all(x in typed for x in ("qab/(a+b)", "q^2ab", "Plücker minors")),
            "Hodge": all(x in typed for x in ("Poincaré", "Lefschetz", "candidate integral presentations", "$\\operatorname{Gr}(2,4)$")),
            "Work2": all(x in typed for x in ("280 three-cells", "object-per-dimension tower", "157 nonliteral")),
            "EML": all(x in typed for x in ("three EML gates", "reverse cotrace", "abd+acd+ae", "deck integers")),
            "Schur": all(x in typed for x in ("both Schur-style elimination", "nonsymmetric analytic Jacobian")),
            "stable": all(x in typed for x in ("central stability", "$q(n+1)C_n$", "Kron reduction forgets")),
            "search": all(x in typed for x in ("rounds $9,3,0$", "five masked holdouts", "promoted nothing")),
            "atlas": all(x in typed for x in ("8,574 nodes", "152,760 proof routes", "8,282 productions")),
            "benchmarks": all(x in typed for x in ("Classic Hodge", "Conjecture 5.8", "higher-rank discrete-Lie")),
        },
        "roadmap": {
            "status": "through Theory 157" in road,
            "cone": all(x in road for x in ("Naturalize the residual cone", "explicit natural transformation", "first failure of naturality")),
            "elimination": all(x in road for x in ("typed elimination operad", "determinant line", "EML constraints")),
            "stability": all(x in road for x in ("Make stability survive graph transport", "central-coefficient extraction")),
            "below_top": all(x in road for x in ("below-top geometric map", "filtered chain-to-Chow")),
            "integral": all(x in road for x in ("integral and non-toric lane", "Weyl-order factor")),
            "EML": all(x in road for x in ("branch sheaf of DAGs", "consumer occurrences", "higher jets")),
            "dagger": all(x in road for x in ("relative dagger sector", "unitary tensor-square obstruction")),
            "reflection": all(x in road for x in ("orchestrated experiment", "typed naturality squares", "zero automatic promotion")),
            "benchmarks": all(x in road for x in ("Classic Hodge", "Categorical Kähler", "discrete-Lie")),
            "governance": "Freeze evidence, not ontology" in road,
        },
        "digests": {"typed": sha256(ROOT / "typed-complex.md"),
                    "roadmap": sha256(ROOT / "global-relation-complex-roadmap.md")},
        "historical_work_replays": 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = {"documents": documents(), "historical_work_replays": 0}
    selected = data["documents"]["typed" if work == 8093 else "roadmap"]
    checks = {**phase_common(work, ENTRIES[work][0]), **selected,
              "all_markers": all(selected.values()),
              "digests": all(len(x) == 64 for x in data["documents"]["digests"].values()),
              "no_replay": data["historical_work_replays"] == 0}
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8093, 8094), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
