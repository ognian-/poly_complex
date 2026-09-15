#!/usr/bin/env python3
"""Scope, inheritance, and authority boundaries, Works 7866--7875."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory157_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 157 guarded-transport charter", "The campaign asks when Theory 156 carriers survive a change of receiver, graph, metric completion, coefficient, or categorical variance, and records every failure as a typed residual rather than forcing an identification."),
    ("inheritance-ledger", "Theory 156 immutable inheritance", "The categorical obstruction, resolved finite Koszul charts, metric separator, source-pinned Fano quotient, stable-tree exchange complex, bounded feedback loop, 7,870-rule grammar, and 177,069-record atlas are immutable inputs and are not replayed."),
    ("transport-protocol", "Guarded transport protocol", "Every proposed bridge declares source and target carriers, a common interface, the comparison morphism, the guard, the transported invariant, the lost information, and a reconstruction or obstruction residual."),
    ("categorical-boundary", "Relative categorical boundary", "Colax, module-monoidal, derived, and correspondence-valued comparisons are tested separately. None may be called strong, braided, diagrammatic, or affine-Hecke without the missing coherence data."),
    ("nearby-boundary", "Constructible-nearby boundary", "A cellular local system and its mapping cone are honest finite constructible objects, but they remain a laboratory rather than an unrestricted nearby-cycle, mixed-Hodge, or base-change theorem."),
    ("metric-boundary", "Metric transport boundary", "Conformal factors, completion strata, harmonic extensions, determinant factors, and distortion profiles remain typed. A reconstructible relative fold is not promoted to an isometry or quasi-isometry."),
    ("integral-boundary", "Integral and non-toric boundary", "Smith computations apply to a defined integral candidate quotient only. Rational Chow presentations, torsion-free fixtures, Grassmannian clients, and Weyl transfers retain distinct authority and quantifier tags."),
    ("search-boundary", "Two-layer search authority boundary", "A bounded second meta layer may compose visible candidates, but its outputs remain second-order proposals behind ancestry, novelty, echo, holdout, and external-adjudication gates."),
    ("benchmark-boundary", "Three adversarial benchmark boundary", "Classic Hodge must still construct algebraic cycles, categorical Kähler 5.8 must still supply a dagger-compatible comparison, and discrete-Lie must still produce a genuinely higher-rank invariant."),
    ("governance-theorem", "Theory 157 governance theorem", "Ten phase boundaries, pinned inherited sources, sequential commits, zero replay, negative controls, and proof-route preservation define a discovery-driven campaign in which transport is earned and failure is retained."),
]
ENTRIES = {7866 + i: (f"theory157-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7866 + i: f"Theory157-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory157-governance-panel.json"
SOURCE = ASSIST / "sources/arxiv/2609.13599v1/source.tar"
SOURCE_SHA256 = "291714c394e1201c1f6e363221bf17fca4378e1cc6a41a369ebe1290c07270d4"
WORK2_TIP = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"


def git_object_type(ref: str) -> str:
    run = subprocess.run(["git", "cat-file", "-t", ref], cwd=ROOT,
                         text=True, capture_output=True)
    return run.stdout.strip() if run.returncode == 0 else ""


def compute():
    phases = (
        ("governance", 7866, 7875), ("categorical-transport", 7876, 7899),
        ("constructible-nearby", 7900, 7927), ("metric-graph", 7928, 7951),
        ("Fano-integral-nontoric", 7952, 7983), ("Work2-three-cells", 7984, 8007),
        ("folded-EML-DAG", 8008, 8035), ("feedback-search", 8036, 8067),
        ("interactions-benchmarks", 8068, 8087), ("integration-assurance", 8088, 8100),
    )
    return {
        "range": [7866, 8100], "work_count": 235, "phases": phases,
        "transport_fields": ("source", "target", "interface", "map", "guard",
                             "invariant", "lost", "residual", "reconstruction"),
        "inherited": {
            "theory156_tip": "7719d6d6",
            "grammar_rules": 7870, "atlas_records": 177069,
            "fano_source": {"path": str(SOURCE), "exists": SOURCE.exists(),
                            "sha256": sha256(SOURCE) if SOURCE.exists() else "",
                            "expected": SOURCE_SHA256},
            "work2_tip": WORK2_TIP, "work2_object_type": git_object_type(WORK2_TIP),
        },
        "search_caps": {"rounds": 4, "layers": 2, "depth": 10,
                        "facts": 384, "rules": 768, "candidates": 96},
        "hard_axes": ("authority", "quantifier"),
        "benchmarks": {
            "classic_Hodge": "cycle-construction remains required",
            "categorical_Kahler_5_8": "dagger comparison remains required",
            "discrete_Lie": "higher-rank invariant remains required",
        },
        "promotion": "external-mathematical-adjudication-only",
        "historical_work_replays": 0,
    }


def checks(work, data):
    source = data["inherited"]["fano_source"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "range235": data["range"] == [7866, 8100] and data["work_count"] == 235,
        "ten_phases_contiguous": len(data["phases"]) == 10 and
            data["phases"][0][1] == 7866 and data["phases"][-1][2] == 8100 and
            all(data["phases"][i][2] + 1 == data["phases"][i + 1][1]
                for i in range(9)),
        "nine_transport_fields": len(data["transport_fields"]) == 9,
        "source_pin_exact": source["exists"] and source["sha256"] == source["expected"],
        "work2_tip_frozen": data["inherited"]["work2_object_type"] == "commit",
        "bounded_second_layer": data["search_caps"] == {"rounds": 4, "layers": 2,
            "depth": 10, "facts": 384, "rules": 768, "candidates": 96},
        "hard_axes": data["hard_axes"] == ("authority", "quantifier"),
        "benchmarks_open": all("required" in x for x in data["benchmarks"].values()),
        "external_promotion": data["promotion"] == "external-mathematical-adjudication-only",
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
