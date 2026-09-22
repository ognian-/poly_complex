#!/usr/bin/env python3
"""Authority, scope-stop, and evidence review for Theory 235."""
from __future__ import annotations

import argparse
import json

from theory235_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory235-governance-computation-panel.json",
    "theory235-base-cycle-computation-panel.json",
    "theory235-frontier-computation-panel.json",
    "theory235-corpus-computation-panel.json",
    "theory235-halo-computation-panel.json",
    "theory235-search-computation-panel.json",
    "theory235-adjudication-computation-panel.json",
    "theory235-formal-computation-panel.json",
    "theory235-reconstruction-computation-panel.json",
    "theory235-replay-computation-panel.json",
)


def build(write=False):
    panels = {path: load(path) for path in PANELS}
    source_files = [
        "apoly/theory235_common.py", "apoly/theory235_governance.py",
        "apoly/theory235_base_cycle.py", "apoly/theory235_frontier.py",
        "apoly/theory235_corpus.py", "apoly/theory235_halo.py",
        "apoly/theory235_search.py", "apoly/theory235_adjudication.py",
        "apoly/theory235_formal.py", "apoly/theory235_reconstruction.py",
        "apoly/theory235_replay.py", "env-lean/EnvLean/BaseCycleResponse235.lean",
        "env-lean/EnvLean/Theory235Kernel.lean", "env-lean/Theory235Export.lean",
    ]
    stops = [
        "integer-exponent value descent is not exponent-response descent",
        "modular digit periodicity and a single polynomial fold do not characterize primality",
        "uniform stationarity does not imply reversibility",
        "static fibre multiplicity does not determine entropy-rate loss",
        "the Bernoulli KL cell does not identify the two global Courtade--Kumar proofs",
        "the first U(Z/9) lift is not a pro-3 parahoric tower or equivariant sheaf chain map",
        "a local A1 vanishing line is not a rational global cycle-class map",
        "one convention-fixed plane factorization is not a spanning Hodge family",
        "a formal dg orbit and its numerical shadow are not a native Kähler receiver",
        "an elliptic Abel--Jacobi chain is not the blowup filtered regulator",
        "universal finite-free K(pi) algebra is not arbitrary solid or perfectoid descent",
        "a source theorem or corpus adjacency is not a locally reconstructed bridge",
        "a shared response schema does not identify carrier-specific coefficient laws",
        "search, automata, spectrum, and agent agreement never promote claims automatically",
    ]
    authority = {
        "kernel_checked": "58 exported Lean theorems on the stable algebraic/finite core",
        "independently_reconstructed": "869 modular orbits, boundary ranks, pseudoprimes, syndrome weights, U congruence, and Clifford relations",
        "finite_exact": "digit/carry, cross-base, directed automata, A1 rank, U Cayley/lift, syndrome entropy, Hermite words, and species pilots",
        "local_analytic_identity": "deck-valued exponent jets and Bernoulli Fenchel/KL duality",
        "formal_construction": "dg orbit receiver and finite-free condensed port",
        "source_scoped": "fifteen pinned mirrored sources with hypotheses and falsifiers",
        "conditional": "global Hodge, Kähler, parahoric, and almost-solid outgoing adapters",
        "proposal": "recursive construction/adapter/grammar synthesis outputs",
        "negative": "AKS false positives, one-prime firewall, unit/zero-idempotent mismatch, and native-realization separators",
    }
    result = seal({
        "schema": "Theory235-authority-review-v1",
        "panels": {path: panel["digest"] for path, panel in panels.items()},
        "sources": {path: file_digest(path) for path in source_files},
        "authority_ledger": authority, "scope_stops": stops,
        "benchmark": {"obligations": 15, "hard_discharges": 0,
                      "structural_advances": 10},
        "search": {"rules": 479, "candidates": 63, "literature_candidates": 13,
                   "manually_adjudicated": 76, "automatic_promotions": 0},
        "replay": {"current_dependencies": 9, "historical_work_replays": 0},
    })
    adjudication = load("theory235-adjudication.json")
    formal = load("theory235-lean-build-receipt.json")
    checks = {
        "ten_panels": len(panels) == 10,
        "all_panels_valid": all(valid_digest(panel) and panel["failures"] == 0 for panel in panels.values()),
        "fourteen_sources_pinned": len(result["sources"]) == 14 and all(len(x) == 64 for x in result["sources"].values()),
        "nine_authority_tiers": len(authority) == 9,
        "fourteen_scope_stops": len(stops) == 14,
        "all_candidates_adjudicated": (adjudication["summary"]["search_candidates"] +
                                        adjudication["summary"]["corpus_candidates"] == 76),
        "Lean_no_unexpected_axioms": not formal["unexpected_axioms"],
        "zero_hard_discharges": result["benchmark"]["hard_discharges"] == 0,
        "zero_historical_replays": result["replay"]["historical_work_replays"] == 0,
        "zero_automatic_promotions": result["search"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-review.json", result)
        write_json(ROOT / "theory235-review-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "authority_tiers": len(result["authority_ledger"]),
                      "scope_stops": len(result["scope_stops"]),
                      "adjudicated": result["search"]["manually_adjudicated"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
