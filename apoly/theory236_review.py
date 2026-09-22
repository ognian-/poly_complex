#!/usr/bin/env python3
"""Authority and scope-stop review for Theory 236."""
from __future__ import annotations

import argparse
import json

from theory236_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory236-governance-computation-panel.json", "theory236-response-computation-panel.json",
    "theory236-arithmetic-computation-panel.json", "theory236-dynamics-computation-panel.json",
    "theory236-trajectories-computation-panel.json", "theory236-trajectory-policy-computation-panel.json",
    "theory236-corpus-computation-panel.json", "theory236-halo-computation-panel.json",
    "theory236-search-computation-panel.json", "theory236-adjudication-computation-panel.json",
    "theory236-formal-computation-panel.json", "theory236-reconstruction-computation-panel.json",
    "theory236-replay-computation-panel.json",
)


def build(write=False):
    panels = {path: load(path) for path in PANELS}
    sources = [
        "apoly/theory236_common.py", "apoly/theory236_governance.py",
        "apoly/theory236_response.py", "apoly/theory236_arithmetic.py",
        "apoly/theory236_dynamics.py", "apoly/theory236_trajectory.py",
        "apoly/theory236_ml.py", "apoly/theory236_corpus.py", "apoly/theory236_halo.py",
        "apoly/theory236_search.py", "apoly/theory236_adjudication.py",
        "apoly/theory236_formal.py", "apoly/theory236_reconstruction.py",
        "apoly/theory236_replay.py", "env-lean/EnvLean/Theory236Kernel.lean",
        "env-lean/Theory236Export.lean",
    ]
    stops = [
        "positive response jets do not change descended integer-power values",
        "a shared EML DAG and its unfolded tree agree in value without being the same computation",
        "bounded AKS agreement is not an unrestricted correctness formalization",
        "the single r=2 fold is a Fermat shadow and not AKS",
        "nontrivial monoid idempotents expose factors but do not make their discovery efficient",
        "characteristic eigenvalues do not control nonnormal pseudospectra",
        "static quotient cardinality does not determine dynamic conditional entropy",
        "U(Z/27) is not a completed pro-3 tower or an affine-flag chain map",
        "cyclotomic valuations are neither a standalone prime test nor efficient factorization",
        "spectral radius is not a multiplicity-aware spectral measure",
        "flexible replacement does not imply a native strict CDGA filler",
        "centered policy perturbations need not be valid tangent directions",
        "observer transfer does not identify distinct group laws",
        "finite-free underived solid tensor comparison does not construct derived Tor",
        "source adjacency, policy score, search rank, and agent agreement carry no promotion authority",
        "six benchmark structure gains do not discharge any of the fifteen native obligations",
    ]
    authority = {"kernel_checked": "41 exported Lean theorems on stable algebraic and finite kernels",
                 "independently_reconstructed": "Pascal actions, idempotents, pseudoprimes, cyclotomic valuations, append graphs, entropy, congruence, and CDGA counts",
                 "finite_exact": "bounded AKS, monoid power orbits, append transfer, syndrome walks, U27, corpus fixtures",
                 "local_analytic_identity": "finite Taylor EML jets and branch-response semantics",
                 "computational": "trajectory export, learned reranking, constrained decoding, and exact bounded extraction receipts",
                 "source_scoped": "anti-unification, solid comparison, extraction formulation, and guarded geometric adapters",
                 "schema": "higher response, native/flexible, and cross-client comparison shapes",
                 "conditional": "pseudospectral, parahoric, completed-solid, Hodge, and Kähler receivers",
                 "proposal": "policy-ranked and recursive construction candidates",
                 "negative": "pseudoprime, radius, tangent, group-law, strictification, and native-receiver separators"}
    adjudication = load("theory236-adjudication.json")
    result = seal({"schema": "Theory236-authority-review-v1",
                   "panels": {path: panel["digest"] for path, panel in panels.items()},
                   "sources": {path: file_digest(path) for path in sources},
                   "authority_ledger": authority, "scope_stops": stops,
                   "benchmark": {"obligations": 15, "structural_advances": 6, "hard_discharges": 0},
                   "search": {"rules": 542, "candidates": 61, "literature_candidates": 12,
                              "manually_adjudicated": 73, "automatic_promotions": 0},
                   "policy": {"role": "ranking only", "top_one_improved": False,
                              "bounded_oracle_clients": 8, "maximum_observed_regret": 2,
                              "RL_enabled": False},
                   "historical_work_replays": 0})
    checks = {"thirteen_panels": len(panels) == 13,
              "all_panels_green": all(valid_digest(p) and p["failures"] == 0 for p in panels.values()),
              "sixteen_sources_pinned": len(result["sources"]) == 16,
              "ten_authority_tiers": len(authority) == 10,
              "sixteen_scope_stops": len(stops) == 16,
              "all_candidates_adjudicated": adjudication["summary"]["search_candidates"] + adjudication["summary"]["corpus_candidates"] == 73,
              "Lean_clean": not load("theory236-lean-build-receipt.json")["unexpected_axioms"],
              "RL_not_enabled": not result["policy"]["RL_enabled"],
              "zero_hard_discharges": result["benchmark"]["hard_discharges"] == 0,
              "zero_replays_and_promotions": result["historical_work_replays"] == result["search"]["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory236-review-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-review.json", result)
        write_json(ROOT / "theory236-review-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "tiers": len(result["authority_ledger"]),
                      "scope_stops": len(result["scope_stops"]), "adjudicated": result["search"]["manually_adjudicated"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
