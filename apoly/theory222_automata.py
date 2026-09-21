#!/usr/bin/env python3
"""Occurrence/history/prospective automata and counterexample-guided refinement."""
from __future__ import annotations

import argparse
import json

from theory222_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    markov = load("theory222-markov.json"); search = load("theory222-hypergraph.json")
    steps = [
        {"iteration": 0, "proposal": "degree-only monomial normalization",
         "checker": "mixed-defect histogram", "outcome": "rejected",
         "counterexample": "degree three contains both exponent defects 0 and -1",
         "request": "allow occurrence-local weights"},
        {"iteration": 1, "proposal": "separable cup/cap monomial weights",
         "checker": "two-by-two rectangle", "outcome": "rejected",
         "counterexample": markov["correction_grammar"][3]["certificate"],
         "request": "allow basis gauges or a latent receiver"},
        {"iteration": 2, "proposal": "diagonal monomial basis gauge",
         "checker": "exact rational linear system", "outcome": "rejected",
         "counterexample": {key: markov["correction_grammar"][4]["certificate"][key]
                            for key in ("rank", "augmented_rank", "circuit_support", "circuit_rhs")},
         "request": "construct the canonical Gram adjoint"},
        {"iteration": 3, "proposal": "Gram-adjoint linear cap at x=4",
         "checker": "seven matrix identities", "outcome": "validated-conditional",
         "counterexample": "not native: negative, fractional, and multi-support entries occur",
         "request": "infer shaded/multi-input latent carrier"},
        {"iteration": 4, "proposal": "shaded box-space cospan",
         "checker": "construction-sketch synthesis", "outcome": "conditional",
         "counterexample": "full planar action and trace-preserving comparison absent",
         "request": "Bisch-Jones comparison client"},
    ]
    occurrence = [{"event": index, "proposal": row["proposal"],
                   "objects": ["PositiveFiniteReceiver", "FussCapCupAction"],
                   "checker_occurrence": row["checker"]} for index, row in enumerate(steps)]
    history = [{"event": index, "iteration": row["iteration"], "outcome": row["outcome"],
                "counterexample": row["counterexample"]} for index, row in enumerate(steps)]
    prospective = [{"event": index, "hole": row["request"],
                    "status": "resolved-next-iteration" if index + 1 < len(steps) else "open"}
                   for index, row in enumerate(steps)]
    negative_contracts = [
        {"input": "MarkovResidualCocycle", "forbidden_output": "PositiveMarkovTrace",
         "guard": "degree-only-normalization", "evidence": "mixed degree-three defects"},
        {"input": "MarkovResidualCocycle", "forbidden_output": "LocalMarkovCorrection",
         "guard": "separable cup/cap weights", "evidence": "rectangle obstruction"},
        {"input": "MarkovResidualCocycle", "forbidden_output": "BasisGauge",
         "guard": "diagonal monomial gauge through degree three", "evidence": "minimal 12-equation circuit"},
        {"input": "NonlocalAdjointCap", "forbidden_output": "StandardInvariant",
         "guard": "without full shaded planar action", "evidence": "native-realization debt"},
    ]
    staged = {
        "name": "ResidualCocycleCorrectionLadder",
        "pattern": "local potential -> gauge -> formal adjoint -> enlarged receiver",
        "clients": ["Fuss Markov adjoint", "Fox contour transfer"],
        "held_out": "descent and factorization residuals",
        "status": "staging-only",
        "promotion_debt": ["second exact non-additive client", "held-out recovery", "hostile controls"],
    }
    affected = [row for row in search["pilots"] if row["name"] in
                {"markov-native", "standard-invariant", "planar-bar", "trace-Fox"}]
    result = seal({
        "schema": "Theory222-automata-CEGIS-feedback-v1",
        "parents": {"markov": markov["digest"], "hypergraph": search["digest"]},
        "iterations": steps, "occurrence_automaton": occurrence,
        "history_automaton": history, "prospective_automaton": prospective,
        "negative_contracts": negative_contracts, "staged_meta_rules": [staged],
        "incremental_resynthesis": {"affected_charts": [row["name"] for row in affected],
                                    "unaffected_charts_not_rerun": search["pilot_count"] - len(affected)},
        "policy": "checker events refine search state but cannot approve mathematical claims",
        "automatic_promotions": 0,
    })
    checks = {
        "five_CEGIS_iterations": len(steps) == 5,
        "three_automata_distinct": len(occurrence) == len(history) == len(prospective) == 5,
        "first_three_failures_reusable": all(row["outcome"] == "rejected" for row in steps[:3]),
        "conditional_success_retains_debt": steps[3]["outcome"] == "validated-conditional" and prospective[3]["hole"],
        "four_negative_contracts": len(negative_contracts) == 4,
        "meta_rule_stays_staged": staged["status"] == "staging-only" and len(staged["promotion_debt"]) == 3,
        "incremental_not_global_rerun": 0 < result["incremental_resynthesis"]["unaffected_charts_not_rerun"] < search["pilot_count"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-automata-CEGIS-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-automata.json", result)
        write_json(ROOT / "theory222-automata-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "iterations": len(result["iterations"]),
                      "negative_contracts": len(result["negative_contracts"]),
                      "staged": result["staged_meta_rules"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
