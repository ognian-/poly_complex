#!/usr/bin/env python3
"""Guarded synthesis boundary for Theory 235."""
from __future__ import annotations

import argparse
import json

from theory235_common import ROOT, file_digest, finalize_panel, load, seal, write_json


def build(write=False):
    inputs = {path: load(path)["digest"] for path in (
        "theory235-governance.json", "theory235-base-cycle.json",
        "theory235-frontier.json", "theory235-corpus.json", "theory235-halo.json",
        "theory235-search.json", "theory235-adjudication.json",
        "theory235-lean-build-receipt.json", "theory235-independent-reconstruction.json",
        "theory235-replay.json", "theory235-review.json")}
    discoveries = [
        "modular powers have a canonical base-primary transient followed by a coprime order cycle",
        "pure cyclicity occurs exactly when the base is a unit modulo the modulus",
        "digit occurrences fold exactly into a finite tail and phase-multiplicity vector",
        "integer-exponent EML values forget logarithm sheets while exponent-direction jets retain them",
        "the first exponent response is an additive logarithm-deck cocycle",
        "carry normalization is a local coherence relation preserving positional evaluation",
        "direct, Horner, and branch-aware analytic digit evaluations agree on their common domain",
        "uniform stationarity of a residue automaton does not imply reversibility",
        "cyclic Fourier modes diagonalize exponent phase shifts but not arbitrary append transfers",
        "cross-base graph homology is killed by native comparison triangles and a tetrahedron",
        "one cyclic polynomial fold has explicit composite passers 341, 561, and 645",
        "syndrome fibres carry N[t]-valued weight responses invisible to Boolean support",
        "static fibre multiplicity and entropy-rate loss are independent even under strong lumpability",
        "a hidden kernel increment yields exactly two-fifths bit per step of lost entropy",
        "the Bernoulli entropy Fenchel gap is exactly a KL residual",
        "U(F3) has a connected simple-root Cayley graph of diameter six",
        "U(Z/9) gives a uniform 81-fold first congruence lift of U(F3)",
        "the Hermite collision response is the anti-invariant line of the A1 family with monodromy minus one",
        "the A1 block lifts the response rank profile 343 to 342 to 343",
        "one split-octic plane matrix factorization now has an exact Clifford square and fixed grading window",
        "the formal 24-periodic dg orbit is sharply separated from a native spherical receiver",
        "the elliptic order-two DB character has a native chain with boundary and half-period",
        "the universal K(pi) special fibre retains its degree-one Tor class",
        "multiplicative automatic sequences impose a one-prime firewall on valuation response",
    ]
    consequences = [
        "fold exactness must be indexed by observer and response order",
        "EML branch semantics now interacts directly with arithmetic digit folds",
        "object-per-dimension gains a clean separation between chain degree and exponent filtration",
        "factorization search gains both a cyclic-polynomial client and a hard pseudoprime boundary",
        "higher cells distinguish presentation cycles from intrinsic cross-chart obstructions",
        "automata search must retain direction, multiplicity, and pathwise entropy response",
        "response completion is a schema with carrier-specific coefficient laws, not a universal scalar",
        "the Bellman-spectral intersection has a canonical local dual object and a named remaining comparison",
        "the discrete-Lie line advances from an order count to a congruence action with root geometry",
        "the classical-Hodge line gains a genuine local vanishing-cycle object but no cycle-class discharge",
        "the categorical-Kähler line gains a formal receiver and a precise spherical-monad falsifier",
        "the condensed-perfectoid line gains a universal K(pi) port and a matching guarded source theorem",
        "the corpus observatory produced exact surprises rather than merely topical recommendations",
        "recursive search can now request native receiver tests and preserve blocked maps as typed holes",
    ]
    successors = [
        "higher deck-valued EML jets under nested folds",
        "complete guarded AKS packet",
        "power-map dynamics for monoids with zero and CRT idempotents",
        "directed automata SCC, path-series, and pseudospectral layer",
        "general static-multiplicity versus entropy-response theorem",
        "Courtade--Kumar local residual identification",
        "second parahoric congruence stage and equivariant chain map",
        "rational A1 cycle-class comparison and rank-343 transport",
        "global convention-fixed Orlov family",
        "spherical matrix-monad audit of the periodic receiver",
        "double-DB filtered regulator square",
        "completed almost-solid K(pi) base change",
        "Hermite--Lucas phase language with guarded aperiodic memory",
        "continued blind halo, corpus observatory, recursive search, and formal kernels",
    ]
    result = seal({
        "schema": "Theory235-synthesis-v1", "inputs": inputs,
        "documents": {"theory": {"path": "theory-235.md", "sha256": file_digest("theory-235.md")},
                      "roadmap": {"path": "theory235-roadmap-update.md", "sha256": file_digest("theory235-roadmap-update.md")}},
        "discoveries": discoveries, "consequences": consequences,
        "successor_frontier": successors,
        "central_theorem": "a base-cycle fold can be exact on values while a deck, multiplicity, entropy, vanishing, or Tor response remains on its fibres; compositional use requires retaining that response in its native coefficient law",
        "status": "Theory235 closes its finite, formal, corpus, search, and publication-local scope while retaining fourteen explicit native successor inputs",
        "hard_benchmark_discharges": 0, "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "eleven_inputs": len(inputs) == 11,
        "twenty_four_discoveries": len(discoveries) == 24,
        "fourteen_consequences": len(consequences) == 14,
        "fourteen_successors": len(successors) == 14,
        "documents_pinned": all(len(row["sha256"]) == 64 for row in result["documents"].values()),
        "review_green": load("theory235-review-computation-panel.json")["failures"] == 0,
        "zero_hard_discharges": result["hard_benchmark_discharges"] == 0,
        "zero_replays": result["historical_work_replays"] == 0,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-synthesis.json", result)
        write_json(ROOT / "theory235-synthesis-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "discoveries": len(result["discoveries"]),
                      "consequences": len(result["consequences"]),
                      "successors": len(result["successor_frontier"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
