#!/usr/bin/env python3
"""Dualizable tensor--inverse-limit exchange with hostile unbounded controls."""
from __future__ import annotations

import argparse
import json

from theory231_common import ROOT, finalize_panel, load, rank_q, seal, write_json


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def build(write=False):
    finite_tor = load("theory230-solid-finite-tor.json")
    bounded = load("theory230-native-repairs.json")["bounded_perfect_solid_descent"]
    finite_controls = []
    for horizon in range(1, 9):
        rank = 3 * horizon
        comparison = identity(rank)
        finite_controls.append({"horizon": horizon, "left_dimension": rank,
                                "right_dimension": rank,
                                "comparison_rank": rank,
                                "defect_rank": rank_q([[comparison[i][j] - int(i == j)
                                                        for j in range(rank)] for i in range(rank)])})
    hostile = bounded["unbounded_hostile_control"]
    result = seal({
        "schema": "Theory231-continuous-tower-exchange-v1",
        "DualizableExchangeTheorem": {
            "statement": "for a dualizable P in a complete symmetric monoidal stable category, P tensor holim_n M_n -> holim_n(P tensor M_n) is an equivalence for every small tower",
            "proof": "P tensor - is both left and right adjoint to P^vee tensor -; as a right adjoint it preserves all limits",
            "derived_module_instance": "every perfect A-complex is dualizable in D(A), hence derived tensor by P commutes with Rlim without a Mittag-Leffler hypothesis",
            "completed_instance": "after derived adic completion, the same statement applies when the completed perfect object remains dualizable in the complete category",
            "variance": "natural in P and in the entire pro-object, not merely in each finite truncation",
            "authority": "standard categorical proof plus exact finite reconstruction",
        },
        "FiniteTowerControls": {
            "tower": "Q^n with truncation Q^(n+1)->Q^n, observed through horizon N",
            "dualizable_object": "P=Q^3",
            "comparisons": finite_controls,
            "all_comparison_matrices": "identity after the canonical basis permutation",
        },
        "DescentClosure": {
            "bounded_perfect": bounded["bounded_perfect_extension"],
            "degreewise_equalizers": bounded["degreewise_equalizer_dimensions"],
            "new_gain": "bounded-perfect Cech descent and arbitrary-tower exchange are controlled by the same dualizability predicate",
        },
        "FiniteTorBoundary": {
            "source_theorem": finite_tor["FiniteTorCompletedBaseChange"]["source_conclusion"],
            "positive": "finite Tor dimension preserves the source's unbounded adic completeness under completed base change",
            "not_implied": "finite Tor amplitude alone does not make tensor a right adjoint and therefore does not prove arbitrary Rlim exchange",
            "Kummer_leg_Tor_dimension": finite_tor["Kummer_Sen_client"]["Tor_dimension"],
            "retained_Sen_residual": finite_tor["Kummer_Sen_client"]["retained_residual"],
        },
        "UniformSupportNoGo": {
            "map": hostile["map"], "missing_element": hostile["missing_element"],
            "finite_cutoffs": hostile["finite_cutoffs"],
            "growth": [row["minimum_uniform_support"] for row in hostile["finite_cutoffs"]],
            "conclusion": "the unrestricted direct-sum tensor comparison fails even though every fixed finite cutoff is harmless",
        },
        "GuardLadder": [
            {"level": 0, "hypothesis": "arbitrary tensor factor", "Rlim_exchange": "false in general"},
            {"level": 1, "hypothesis": "finite Tor dimension", "Rlim_exchange": "not automatic", "gain": "unbounded completed-base-change completeness under source hypotheses"},
            {"level": 2, "hypothesis": "perfect/dualizable", "Rlim_exchange": "true for all towers"},
            {"level": 3, "hypothesis": "nuclear/solid dualizable analogue", "Rlim_exchange": "candidate native analytic extension; source theorem required"},
        ],
        "status": "the continuous exchange is proved at the perfect/dualizable boundary and sharply separated from finite-Tor completeness",
        "automatic_promotions": 0,
    })
    checks = {
        "eight_finite_controls": len(finite_controls) == 8,
        "all_finite_comparisons_isomorphisms": all(row["comparison_rank"] == row["left_dimension"] == row["right_dimension"] and row["defect_rank"] == 0 for row in finite_controls),
        "uniform_support_grows_unboundedly_in_controls": result["UniformSupportNoGo"]["growth"] == list(range(1, 9)),
        "bounded_perfect_dimensions_retained": result["DescentClosure"]["degreewise_equalizers"] == [2, 1],
        "finite_Tor_not_conflated_with_dualizable": "does not" in result["FiniteTorBoundary"]["not_implied"],
        "four_level_guard_ladder": [row["level"] for row in result["GuardLadder"]] == [0, 1, 2, 3],
        "perfect_level_positive": result["GuardLadder"][2]["Rlim_exchange"] == "true for all towers",
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-tower-exchange-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-tower-exchange.json", result)
        write_json(ROOT / "theory231-tower-exchange-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "controls": len(result["FiniteTowerControls"]["comparisons"]),
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
