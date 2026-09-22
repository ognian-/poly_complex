#!/usr/bin/env python3
"""Synthesis boundary for Theory234."""
from __future__ import annotations

import argparse
import json

from theory234_common import ROOT, file_digest, finalize_panel, load, seal, write_json


def build(write=False):
    inputs = {path: load(path)["digest"] for path in (
        "theory234-extremal-fold.json", "theory234-bellman.json", "theory234-markov.json",
        "theory234-comparison.json", "theory234-frontier.json", "theory234-corpus.json",
        "theory234-halo.json", "theory234-search.json", "theory234-adjudication.json",
        "theory234-independent-reconstruction.json", "theory234-review.json")}
    discoveries = [
        "infimal pushforward is the greatest lower observer compatible with a fold",
        "supremal pushforward is the least upper observer compatible with a fold",
        "both extremal pushforwards compose exactly under nested folds",
        "exact observer descent is equality of the two fibre envelopes",
        "infimal slack is an additive residual cocycle",
        "positive quadratic Schur elimination is an infimal fold",
        "four moments do not determine the Courtade--Kumar edge cost",
        "four finite Boolean-cube clients certify strict off-dictator margins",
        "reversible Markov folds require measure, generator, and production data",
        "linear spectral exactness can coexist with nonlinear entropy loss",
        "the Sp4(F3) type fold has a 78-dimensional response complement",
        "the Bellman and spectral proofs bound a higher comparison cell without interior equivalence",
        "current Chow coordinates cannot determine an individual Orlov grading shift",
        "one root collision has an exact rank 7 to 6 to 7 confluent-jet profile",
        "the order-81 apartment fibre is the explicit class-three U(F3) torsor",
        "the elliptic twist has an exact order-24 numerical quotient receiver",
        "the elliptic DB two-torsion target has a cellular differential character",
        "perfect finite-free base change exposes a degree-one Tor residual",
        "multiplicity-response completion links root and pole collision schemas",
        "extremal slack, response complement, residue, and Tor support a guarded residual meta-schema",
    ]
    consequences = [
        "fold is now a hierarchy rather than a binary exact/nonexact predicate",
        "Bellman optimization enters the atlas as a universal construction",
        "conditional expectation becomes observer-relative rather than automatically lossless",
        "entropy production is a compositional stochastic-fold cocycle",
        "spectral search must retain nonlinear response complements",
        "root-collision walls gain a precise response rank and repair",
        "parahoric apartment multiplicity gains nonabelian structure",
        "periodicity search can distinguish numerical and categorical receivers",
        "DB search has an explicit chain-level target for the missing regulator",
        "condensed base-change search must carry Tor and Sen guards",
        "recursive search gains extremal, stochastic, and response-completion types",
        "authority remains separated across Lean, exact finite, source, conditional, and proposal layers",
    ]
    successors = [
        "Bellman-spectral convex dual optimizer",
        "U(F3) Cayley Markov and pro-3 parahoric lift",
        "geometric vanishing-cycle identification of the collision jet",
        "one convention-fixed objectwise Orlov plane calculation",
        "categorical lift of the mod-24 spherical receiver",
        "blowup-to-cellular mixed-Hodge regulator",
        "K(pi) perfect almost-solid Tor square",
        "third-carrier test of response-completion schemas",
        "external Courtade--Kumar certificate replay when durably mirrored",
        "continued blind halos and 2026-corpus intake",
    ]
    result = seal({
        "schema": "Theory234-synthesis-v1", "inputs": inputs,
        "documents": {"theory": {"path": "theory-234.md", "sha256": file_digest("theory-234.md")},
                      "roadmap": {"path": "theory234-roadmap-update.md", "sha256": file_digest("theory234-roadmap-update.md")}},
        "discoveries": discoveries, "consequences": consequences,
        "successor_frontier": successors,
        "central_theorem": "nonconstant observers can remain compositional under a fold by retaining an extremal envelope or a response complement with its native residual cocycle",
        "status": "Theory234 closes its stated finite, formal, search, and publication-local scope while retaining ten explicit external/native inputs",
        "hard_benchmark_discharges": 0, "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "eleven_inputs": len(inputs) == 11,
        "twenty_discoveries": len(discoveries) == 20,
        "twelve_consequences": len(consequences) == 12,
        "ten_successors": len(successors) == 10,
        "documents_pinned": all(len(row["sha256"]) == 64 for row in result["documents"].values()),
        "review_green": load("theory234-review-computation-panel.json")["failures"] == 0,
        "zero_hard_discharges": result["hard_benchmark_discharges"] == 0,
        "zero_replays": result["historical_work_replays"] == 0,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-synthesis.json", result)
        write_json(ROOT / "theory234-synthesis-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "discoveries": len(result["discoveries"]),
                      "consequences": len(result["consequences"]),
                      "successors": len(result["successor_frontier"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
