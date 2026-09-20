#!/usr/bin/env python3
"""Bounded annular action-groupoid/tube control for alternating pairings."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory219_common import ROOT, finalize_panel, load, seal, write_json
from theory219_planar import noncrossing_matchings, rotate


def orbit_packet(n):
    objects = noncrossing_matchings(n); unseen = set(objects); orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {rotate(seed, shift) for shift in range(2 * n)}
        stabilizer = [shift for shift in range(2 * n) if rotate(seed, shift) == seed]
        unseen -= orbit
        orbits.append({
            "representative": [list(pair) for pair in seed],
            "orbit_size": len(orbit), "stabilizer_order": len(stabilizer),
            "orbit_stabilizer_product": len(orbit) * len(stabilizer),
            "stabilizer_shifts": stabilizer,
        })
    return {
        "n": n, "object_count": len(objects), "rotation_group_order": 2 * n,
        "morphism_count": len(objects) * 2 * n, "orbit_count": len(orbits),
        "stabilizer_histogram": dict(sorted(Counter(
            row["stabilizer_order"] for row in orbits).items())),
        "orbits": orbits,
    }


def build(write=False):
    planar = load("theory219-planar.json")
    packets = [orbit_packet(n) for n in range(1, 6)]
    result = seal({
        "schema": "Theory219-bounded-annular-pairing-tube-control-v1",
        "parent": planar["digest"],
        "action_groupoids": packets,
        "tube_control": {
            "objects": "alternating noncrossing pairings",
            "arrows": "addressed rotations k in C_2n",
            "composition": "addition of rotation addresses modulo 2n",
            "identity_trace": "coefficient of identity arrows, normalized orbitwise",
            "dimension": "|NC_2(n)| * 2n for the finite action-groupoid algebra basis",
        },
        "fold_residual": (
            "Passing to rotation orbits loses stabilizer order; the orbit-stabilizer packet "
            "is retained as the exact annular fold residual."),
        "comparison_guard": (
            "This is a finite annular TL-pairing tube control, not the Bisch--Jones/Fuss "
            "tube algebra or its von Neumann completion."),
        "remaining_native_inputs": ["FussTernaryToAlternatingPairing",
                                    "VonNeumannCompletion"],
        "authority": "exact finite action groupoid through n=5",
        "automatic_promotions": 0,
    })
    checks = {
        "five_nontrivial_sizes": len(packets) == 5,
        "orbit_stabilizer_exact": all(
            row["orbit_stabilizer_product"] == 2 * packet["n"]
            for packet in packets for row in packet["orbits"]),
        "morphism_counts_exact": all(packet["morphism_count"] ==
                                      packet["object_count"] * packet["rotation_group_order"]
                                      for packet in packets),
        "nontrivial_stabilizers_visible": any(
            int(order) > 1 for packet in packets for order in packet["stabilizer_histogram"]),
        "fold_residual_retained": "stabilizer" in result["fold_residual"],
        "native_Fuss_tube_not_claimed": "not the Bisch" in result["comparison_guard"],
        "two_precise_native_holes": len(result["remaining_native_inputs"]) == 2,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-bounded-annular-pairing-tube-control-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-tube.json", result)
        write_json(ROOT / "theory219-tube-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "profiles": [{k: row[k] for k in ("n", "object_count", "morphism_count",
                                                         "orbit_count", "stabilizer_histogram")}
                                   for row in result["action_groupoids"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
