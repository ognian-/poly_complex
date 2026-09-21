#!/usr/bin/env python3
"""Native harmonic obstruction and minimal leakage completion for Theory226.

The finite exact matrix work was frozen by Theory225.  This module draws the
linear-algebraic consequence which was previously left implicit: a retraction
onto the whole harmonic pair cannot be natural for even one native reverse
cap, while the stacked defect has a minimal occurrence-resolved completion.
"""
from __future__ import annotations

import argparse
import json

from theory226_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    parent = load("theory225-harmonic.json")
    leakage = parent["reverse_leakage_cone"]
    slots = parent["compressed_common_arrows"]["slots"]
    pruning = parent["strict_common_subrepresentation"]
    h3, h4 = parent["relation_hodge_receiver"]["harmonic_dimensions"]
    complement3 = parent["relation_hodge_receiver"]["Hodge_splittings"]["degree_3"][1]
    slot_count = len(slots)
    codomain = slot_count * complement3
    rank = leakage["stack_rank"]
    kernel = leakage["kernel_dimension"]
    cokernel = leakage["cokernel_dimension"]

    result = seal({
        "schema": "Theory226-native-harmonic-obstruction-v1",
        "parent": {"path": "theory225-harmonic.json", "digest": parent["digest"]},
        "carrier": {
            "parameter": "x=4", "harmonic_dimensions": [h3, h4],
            "degree_3_correction_dimension": complement3,
            "addressed_reverse_caps": slot_count,
        },
        "same_carrier_no_go": {
            "theorem": (
                "There are no retractions Q3,V3->H3 and Q4,V4->H4 whose images are the "
                "full relation-harmonic carriers and which satisfy Q3 N_s = N_s Q4 for any "
                "one of the seven native reverse caps."),
            "proof": (
                "For h in H4, Q4 h=h. Naturality would give Q3 N_s h=N_s h, hence "
                "N_s h lies in H3. But the exactly computed map "
                "(1-P3)N_s|H4 has rank six for every s, a contradiction."),
            "slot_leakage_ranks": [row["native_cap_reverse_leakage_rank"] for row in slots],
            "scope": "finite exact x=4 relation-Hodge receiver; not an all-degree no-go theorem",
        },
        "maximal_cap_safe_core": {
            "definition": "ker Lambda inside H4, where Lambda stacks all seven correction components",
            "dimension": kernel,
            "codimension_in_H4": h4 - kernel,
            "property": "all seven native caps send this core into H3",
            "warning": (
                "cap safety alone is not a two-sided subrepresentation; the exact strict pruning "
                "under all forward and reverse arrows terminates at the separately recorded dimensions"),
            "strict_terminal_without_rotation": pruning["without_rotation"]["terminal_dimensions"],
            "strict_terminal_with_rotation": pruning["with_rotation"]["terminal_dimensions"],
        },
        "minimal_occurrence_completion": {
            "leakage_map": "Lambda:H4 -> direct_sum_{s=0}^6 H3_perp",
            "dimensions": {"domain": h4, "codomain": codomain, "image": rank,
                           "kernel": kernel, "cokernel": cokernel},
            "rank_factorization_theorem": (
                "If Lambda=b after a factors through a finite-dimensional correction carrier K, "
                "then dim K is at least rank Lambda=37. Taking K=im Lambda realizes equality."),
            "lift": (
                "Retain the seven harmonic cap components together with the single addressed "
                "image coordinate in K=im Lambda; their inclusion reconstructs every native cap."),
            "minimal_correction_dimension": rank,
            "Euler_balance": {"domain_minus_codomain": h4 - codomain,
                              "kernel_minus_cokernel": kernel - cokernel},
            "interpretation": (
                "Native harmonicity is recovered by enlarging the receiver with exactly the "
                "occurrence-resolved leakage image, not by pretending the leakage vanishes."),
        },
        "benchmark_delta": {
            "client": "categorical-kahler",
            "hard_discharges": [],
            "exact_separator": "full same-carrier native harmonic projection is impossible in the bounded client",
            "constructive_route": "MinimalLeakageCompletion of dimension 37",
            "next_input": (
                "a geometrically licensed auxiliary carrier realizing im Lambda, or a changed "
                "harmonic theory whose reverse leakage vanishes"),
        },
        "not_claimed": [
            "global categorical Kahler conjecture", "all-degree obstruction",
            "native geometric realization of the 37-dimensional correction", "canonical choice of basis",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "parent_digest_valid": valid_digest(parent),
        "seven_caps": slot_count == 7,
        "every_cap_leaks_full_correction_rank": result["same_carrier_no_go"]["slot_leakage_ranks"] == [6] * 7,
        "stack_profile_reproduced": [rank, kernel, cokernel] == [37, 14, 5],
        "rank_nullity": rank + kernel == h4,
        "cokernel_rank": rank + cokernel == codomain,
        "Euler_balance": h4 - codomain == kernel - cokernel == 9,
        "minimal_factor_bound": result["minimal_occurrence_completion"]["minimal_correction_dimension"] == 37,
        "strict_pruning_not_conflated": (
            pruning["without_rotation"]["terminal_dimensions"] == [0, 4]
            and pruning["with_rotation"]["terminal_dimensions"] == [0, 3]),
        "no_hard_discharge": not result["benchmark_delta"]["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory226-native-harmonic-obstruction-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory226-harmonic-native.json", result)
        write_json(ROOT / "theory226-harmonic-native-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "same_carrier": result["same_carrier_no_go"]["theorem"],
        "minimal_completion": result["minimal_occurrence_completion"]["dimensions"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
