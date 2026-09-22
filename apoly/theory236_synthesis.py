#!/usr/bin/env python3
"""Guarded synthesis boundary for Theory 236."""
from __future__ import annotations

import argparse
import json

from theory236_common import ROOT, file_digest, finalize_panel, load, seal, write_json


def build(write=False):
    paths = ("theory236-governance.json", "theory236-response.json", "theory236-arithmetic.json",
             "theory236-dynamics.json", "theory236-trajectories.json", "theory236-trajectory-policy.json",
             "theory236-corpus.json", "theory236-halo.json", "theory236-search.json",
             "theory236-adjudication.json", "theory236-lean-build-receipt.json",
             "theory236-independent-reconstruction.json", "theory236-replay.json", "theory236-review.json")
    inputs = {path: load(path)["digest"] for path in paths}
    discoveries = [
        "deck translations act on every finite response jet by a unipotent Pascal representation",
        "degree-zero integer-exponent values can descend while every positive response order retains deck data",
        "shared and unfolded EML computations agree on finite jets while differing in occurrence provenance",
        "a guard-complete bounded AKS packet matches primality through 200",
        "the old single polynomial fold is exactly an odd base-two Fermat shadow",
        "341, 561, and 645 are exact hostile passers for that one-fold shadow",
        "full residue-monoid idempotents are counted by two to the number of distinct prime divisors",
        "every nontrivial residue idempotent produces a coprime gcd factor pair",
        "CRT valuations and surviving unit orders determine power-map tails and periods",
        "a power orbit reaches its support idempotent exactly under the surviving-order smoothness condition",
        "unit-only dynamics erases precisely the nonunit idempotents useful for factorization",
        "full-digit append automata are strongly connected, aperiodic, and uniformly stationary",
        "append transfer on Fourier characters is a weighted frequency functional graph",
        "its characteristic polynomial factors into a Perron root, tree zeroes, and cycle roots of unity",
        "append reversibility is equivalent to m dividing b-1, b, or b+1",
        "the characteristic polynomial alone does not control nonnormal pseudospectral amplification",
        "quotient-walk path lift counts multiply from increment-fibre counts",
        "conditional entropy separates static kernel size from dynamic information loss",
        "U(Z/27) maps to U(Z/9) with order 531441 and uniform fibre 81",
        "cyclotomic two-adic valuations extract 11 from the Fermat pseudoprime 341",
        "the cyclotomic observer is neither a standalone prime test nor efficient factorization",
        "full integral-circulant spectra retain divisor data that spectral radius erases",
        "the truncated six-generator CDGA separates native quotient filling from flexible replacement",
        "centered perturbations need not lie in the typed policy tangent space",
        "a difference observer can transfer between direct and semidirect laws without identifying those laws",
        "306 adjudicated trajectories yield 1108 eligible historical construction steps over 368 rules",
        "structural policy ranking improves retrospective top-five recall but not top-one accuracy",
        "an exact bounded extraction oracle exposes cost regret two in one of eight learned decoders",
    ]
    consequences = [
        "response order becomes an explicit axis of fold exactness",
        "folded EML can preserve analytic jets while a separate occurrence map preserves sharing semantics",
        "factorization now has three complementary guarded observers: AKS congruences, monoid idempotents, and cyclotomic valuations",
        "none of those observers removes the complexity of producing its decisive witness",
        "directed spectral search must retain functional cycles and a separate pseudospectral debt",
        "entropy and multiplicity become independent typed fold coordinates",
        "finite congruence stages can guide a discrete-Lie receiver without pretending to be its chain functor",
        "multiplicity-aware spectral measures should become first-class atlas coordinates",
        "native filler questions can be tested by strictification witnesses rather than only by vanishing observers",
        "learned search needs tangent/admissibility guards in addition to grammar typing",
        "anti-unification may propose schemas under isomorphism but cannot deduplicate under arbitrary homomorphism",
        "bounded exact extraction provides a meaningful optimizer benchmark independent of theorem truth",
        "the corrected derived K(pi) square is now a sharply typed condensed-perfectoid successor",
        "the parahoric bridge is correctly shaped as a residual-carrying span",
        "the atlas can learn where to look while manual receiver-local mathematics remains the sole promotion boundary",
        "the recurrent ML lane is justified as a modest shadow reranker, not yet as a self-training discovery engine",
    ]
    successors = [
        "prospective frozen-deck utility evaluation across at least two campaigns",
        "larger unpruned exact extraction clients and explicit policy regret",
        "finite-unary isomorphism-guarded rule anti-unification",
        "typed tangent projection for policy proposals",
        "resolvent and pseudospectral bounds for append transfers",
        "general finite-commutative-monoid power dynamics",
        "complexity comparison for idempotent and cyclotomic witness production",
        "correction-sensitive derived K(pi) solid comparison",
        "U(Z/27) congruence-residual affine-flag chain span",
        "parahoric character trace as a chain-level verifier",
        "flat higher-response local systems constructed from EML jets",
        "multiplicity-aware spectral coordinate promotion",
        "additional Work2 strictification versus flexible-replacement clients",
        "same-object off-diagonal Kähler response adapter",
        "filtered period and rational cycle-class Hodge adapters",
        "continued blind halo, read-only corpus, Lean, reconstruction, and manual adjudication",
    ]
    result = seal({"schema": "Theory236-synthesis-v1", "inputs": inputs,
                   "documents": {"theory": {"path": "theory-236.md", "sha256": file_digest("theory-236.md")},
                                 "roadmap": {"path": "theory236-roadmap-update.md", "sha256": file_digest("theory236-roadmap-update.md")}},
                   "discoveries": discoveries, "consequences": consequences,
                   "successor_frontier": successors,
                   "central_theorem": "typed fold semantics decomposes into descended values and functorial fibre responses; a learned policy may rank guarded constructions of those responses but cannot change their types, residuals, native-realization debt, or authority",
                   "status": "Theory236 closes its exact, learned, corpus, benchmark, formal, and reconstruction-local scope while retaining every global receiver debt",
                   "hard_benchmark_discharges": 0, "historical_work_replays": 0,
                   "automatic_promotions": 0, "RL_enabled": False})
    checks = {"fourteen_inputs": len(inputs) == 14,
              "twenty_eight_discoveries": len(discoveries) == 28,
              "sixteen_consequences": len(consequences) == 16,
              "sixteen_successors": len(successors) == 16,
              "documents_pinned": all(len(row["sha256"]) == 64 for row in result["documents"].values()),
              "review_green": load("theory236-review-computation-panel.json")["failures"] == 0,
              "zero_hard_discharges": result["hard_benchmark_discharges"] == 0,
              "zero_replays_promotions_RL": result["historical_work_replays"] == result["automatic_promotions"] == 0 and not result["RL_enabled"]}
    panel = finalize_panel({"schema": "Theory236-synthesis-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-synthesis.json", result)
        write_json(ROOT / "theory236-synthesis-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "discoveries": len(result["discoveries"]),
                      "consequences": len(result["consequences"]), "successors": len(result["successor_frontier"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
