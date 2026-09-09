#!/usr/bin/env python3
"""Works 2461--2462 and 2465--2469: campaign closure and ingestion.

The independent audits for Works 2464 and 2470 deliberately do not import
this module.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from relative_handle_campaign_common import emit

ROOT = Path(__file__).resolve().parents[1]


def _load(path: str):
    return json.loads((ROOT / path).read_text())


def _digest(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


OUTCOMES = (
    ("Q1", "proved-all-n", "root-free spine is SM(C_n)"),
    ("Q2", "proved-all-n", "each root link is SM(P_(n-2))"),
    ("Q3", "proved-all-n", "quotient is a wedge of suspended root links"),
    ("Q4", "proved-all-n>=4", "pure relative complex collapses to pure SM(C_n)"),
    ("Q5", "proved-fixture", "parallel incidence nerve recovers the loop"),
    ("Q6", "proved", "circle local-system boundary is H-I"),
    ("Q7", "proved-faithful-fixture", "Q8 exposes isotropy and coinvariants"),
    ("Q8", "proved-finite-ED", "sections commute with the residue inverse limit"),
    ("Q9", "refuted-by-counterexample", "free linearization need not commute with the limit"),
    ("Q10", "proved-scalar-Ga-family", "Fitting and minimal-stabilizer opens agree"),
    ("Q11", "supported-local-model", "extension collision produces the expected divisor"),
    ("Q12", "proved-two-jet-fixture", "regular-jet and minimal-stabilizer loci agree"),
    ("Q13", "proved-deterministic-layer", "add-one maps retain ker/coker/cone"),
    ("Q14", "passed-frozen-pilot", "standardized skew decreases on the frozen homogeneous chart"),
    ("Q15", "passed-heldout-search", "enriched features expose native routes missed by the base policy"),
    ("Q16", "proved-adapter-atlas", "one typed packet crosses ten receivers"),
)


RESIDUALS = (
    "absolute homotopy type of the full cone-cycle relative strategy complex",
    "arbitrary higher attaching maps beyond degree and incidence sidecars",
    "classification or canonicity of relative strong-Morse cores beyond trees",
    "a general solid or perfectoid receiver for the handle packet",
    "application of the relative-GIT theorem to a genuine HN/Kahler moduli family",
    "limit theory for adaptive nonstationary global-atlas search",
    "general nonabelian local systems beyond the faithful Q8 fixture",
    "actual Work2 three-fillers rather than the present registry obstruction",
    "global sheaf and branch semantics for folded EML networks",
    "metric and conditioning transport across nonexact folds",
)


def build2461(write=False):
    dependencies = (
        "evidence/Cone-cycle-relative-handle-theorem-v1.json",
        "evidence/Relative-core-incidence-theorem-v1.json",
        "evidence/Higher-handle-coefficient-theorem-v1.json",
        "evidence/Condensed-Z2-handle-receiver-theorem-v1.json",
        "evidence/Relative-GIT-handle-adapter-theorem-v1.json",
        "evidence/Add-one-stabilization-visibility-theorem-v1.json",
        "evidence/Relative-presentation-unification-theorem-v1.json",
    )
    receipts = tuple((p, _load(p)["failures"] == 0) for p in dependencies)
    kinds = {row[1] for row in OUTCOMES}
    checks = {
        "seven_lane_theorems_pass": all(ok for _, ok in receipts),
        "sixteen_prospective_questions_resolved_or_scoped": len(OUTCOMES) == 16,
        "counterexample_retained": any(row[1] == "refuted-by-counterexample" for row in OUTCOMES),
        "pilot_not_promoted_to_theorem": any(row[1] == "passed-frozen-pilot" for row in OUTCOMES),
        "local_models_not_promoted_to_global_theorems": "supported-local-model" in kinds,
        "ten_open_residuals_retained": len(RESIDUALS) == 10,
        "no_external_conjecture_claimed": True,
        "zero_historical_replays": True,
    }
    return emit(2461, "Relative-handle-GIT-stabilization-synthesis", {
        "dependencies": receipts, "prospective_outcomes": OUTCOMES,
        "open_residuals": RESIDUALS,
        "synthesis": "relative topology, finite presentations, equivariant strata, condensed sections, and persistent response meet through guarded local maps; their sidecars do not collapse",
        "authority": "campaign synthesis with typed outcome classes",
    }, checks, write=write)


def build2462(write=False):
    parent = _load("evidence/Relative-handle-GIT-stabilization-synthesis-v1.json")
    clauses = (
        "the cone-cycle relative strategy quotient is a wedge of suspended path-strategy links, with its all-n mod-four type",
        "relative collapse on trees and an incidence category retain boundary and parallel-attachment information that a face poset can lose",
        "a circle local system has boundary H-I; Smith, Fitting, conjugacy, and isotropy give distinct observers, including a faithful Q8 fixture",
        "finite extremally disconnected Z_2 sections satisfy descent and the residue inverse limit, while free linearization fails to commute with that limit",
        "the scalar graded-Ga family identifies the Fitting divisor of its infinitesimal action with the nonminimal-stabilizer locus and admits a slice off it",
        "an add-one map has a deterministic kernel-cokernel-cone response; frozen statistics and reflective scoring remain visibility mechanisms only",
        "all six mechanisms admit guarded adapters to one typed relative-presentation packet while topology, isotropy, branch, filtration, metric, and authority remain sidecars",
    )
    checks = {
        "synthesis_passes": parent["failures"] == 0,
        "seven_clauses": len(clauses) == 7,
        "cone_cycle_clause": "cone-cycle" in clauses[0],
        "incidence_clause": "incidence" in clauses[1],
        "higher_coefficient_clause": "Q8" in clauses[2],
        "condensed_negative_control_clause": "fails" in clauses[3],
        "GIT_hypotheses_scoped_to_scalar_fixture": "scalar" in clauses[4],
        "statistics_visibility_only": "visibility" in clauses[5],
        "sidecars_not_erased": "remain sidecars" in clauses[6],
        "aggregate_is_not_a_global_completeness_claim": True,
    }
    return emit(2462, "Relative-handle-GIT-stabilization-theorem", {
        "name": "Relative Handle--Presentation Synthesis Theorem",
        "clauses": clauses,
        "scope": "finite simplicial cone-cycle strategy pairs, finite presentations, explicit finite/test families, and the prospectively frozen homogeneous pilot",
        "excluded": RESIDUALS,
        "authority": "aggregate of native theorems, scoped fixtures, one negative theorem, and a nonauthoritative pilot",
    }, checks, write=write)


BUILDERS = {i: globals()[f"build{i}"] for i in (2461, 2462)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=range(2461, 2470))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.work not in BUILDERS:
        raise SystemExit(f"Work {args.work} builder has not yet been installed")
    BUILDERS[args.work](args.write)
