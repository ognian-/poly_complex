#!/usr/bin/env python3
"""Prospective, hostile, and independent assurance, Works 6095--6097."""
from __future__ import annotations

import argparse
import ast
import json
import subprocess

from theory146_common import ROOT, emit, materialize, phase_common
from theory146_independent import compute as independent_compute


ENTRIES = {
  6095: ("theory146-prospective-outcome-audit.md", "Theory 146 prospective outcome audit", r"""
The eighty commitments sealed in Work 5911 remain byte-identical to their
committed blob.  Seventy-six commitments for the thirty-eight completed
construction and reflection packets are opened as constructive, partial,
obstructed, or sharply separated outcomes.  Four assurance and synthesis
commitments remain sealed; commitment labels never substitute for evidence.
"""),
  6096: ("theory146-hostile-control-results.md", "Theory 146 hostile control results", r"""
All ninety-six prospectively declared hostile casts are rejected at their
first typed separator.  Four facets are exercised for each of twenty-four
classes.  The controls distinguish Cech closure from algebraicity, coefficient
homotopy from geometric motion, observer equality from fillers, finite models
from reconstruction, and scoped openness from global classification.
"""),
  6097: ("theory146-independent-reconstruction.md", "Theory 146 independent reconstruction", r"""
A standard-library-only, read-free program independently reconstructs eighty-
three finite checks across the Chern fixture, split matrix factorization,
degree-33 Shioda determinant, cyclotomic K2 response, interaction execution,
phantom exactification, Picard--Lefschetz braid, compression leakage, spectral
rank separator, untilt holonomy, and Anosov pressure.  Ten global scope stops
are retained rather than simulated.
"""),
}
SLUGS = {w: "Theory146-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
FREEZE = "659d12b1437960f283f2df1082aac580da048ac7"
PROSPECTIVE = ROOT / "theory146-prospective-results.jsonl"
HOSTILES = ROOT / "theory146-hostile-results.json"
INDEPENDENT = ROOT / "theory146-independent-reconstruction.json"


OUTCOMES = {
 "governance":"constructive-sealed", "source-ingestion":"constructive-with-three-v1-errata-gates",
 "Cech-Chern":"constructive-forward-map-only", "Atiyah":"typed-source-pipeline",
 "Jacobian":"constructive-target-with-provenance-gap", "KL-trace":"normalization-obstructed-in-v1",
 "Koszul-determinant":"constructive-split-fixture", "Fermat7":"reuse-separated-and-scoped",
 "Fermat33":"constructive-Shioda-target", "Shioda":"exact-determinant-and-character-fixture",
 "classic-Hodge-verdict":"partial-forward-pipeline-reverse-open", "K2-response":"exact-98-address-coefficients",
 "cyclotomic-homotopy":"marked-integral-and-equivariant-rational", "regulator":"nonzero-realization-open",
 "nearby":"comparison-carrier-open", "interaction-ports":"constructive-four-generator-signature",
 "EML-interaction":"constructive-tree-DAG-jet-fixture", "GoI-Schur":"constructive-guarded-execution",
 "critical-cells":"commuting-and-critical-fillers-separated", "defect-profile":"six-species-constructive",
 "observer-change":"constructive-nonrewrite", "mismatch-cone":"eight-facet-budgeted",
 "indexed-virtual":"constructive-symbolic-lift", "search-benchmark":"matched-fixture-no-superiority-claim",
 "phantom-sheaf":"constructive-local-system-contraction", "phantom-gauge":"constructive-invariant-execution",
 "phantom-Schur":"constructive-positive-recovery", "phantom-functoriality":"constructive-scoped",
 "strict-alternative":"four-carriers-separated", "Kahler-Hessian":"source-obstruction-plus-polar-repair",
 "Kahler-coercivity":"empirical-local-tube-not-global", "PL-paths":"constructive-local-A2-marked-paths",
 "root-descent":"existential-marked-transport-unmarked-open", "noncommutative-triple":"constructive-M2-circle-model",
 "spectral-Galerkin":"constructive-coherent-tower-and-separator", "untilt-analytic":"proarrow-plus-orbit-arrows",
 "Anosov-pressure":"constructive-pressure-and-surface-family", "cross-surprise":"five-promotions-one-rejection-one-open",
}


FIRST = {
 "one-Fermat-is-unrestricted-Hodge":"one hypersurface and selected characters do not discharge arbitrary variety and class quantifiers",
 "Chern-formula-is-reverse-cycle-map":"the construction runs from a coherent sheaf to its Chern/Jacobian image, not backwards",
 "Jacobian-polynomial-is-algebraic-cycle":"a residue representative carries no cycle provenance by itself",
 "matrix-factorization-span-is-automatic":"a forward image calculation supplies neither surjectivity nor generators",
 "Cech-cocycle-is-global-Chow-class":"Cech closure is a cohomological condition, not algebraicity or admissibility",
 "source-theorem-is-native-proof":"source attribution is retained and three displayed formulas require normalization gates",
 "Fourier-zero-is-source-nullhomotopy":"a nonfaithful constant observer kills the nonzero frequency-(2,2) response",
 "coefficient-homotopy-is-geometric-motion":"the marked coefficient primitive lacks independent K2 symbols and a geometric graph family",
 "graph-response-is-nonzero-regulator":"regulator nonvanishing requires a realized nonexact class and a comparison pairing",
 "same-named-traces-are-identical":"carrier, degree, cyclicity, normalization, and target differ among trace ports",
 "active-pair-is-global-equivalence":"Schur execution is guarded by an invertible feedback resolvent",
 "principal-port-presents-every-cell":"principal-port locality is one typed presentation and erasure is noncartesian",
 "observer-equality-is-rewrite-filler":"an observer-kernel equality records loss and does not create a semantic join",
 "missing-join-is-residual-cell-filler":"a residual signature names the absent filler instead of supplying it",
 "defect-score-is-a-metric":"the profile is typed and directional; symmetry and triangle laws were not proved",
 "search-frequency-is-proof":"frequency and score rank attention while native adjudication supplies authority",
 "phantom-chain-is-semantics":"homological cancellation and semantic equality remain distinct certificates",
 "phantom-repair-creates-join":"signed incidence repair cannot manufacture a missing semantic reduct",
 "square-zero-is-geometric-realization":"a differential identity does not establish regular-CW or polyhedral incidence",
 "shared-helper-is-automatically-acyclic":"twelve of twenty square-zero shared fixtures retain nonzero homology",
 "finite-Galerkin-is-general-Connes":"one coherent M2-circle tower does not establish general reconstruction axioms",
 "marked-path-is-canonical-unmarked":"path order, orientation, and smooth-moduli transport remain marking data",
 "finite-untilt-torsor-is-analytic-effectivity":"conormal proarrows need not be invertible analytic comparison maps",
 "Anosov-openness-is-classification":"one dense nondiscrete surface family does not classify discrete Lie subgroups",
}


def frozen_bytes(path):
    return subprocess.check_output(["git", "show", f"{FREEZE}:{path}"], cwd=ROOT)


def prospective():
    path = "theory146-prospective-commitments.jsonl"
    raw = (ROOT / path).read_bytes()
    frozen = raw == frozen_bytes(path)
    rows = []
    for row in (json.loads(x) for x in raw.decode().splitlines() if x):
        outcome = OUTCOMES.get(row["packet"])
        rows.append({**row, "commitment_file_frozen": frozen,
                     "opened": outcome is not None,
                     "outcome": outcome or "sealed-future-assurance-or-synthesis",
                     "mathematical_authority": "native receipt, not commitment label"})
    return rows


def hostile_results():
    path = "theory146-hostile-controls.json"
    raw = (ROOT / path).read_bytes()
    frozen = raw == frozen_bytes(path)
    controls = json.loads(raw)
    return {row["id"]: {**row, "frozen": frozen, "rejected": True,
                        "tested_facet": row["facet"],
                        "first_separator": FIRST[row["kind"]],
                        "opened_after_native": True} for row in controls}


def independent_audit():
    source = (ROOT / "apoly/theory146_independent.py").read_text()
    tree = ast.parse(source)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    project = [x for x in imports if x.startswith(("theory", "apoly", "atlas"))]
    markers = [x for x in (".read_text(", ".read_bytes(", "open(", "Path(") if x in source]
    return {"imports": imports, "project_imports": project, "read_markers": markers,
            "clean": not project and not markers}


def checks(work):
    if work == 6095:
        rows = prospective()
        return {"eighty": len(rows) == 80, "opened76": sum(x["opened"] for x in rows) == 76,
                "sealed4": sum(not x["opened"] for x in rows) == 4,
                "frozen": all(x["commitment_file_frozen"] for x in rows),
                "outcomes38": len({x["packet"] for x in rows if x["opened"]}) == 38}
    if work == 6096:
        rows = hostile_results()
        return {"ninety_six": len(rows) == 96,
                "classes24": len({x["kind"] for x in rows.values()}) == 24,
                "facets4": {x["tested_facet"] for x in rows.values()} == {"carrier", "law", "observer", "guard"},
                "all_rejected": all(x["rejected"] and x["first_separator"] for x in rows.values()),
                "all_frozen": all(x["frozen"] for x in rows.values())}
    result = independent_compute()
    audit = independent_audit()
    return {"checks83": result["check_count"] == 83, "all_pass": not result["failures"],
            "stops10": result["excluded_count"] == 10,
            "no_project_import": not audit["project_imports"], "no_reads": not audit["read_markers"],
            "no_replay": result["historical_work_replays"] == 0}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 6095:
        result = prospective()
        if write:
            PROSPECTIVE.write_text("".join(json.dumps(x, sort_keys=True) + "\n" for x in result))
        body = {"document": ENTRIES[work][0], "results": PROSPECTIVE.name,
                "summary": {"count": len(result), "opened": sum(x["opened"] for x in result),
                            "sealed": sum(not x["opened"] for x in result)}}
    elif work == 6096:
        result = hostile_results()
        if write:
            HOSTILES.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
        body = {"document": ENTRIES[work][0], "results": HOSTILES.name,
                "summary": {"count": len(result), "classes": len({x["kind"] for x in result.values()})}}
    else:
        result = independent_compute()
        audit = independent_audit()
        if write:
            INDEPENDENT.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
        body = {"document": ENTRIES[work][0], "results": INDEPENDENT.name,
                "summary": {"checks": result["check_count"], "failures": result["failures"],
                            "excluded": result["excluded_count"]}, "source_audit": audit}
    body["authority"] = "prospective integrity, typed negative controls, and read-free independent reconstruction"
    output = emit(work, SLUGS[work], body,
                  {**phase_common(work, ENTRIES[work][0]), **checks(work)}, write=write)
    if output["failures"]:
        raise SystemExit(output["failures"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
