#!/usr/bin/env python3
"""A 24-address contragredient/periodic finite coherence shadow.

This is deliberately a decategorified target: it proves the dihedral cut and
inverse-transpose coherence that a schober lift must decategorify to, but it
does not manufacture natural transformations between schober categories.
"""
from __future__ import annotations

import argparse
import json

from theory229_deep_adapters import all_planes, matmul_mod
from theory230_native_repairs import dual_plane, phi, plane_action
from theory231_common import ROOT, finalize_panel, load, seal, write_json


def addressed_dual(address, plane):
    return ((-address) % 24, dual_plane(plane))


def shift(address, plane, amount=1):
    return ((address + amount) % 24, plane)


def act(address, plane, matrix):
    return (address, plane_action(plane, matrix))


def build(write=False):
    previous = load("theory230-native-repairs.json")["contragredient_action_groupoid"]
    source = load("theory228-cyclic-source.json")
    planes = all_planes(3)
    generators = previous["generators"]

    involution_failures = cut_reversal_failures = covariance_failures = 0
    composition_failures = action_cut_failures = 0
    for address in range(24):
        for plane in planes:
            state = (address, plane)
            involution_failures += int(addressed_dual(*addressed_dual(*state)) != state)
            # D T D = T^{-1}; this is the exact finite cut-reversal law.
            cut_reversal_failures += int(
                addressed_dual(*shift(*addressed_dual(*state))) != shift(*state, -1))
            for matrix in generators.values():
                covariance_failures += int(
                    addressed_dual(*act(*state, matrix))
                    != act(*addressed_dual(*state), phi(matrix)))
                action_cut_failures += int(
                    shift(*act(*state, matrix)) != act(*shift(*state), matrix))
            g = generators["unipotent"]
            h = generators["rotation"]
            gh = matmul_mod(g, h, 3)
            composition_failures += int(
                act(*act(*state, g), h) != act(*state, gh))

    four_cuts = []
    for cut in range(4):
        lifts = list(range(cut, 24, 4))
        four_cuts.append({"cut": cut, "address_lifts": lifts,
                          "lift_count": len(lifts),
                          "dual_cut": (-cut) % 4})

    # The quotient maps are exact sets, but their fibres quantify what a
    # decategorified cut or unaddressed Grassmannian forgets.
    full_objects = 24 * len(planes)
    cut_objects = 4 * len(planes)
    bare_objects = len(planes)
    result = seal({
        "schema": "Theory231-addressed-schober-coherence-shadow-v1",
        "parents": {
            "theory230-native-repairs.json": load("theory230-native-repairs.json")["digest"],
            "theory228-cyclic-source.json": load("theory228-cyclic-source.json")["digest"],
            "theory230-categorical-repair.json": load("theory230-categorical-repair.json")["digest"],
        },
        "carrier": {
            "objects": "Z/24 x Gr(2,4)(F_3)",
            "object_count": full_objects,
            "address_count": 24,
            "plane_count": len(planes),
            "four_cut_decomposition": four_cuts,
            "six_lifts_per_cut": True,
        },
        "strict_operations": {
            "cut_rotation": "T(a,V)=(a+1,V)",
            "contragredient_duality": "D(a,V)=(-a,V^perp)",
            "linear_arrow": "g:(a,V)->(a,Vg)",
            "dual_arrow": "g maps to g^{-T}",
            "relations": ["T^24=1", "D^2=1", "DTD=T^{-1}",
                          "D(Vg)=D(V)g^{-T}", "T(Vg)=(TV)g"],
            "tests": {
                "states": full_objects,
                "generator_arrows": full_objects * len(generators),
                "involution_failures": involution_failures,
                "cut_reversal_failures": cut_reversal_failures,
                "contragredient_covariance_failures": covariance_failures,
                "action_composition_failures": composition_failures,
                "action_cut_commutation_failures": action_cut_failures,
            },
        },
        "quotient_ladder": [
            {"receiver": "address-faithful", "objects": full_objects,
             "fibre_over_bare_plane": 24},
            {"receiver": "four-cut", "objects": cut_objects,
             "fibre_over_bare_plane": 4, "forgotten_lifts_per_cut": 6},
            {"receiver": "unaddressed", "objects": bare_objects,
             "fibre_over_bare_plane": 1},
        ],
        "source_comparison": {
            "C24_source_dimension": source["C24_induced_source"]["carrier_dimension"],
            "C24_source_addresses": source["C24_induced_source"]["address_count"],
            "gain": "the same literal C24 address action now has a strict contragredient dihedral target",
            "remaining_separator": source["target_interface"]["separator"],
        },
        "categorical_residual": {
            "constructed": "a finite strict 24-address coherence shadow and its four-cut quotient",
            "not_constructed": [
                "schober categories at the 24 addresses",
                "pseudonatural comparison functors",
                "natural isomorphisms realizing braid generators",
                "the braid/hexagon two-cocycle",
                "trace-cotrace compatibility and stabilization independence",
            ],
            "obstruction_sort": "CategorifiedBraidCutCoherence",
        },
        "status": "the 24-address and four-cut contragredient coherence is native as a finite shadow; its categorical realization remains open",
        "automatic_promotions": 0,
    })
    tests = result["strict_operations"]["tests"]
    checks = {
        "all_3120_states": tests["states"] == 3120,
        "all_9360_generator_arrows": tests["generator_arrows"] == 9360,
        "strict_relations_hold": all(tests[key] == 0 for key in (
            "involution_failures", "cut_reversal_failures",
            "contragredient_covariance_failures", "action_composition_failures",
            "action_cut_commutation_failures")),
        "four_cuts_six_lifts_each": len(four_cuts) == 4
            and all(row["lift_count"] == 6 for row in four_cuts),
        "quotient_counts_3120_520_130": [row["objects"] for row in result["quotient_ladder"]]
            == [3120, 520, 130],
        "source_has_same_24_addresses": result["source_comparison"]["C24_source_addresses"] == 24,
        "categorical_holes_retained": len(result["categorical_residual"]["not_constructed"]) == 5,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-schober-coherence-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-schober-coherence.json", result)
        write_json(ROOT / "theory231-schober-coherence-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "objects": result["carrier"]["object_count"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
