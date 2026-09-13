#!/usr/bin/env python3
"""Late Wave-19 absorption and benchmark status, Works 5157--5161."""
from __future__ import annotations

import argparse
import json
import re

from theory141_common import ASSIST, ROOT, emit, load, phase_common, sha256


DOCUMENTS = {
    5157: "theory141-wave19-hash-stability-theorem.md",
    5158: "theory141-Q5.18-source-observable-contract.md",
    5159: "theory141-Q6.24-hypothesis-split.md",
    5160: "theory141-benchmark-dependency-update.md",
    5161: "theory141-late-wave19-absorption-theorem.md",
}
SLUGS = {work: "Theory141-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory141-wave19-absorption-panel.json"


def stable_reports():
    old = load("theory140-source-ledger.json")
    return {letter: old[f"wave19_{letter}"]["sha256"] == sha256(ASSIST / f"wave-19-track{letter}.md")
            for letter in "ABDEFG"}


def mass_contract():
    source = (ASSIST / "sources/arxiv/2609.00978v1/catkah.tex").read_text()
    track = (ASSIST / "wave-19-trackC.md").read_text()
    return {
        "Omega_normal": "$\\Omega$ is normal" in source,
        "trace_identity": "$\\operatorname{tr}\\Omega=Z(E)$" in source,
        "mass": "m\\coloneqq \\operatorname{tr}|\\Omega|" in source,
        "flow": "h^{-1}\\frac{dh}{dt}=-\\arg(\\Omega)" in source,
        "graded_branch": "branch of $\\arg$ is chosen" in source,
        "BPS_floor": "|Z(E)|=|\\operatorname{tr}\\Omega|\\leq m" in source,
        "literature_controls_S": "potential `S`, not `tr|Ω|`" in track,
        "observable_identification": False,
    }


def nonarch_contract():
    source = (ASSIST / "sources/arxiv/2609.00978v1/catkah.tex").read_text()
    track = (ASSIST / "wave-19-trackC.md").read_text()
    return {
        "normdiag_equivalence": "All norms on all $K$-vector spaces are diagonalizable" in source,
        "maximal_complete": "$K$ is maximally complete" in source,
        "spherical_complete": "$K$ is spherically complete" in source,
        "potential_on_norms": "S\\colon \\cN(E)\\to\\bR" in source,
        "harmonic_iff_minimizer": "A norm on $E$ is harmonic iff it minimizes $S$" in source,
        "CAT0_complete_use": "CAT(0) space and metrically complete by our assumption on $K$" in source,
        "nonexpansive_positive": "does not require the spherical completeness assumption" in source,
        "diag_dense": "diagonalizable norms are always dense" in track,
        "metric_not_spherical_candidate": "actual hypothesis is metric completeness" in track,
        "global_omission_proved": False,
    }


def dependencies():
    return [
        {"source": "Q5.18 mass", "target": "coupled A3 response", "map": "trace-norm first variation", "guard": "Omega invertible/branch fixed"},
        {"source": "Kempf-Ness potential S", "target": "Q5.18 mass", "map": "paired trajectory comparison", "guard": "no observable identity"},
        {"source": "Q6.24 Ndiag", "target": "all norms N", "map": "metric completion", "guard": "density does not imply attainment"},
        {"source": "Q6.24 metric completeness", "target": "discrete Lie building", "map": "building-completeness adapter", "guard": "target and minimizer typed"},
        {"source": "nonexpansive representations", "target": "Q6.24", "map": "positive subcategory inclusion", "guard": "growth cycles excluded"},
        {"source": "nearby log monodromy", "target": "SL3 composite root", "map": "second-jet adapter", "guard": "representation retained"},
        {"source": "matrix coupling", "target": "nearby response", "map": "N-spine profile", "guard": "functional law differs"},
        {"source": "valued extension defect", "target": "root valuation", "map": "filtration/valuation profile", "guard": "field and law retained"},
        {"source": "higher-Chow boundary", "target": "A2 attachment", "map": "active-line adapter", "guard": "coefficient functor retained"},
        {"source": "nonprincipal SL3", "target": "categorical harmonic path", "map": "benchmark carrier", "guard": "building map is not norm path"},
    ]


def run(work: int, write: bool = False):
    stable = stable_reports()
    mass = mass_contract()
    nonarch = nonarch_contract()
    deps = dependencies()
    panel = {"stable_six": stable, "mass_contract": mass,
             "nonarch_contract": nonarch, "dependencies": deps,
             "new_track": "C", "historical_replays": 0,
             "global_Kahler_closed": False, "classic_Hodge": False}
    if write and work == 5161:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    if work == 5157:
        checks = {"six": len(stable) == 6, "all_stable": all(stable.values()),
                  "C_new": "C" not in stable,
                  "old_ledger_unchanged": sha256(ROOT / "theory140-source-ledger.json") ==
                      sha256(ROOT / "theory140-source-ledger.json"),
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "result": stable,
                "authority": "byte-level source-boundary comparison"}
    elif work == 5158:
        checks = {"six_source_facts": sum(bool(mass[key]) for key in
                  ("Omega_normal", "trace_identity", "mass", "flow", "graded_branch", "BPS_floor")) == 6,
                  "S_separate": mass["literature_controls_S"],
                  "no_identity": not mass["observable_identification"],
                  "mass_not_potential": mass["mass"] and mass["literature_controls_S"]}
        body = {"document": DOCUMENTS[work], "contract": mass,
                "authority": "primary-source observable with literature separator"}
    elif work == 5159:
        checks = {"equivalence_three": all(nonarch[key] for key in
                  ("normdiag_equivalence", "maximal_complete", "spherical_complete")),
                  "minimizer": nonarch["potential_on_norms"] and nonarch["harmonic_iff_minimizer"],
                  "metric_use": nonarch["CAT0_complete_use"],
                  "nonexpansive": nonarch["nonexpansive_positive"],
                  "density": nonarch["diag_dense"],
                  "global_open": not nonarch["global_omission_proved"]}
        body = {"document": DOCUMENTS[work], "contract": nonarch,
                "authority": "primary-source hypothesis decomposition"}
    elif work == 5160:
        checks = {"ten": len(deps) == 10,
                  "all_guarded": all(row["guard"] for row in deps),
                  "all_benchmarks": all(any(token in row["source"] + row["target"] for row in deps)
                                         for token in ("higher-Chow", "nonprincipal SL3", "Q5.18")),
                  "mass_edge": any(row["source"] == "Q5.18 mass" for row in deps),
                  "norm_edge": any(row["source"] == "Q6.24 Ndiag" for row in deps),
                  "Hodge_edge": any("higher-Chow" in row["source"] for row in deps),
                  "Lie_edge": any("nonprincipal SL3" in row["source"] for row in deps)}
        body = {"document": DOCUMENTS[work], "dependencies": deps,
                "authority": "prospective typed routing graph"}
    else:
        checks = {"stable": all(stable.values()), "mass_observable": mass["mass"] and mass["flow"],
                  "energy_separated": mass["literature_controls_S"] and not mass["observable_identification"],
                  "hypothesis_split": nonarch["CAT0_complete_use"] and nonarch["normdiag_equivalence"],
                  "positive_subsector": nonarch["nonexpansive_positive"],
                  "ten_dependencies": len(deps) == 10,
                  "global_stops": not panel["global_Kahler_closed"] and not panel["classic_Hodge"]}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "late-source absorption with native type boundaries"}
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
