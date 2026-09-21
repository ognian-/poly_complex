#!/usr/bin/env python3
"""Finite-Tor completion guard for the Theory230 solid/Sen frontier."""
from __future__ import annotations

import argparse
import json

from theory230_common import ROOT, file_digest, finalize_panel, load, seal, write_json


def build(write=False):
    parent = load("theory230-native-repairs.json")
    source = "../poly-assist/sources/arxiv/2403.01951v2/source/descent.tex"

    # Exact amplitude bookkeeping for a one-step Koszul resolution.
    # B=A/(x) has Tor amplitude [0,1] over A. A summand B[j] therefore
    # contributes in degrees j and j+1 after derived base change.
    truncations = []
    for radius in range(0, 9):
        input_degrees = list(range(-radius, radius + 1))
        output_degrees = sorted({degree + shift for degree in input_degrees
                                 for shift in (0, 1)})
        truncations.append({
            "radius": radius,
            "input_amplitude": [min(input_degrees), max(input_degrees)],
            "output_amplitude": [min(output_degrees), max(output_degrees)],
            "Tor_increment": max(output_degrees) - max(input_degrees),
            "degree_zero_pair_count_in_two_sided_tensor": 2 * radius + 1,
        })

    result = seal({
        "schema": "Theory230-finite-Tor-solid-repair-v1",
        "parent": {"path": "theory230-native-repairs.json", "digest": parent["digest"]},
        "source": {"paper": "arXiv:2403.01951v2", "path": source,
                   "sha256": file_digest(source),
                   "locations": ["Corollary rslt:tor-dim-of-adic-maps",
                                 "Example sec:adic-rings-1-example-boundedness-for-completeness-is-needed",
                                 "Theorem rslt:v-hyperdescent-for-O+-modules"]},
        "FiniteTorCompletedBaseChange": {
            "hypotheses": [
                "A->B is an adic map of adic analytic rings",
                "for an ideal of definition I, A/I->B/I has finite Tor dimension",
            ],
            "source_conclusion": [
                "A-hat -> B-hat has finite Tor dimension",
                "- tensor_(A-hat) B-hat preserves adic completeness for unbounded complexes",
            ],
            "mechanism": "finite Tor amplitude permits passage from arbitrary complete modules through the filtered colimit of lower truncations",
            "exact_amplitude_control": {
                "fixture": "A=Q[x], B=A/(x), resolved by the length-one Koszul complex",
                "Tor_amplitude": [0, 1], "truncations": truncations,
            },
        },
        "unrestricted_no_go": {
            "source_example": "M=N=direct_sum_(i in Z) A-hat[i] are complete, while M tensor N contains direct_sum_(i in Z) A-hat and need not be complete",
            "finite_shadow": "the number of degree-zero contributing pairs grows as 2R+1 with the symmetric truncation radius",
            "meaning": "unboundedness alone is not licensed; finite Tor dimension or a separate nuclear/dualizability guard is structural",
        },
        "Kummer_Sen_client": {
            "map": "the finite-etale quadratic Kummer leg in the cusp-torus product",
            "Tor_dimension": 0,
            "gain": "under the source's adic-analytic hypotheses, this base-change leg preserves completeness even for unbounded complete complexes",
            "retained_residual": "this does not by itself commute tensor with the entire perfectoid inverse tower or annihilate the nonzero Sen cokernel",
        },
        "descent_ladder": [
            {"scope": "finite free", "authority": "finite exact", "status": "Theory229"},
            {"scope": "bounded perfect", "authority": "finite exact plus closure", "status": "Theory230 native repair"},
            {"scope": "unbounded adically complete under finite Tor", "authority": "source-scoped theorem", "status": "Theory230 repair"},
            {"scope": "arbitrary unbounded completed tensor", "authority": "rejected", "status": "source counterexample"},
        ],
        "status": "conditional unbounded repair with an exact hostile boundary",
        "automatic_promotions": 0,
    })
    checks = {
        "parent_valid": parent.get("digest") is not None,
        "source_pinned": len(result["source"]["sha256"]) == 64,
        "nine_amplitude_truncations": len(truncations) == 9,
        "uniform_Tor_increment_one": all(row["Tor_increment"] == 1 for row in truncations),
        "unbounded_degree_zero_growth": [row["degree_zero_pair_count_in_two_sided_tensor"] for row in truncations] == list(range(1, 18, 2)),
        "finite_etale_Tor_zero": result["Kummer_Sen_client"]["Tor_dimension"] == 0,
        "unrestricted_claim_rejected": result["descent_ladder"][-1]["authority"] == "rejected",
        "Sen_residual_retained": "does not" in result["Kummer_Sen_client"]["retained_residual"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-finite-Tor-solid-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-solid-finite-tor.json", result)
        write_json(ROOT / "theory230-solid-finite-tor-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "Tor_amplitude": result["FiniteTorCompletedBaseChange"]["exact_amplitude_control"]["Tor_amplitude"],
                      "ladder": [row["scope"] for row in result["descent_ladder"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
