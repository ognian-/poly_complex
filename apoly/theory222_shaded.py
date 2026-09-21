#!/usr/bin/env python3
"""Shaded receiver cospan and guarded Bisch--Jones comparison frontier."""
from __future__ import annotations

import argparse
import json

from theory222_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    markov = load("theory222-markov.json"); parent = load("theory215-subfactor-pilot.json")
    counts = [1, 1, 3, 12, 55, 273]
    shaded_counts = [2 * value for value in counts]
    source = parent["TLJ_Fuss_comparison"]["Fuss_Catalan_4_4"]
    comparison = {
        "left": {"carrier": "native even-block NC partitions", "box_counts": counts,
                 "trace": "join-Gram finite receiver", "cap": "native local cap"},
        "middle": {"carrier": "formal two-shading enlargement", "box_counts": shaded_counts,
                   "trace": "not constructed", "cap": "canonical finite Gram adjoint available at x=4"},
        "right": {"carrier": source["carrier"],
                  "required_degree1_zero_atom": source["required_degree1_zero_atom"],
                  "authority": source["authority"]},
        "arrows": [
            {"from": "native", "to": "formal-shaded", "kind": "colour doubling plus formal adjoints",
             "authority": "formal finite"},
            {"from": "Bisch-Jones", "to": "formal-shaded", "kind": "requested trace-preserving comparison",
             "authority": "open"},
        ],
    }
    result = seal({
        "schema": "Theory222-shaded-Fuss-comparison-cospan-v1",
        "parents": {"markov": markov["digest"], "subfactor": parent["digest"]},
        "formal_shaded_cospan": comparison,
        "minimal_enlargement_result": (
            "Within the tested monomial grammar, the native carrier cannot be repaired by degree, "
            "cup-local, cap-local, separable, or diagonal basis weights. A carrier-preserving adjoint "
            "must therefore be nonlocal; retaining locality requires adding state such as shading or "
            "multi-input boundary data."),
        "exact_finite_input": {
            "seven_Gram_adjoint_slots": markov["correction_grammar"][-1]["certificate"],
            "formal_shaded_counts": shaded_counts,
        },
        "missing_for_native_comparison": ["shaded multi-input tangle action", "modulus and Markov trace",
            "all generator relations", "boxwise positive isometry", "symmetric envelope", "tube algebra"],
        "source_guard": "the source-scoped 1/sqrt(5) atom is a target invariant, not evidence that the cospan arrow exists",
        "automatic_promotions": 0,
    })
    checks = {
        "formal_shading_doubles_only_carrier": shaded_counts == [2, 2, 6, 24, 110, 546],
        "seven_nonlocal_adjoints_retained": len(result["exact_finite_input"]["seven_Gram_adjoint_slots"]) == 7,
        "all_adjoints_nonlocal": all(row["maximum_column_support"] > 1 for row in
                                      result["exact_finite_input"]["seven_Gram_adjoint_slots"]),
        "comparison_arrow_stays_open": comparison["arrows"][1]["authority"] == "open",
        "six_native_debts": len(result["missing_for_native_comparison"]) == 6,
        "source_atom_not_promoted": "not evidence" in result["source_guard"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-shaded-comparison-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-shaded.json", result)
        write_json(ROOT / "theory222-shaded-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "result": result["minimal_enlargement_result"],
                      "missing": result["missing_for_native_comparison"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
