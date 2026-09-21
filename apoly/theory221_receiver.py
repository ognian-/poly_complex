#!/usr/bin/env python3
"""Receiver ladder: positive Fuss Gram spaces versus a genuine standard invariant."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory221_common import ROOT, finalize_panel, load, seal, write_json
from theory221_fuss_partition import even_noncrossing_partitions
from theory221_gram import nc_join
from theory221_planar import cap, cup


def adjoint_defects(max_n=4):
    rows = []
    for n in range(max_n + 1):
        histogram = Counter(); first = None; checks = 0
        for left in even_noncrossing_partitions(n):
            for right in even_noncrossing_partitions(n + 1):
                for slot in range(2 * n + 1):
                    lowered, loops = cap(right, slot)
                    difference = (len(nc_join(cup(left, slot), right)) -
                                  len(nc_join(left, lowered)) - loops)
                    histogram[difference] += 1; checks += 1
                    if difference and first is None:
                        first = {"left": left, "right": right, "slot": slot,
                                 "exponent_defect": difference}
        rows.append({"n": n, "checks": checks,
                     "exponent_defect_histogram": dict(sorted(histogram.items())),
                     "first_defect": first})
    return rows


def build(write=False):
    planar = load("theory221-planar.json"); gram = load("theory221-gram.json")
    defects = adjoint_defects()
    first_failure = next(row for row in defects if row["first_defect"])
    ladder = [
        {"rung": 1, "name": "native Fuss carrier", "status": "constructed",
         "evidence": "exact ternary-tree / even-NC-partition bijection"},
        {"rung": 2, "name": "rooted operad and one-boundary generators", "status": "constructed-bounded",
         "evidence": "profile splice, dihedral, cap/cup, and tensor actions through n=5"},
        {"rung": 3, "name": "positive finite receiver", "status": "constructed-at-x=4-through-n=4",
         "evidence": "exact rational LDL Gram certificates"},
        {"rung": 4, "name": "Markov adjoint law", "status": "obstructed-for-native-cap",
         "evidence": "first exponent defect at n=3"},
        {"rung": 5, "name": "full shaded planar tangle action", "status": "open",
         "evidence": "one-boundary generators do not supply all multi-input tangles"},
        {"rung": 6, "name": "standard invariant", "status": "open",
         "evidence": "positivity and Markov compatibility remain receiver-level obligations"},
        {"rung": 7, "name": "symmetric enveloping inclusion and tube algebra", "status": "open",
         "evidence": "requires the genuine standard invariant"},
    ]
    result = seal({
        "schema": "Theory221-Fuss-standard-invariant-receiver-ladder-v1",
        "parents": {"planar": planar["digest"], "Gram": gram["digest"]},
        "ladder": ladder,
        "native_cap_adjoint_test": {
            "Gram": "G(P,Q)=x^blocks(P vee Q)",
            "tested_law": "G(cup_i(P),Q)=x^loops G(P,cap_i(Q))",
            "degree_rows": defects,
            "first_failure_degree": first_failure["n"],
            "interpretation": "simultaneous cup naturality is weaker than cup/cap adjointness",
        },
        "formal_envelope": {
            "available": "freely adjoin adjoints and all typed composites to the bounded generator graph",
            "status": "formal filler only",
            "native_debt": ["relations compatible with the chosen Gram forms",
                            "positive Markov trace in every degree", "shading and modulus",
                            "full planar operad action"],
        },
        "comparison_verdict": (
            "The even-NC receiver is a native Fuss realization and a positive finite Gram receiver, "
            "but its native cap is not the Gram adjoint of cup from degree three onward; therefore "
            "it is not the Bisch-Jones standard invariant."),
        "constructed_ports": ["FiniteFussGramReceiver", "FormalPlanarEnvelope",
                              "CapAdjointObstruction", "StandardInvariantLadder"],
        "authority": "exact finite positive and hostile receiver tests; open higher receiver rungs retained",
        "automatic_promotions": 0,
    })
    checks = {
        "seven_rungs_separate": [row["rung"] for row in ladder] == list(range(1, 8)),
        "positive_receiver_constructed": ladder[2]["status"].startswith("constructed"),
        "adjoint_law_holds_through_n2": all(not row["first_defect"] for row in defects[:3]),
        "adjoint_law_first_fails_n3": first_failure["n"] == 3
            and first_failure["exponent_defect_histogram"] == {-1: 28, 0: 4592},
        "degree_four_defects_nonzero": defects[4]["exponent_defect_histogram"] == {-1: 1386, 0: 133749},
        "formal_not_native": result["formal_envelope"]["status"] == "formal filler only",
        "standard_invariant_not_claimed": ladder[5]["status"] == "open",
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-Fuss-receiver-ladder-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-receiver.json", result)
        write_json(ROOT / "theory221-receiver-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "first_failure": result["native_cap_adjoint_test"]["first_failure_degree"],
                      "rows": result["native_cap_adjoint_test"]["degree_rows"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
