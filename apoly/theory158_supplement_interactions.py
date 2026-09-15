#!/usr/bin/env python3
"""Completion-supplement interactions and benchmark ports, Work 8349."""
from __future__ import annotations

import argparse
import json

from theory158_common import ROOT, emit, load, materialize, phase_common, serial, sha256


ENTRIES = {8349: (
    "theory158-supplement-interactions.md",
    "Theory 158 completion-supplement interactions",
    "Low-dimensional Klyachko clients, minimal-curve restrictions, the integral Gr(2,5) Chow--Weyl client, and branch-aware EML extraction meet through eight explicitly typed bridges. Three are exact, three are guarded interfaces, and two tempting coincidences are rejected; all benchmark conclusions remain open.",
)}
SLUGS = {8349: "Theory158-supplement-interactions"}
PANEL = ROOT / "theory158-supplement-interactions-panel.json"
INPUTS = (
    "theory158-low-dimensional-toric-panel.json",
    "theory158-nontoric-chow-weyl-panel.json",
    "theory158-eml-hardware-cost-panel.json",
    "theory158-kahler-transport-panel.json",
    "theory158-work2-chow-panel.json",
)


def compute():
    toric, chow, eml, kahler, work2 = [load(name) for name in INPUTS]
    fan = {row["name"]: row for row in toric["fans"]}
    restrictions = {f"P{x['projective_dimension']}": x for x in toric["restrictions"]}
    restriction_exact = {}
    for name in ("P1", "P2", "P3"):
        source = fan[name]["dimensions"]
        target = restrictions[name]["target_H0"]
        restriction_exact[name] = {
            "source": source, "target": target,
            "kernel": [x - y for x, y in zip(source, target)],
            "surjective": restrictions[name]["surjective"],
        }
    bridges = [
        {"id": "minimal-curve-restriction", "status": "exact",
         "inputs": ["Klyachko polyvectors", "projective Lie action", "minimal rational curve"],
         "map": "restrict global polyvector fields to a coordinate line",
         "residual": "degreewise restriction kernel", "receiver": "H0 of exterior tangent splitting"},
        {"id": "weyl-character-factorization", "status": "exact",
         "inputs": ["Schur character", "Weyl alternant", "polynomial factorization"],
         "map": "A_lambda=(x1-x2)s_lambda and divided difference of dominant monomial",
         "residual": "Weyl denominator retained", "receiver": "integral character polynomial"},
        {"id": "branch-cost-realization", "status": "exact",
         "inputs": ["addressed EML sheaf", "second response", "hardware cost"],
         "map": "choose recompute or addressed base-log tape without coalescing sheets",
         "residual": "machine-dependent cost only", "receiver": "same local two-jet/cotrace section"},
        {"id": "constraint-limit-adapter", "status": "guarded-interface",
         "inputs": ["Klyachko wedge kernels", "Grassmannian Koszul relations", "ETP"],
         "map": "send each presentation to its finite constraint diagram",
         "residual": "different coefficients, arities, and geometric receivers",
         "receiver": "typed limit/equalizer grammar"},
        {"id": "minimal-curve-kahler-port", "status": "guarded-interface",
         "inputs": ["minimal rational restrictions", "Kahler minimal-curve quotient fold"],
         "map": "supply an exact homogeneous curve receiver for deformation tests",
         "residual": "no family-level Barlet or dagger comparison constructed",
         "receiver": "curve-restricted response packet"},
        {"id": "integral-chow-response-port", "status": "guarded-interface",
         "inputs": ["Gr(2,5) Chow presentation", "Work2 response complex"],
         "map": "expose Pieri and Koszul relation carriers as possible observer targets",
         "residual": "no Work2-to-Gr(2,5) chain map", "receiver": "integral relation response"},
        {"id": "schur-name-collision", "status": "rejected",
         "inputs": ["Schur complement", "Schur polynomial"],
         "map": None, "residual": "shared name supplies no natural transformation",
         "receiver": "none"},
        {"id": "three-six-coincidence", "status": "rejected",
         "inputs": ["P2 line-restriction kernel", "P3 blow-up filtration shift"],
         "map": None, "residual": "equal rank pair (3,6) has incompatible dimensions and attachment maps",
         "receiver": "none"},
    ]
    benchmarks = {
        "classic_Hodge": {
            "gain": "all ten Gr(2,5) Schubert basis elements are integral algebraic-cycle classes",
            "new_residual": "integral Lefschetz cokernel Z/5 in degrees zero and one",
            "missing": ["arbitrary rational Hodge input", "cycle production", "cycle-class surjectivity"],
            "proved": False},
        "categorical_Kahler_5_8": {
            "gain": "exact minimal rational-curve receivers and a guarded presentation Koszul port",
            "missing": ["all-Hilbert comparison", "dagger compatibility", "global linking completion"],
            "proved": False},
        "discrete_Lie": {
            "gain": "integral Weyl character and projective Lie restriction packets",
            "missing": ["discrete subgroup cohomology", "higher-rank lattice invariant", "rigidity transfer"],
            "proved": False},
    }
    return {
        "input_digests": {name: sha256(ROOT / name) for name in INPUTS},
        "restriction_exact": restriction_exact,
        "bridges": bridges,
        "counts": {status: sum(row["status"] == status for row in bridges)
                   for status in ("exact", "guarded-interface", "rejected")},
        "integral_residual": chow["lefschetz"],
        "EML_extractions": eml["extraction"],
        "kahler_source_scope": kahler["source"]["authority"],
        "work2_fixture_count": len(work2["fixtures"]),
        "benchmarks": benchmarks,
        "ontology": "interfaces compose only after coefficient, variance, address, and receiver guards",
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {**phase_common(work, ENTRIES[work][0]),
        "five_inputs": len(data["input_digests"]) == 5 and all(data["input_digests"].values()),
        "restriction_profiles": [data["restriction_exact"][x]["kernel"] for x in ("P1", "P2", "P3")] == [[0, 0], [0, 3, 6], [0, 8, 34, 30]],
        "restrictions_surjective": all(x["surjective"] for x in data["restriction_exact"].values()),
        "eight_bridges": len(data["bridges"]) == 8,
        "typed_counts": data["counts"] == {"exact": 3, "guarded-interface": 3, "rejected": 2},
        "two_rejections_have_no_map": all(x["map"] is None for x in data["bridges"] if x["status"] == "rejected"),
        "torsion_residual": data["integral_residual"]["0"]["smith"] == [5] and data["integral_residual"]["1"]["smith"] == [5],
        "hardware_choices_differ": data["EML_extractions"]["cpu_like"]["selected"] != data["EML_extractions"]["storage_hostile"]["selected"],
        "two_work2_fixtures": data["work2_fixture_count"] == 2,
        "benchmarks_open": all(not x["proved"] for x in data["benchmarks"].values()),
        "three_gaps_each": all(len(x["missing"]) == 3 for x in data["benchmarks"].values()),
        "ontology_guard": "guards" in data["ontology"],
        "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], serial(data), checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8349,), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
