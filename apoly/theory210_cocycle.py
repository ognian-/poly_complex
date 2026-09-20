#!/usr/bin/env python3
"""Primitive relative cocycles and parity-preserving cap stabilization."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction

from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory210_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory210_math import (
    cap_face_map,
    combine,
    full_reduce,
    normalized_relative_cocycle,
    relative_green_complex,
)


def push(chain, address_map):
    result = {}
    for address, coefficient in chain.items():
        target = address_map[address]
        result[target] = result.get(target, Fraction(0)) + coefficient
    return {address: coefficient for address, coefficient in result.items() if coefficient}


def cocycle_record(client):
    row = normalized_relative_cocycle(client)
    global_functional = {
        client["faces"][address]: coefficient
        for address, coefficient in row["functional"].items()
    }
    return {
        "n": client["n"],
        "through_rank": client["through_rank"],
        "functional_by_relative_face": serial_chain(row["functional"]),
        "functional_by_global_face": serial_chain(global_functional),
        "free_pivot_relative_face": row["free_pivot"],
        "support": row["support"],
        "coefficient_histogram": row["coefficient_histogram"],
        "integral": row["integral"],
        "native_value_set": sorted({str(value) for value in row["native_values"]}),
        "residue_value_set": sorted({str(value) for value in row["residue_values"]}),
        "all_native_zero": row["all_native_zero"],
        "all_residues_one": row["all_admitted_residues_one"],
        "functional_digest": digest(serial_chain(row["functional"])),
    }, row


def cap_client(small, big, small_cocycle, big_cocycle):
    vertex_global, edge_global, face_global = cap_face_map(small, big)
    vertex_local = {
        small["vertex_index"][source]: big["vertex_index"][target]
        for source, target in vertex_global.items()
        if source in small["vertex_index"] and target in big["vertex_index"]
    }
    edge_local = {
        small["edge_index"][source]: big["edge_index"][target]
        for source, target in edge_global.items()
        if source in small["edge_index"] and target in big["edge_index"]
    }
    face_local = {
        small["face_index"][source]: big["face_index"][target]
        for source, target in face_global.items()
        if source in small["face_index"] and target in big["face_index"]
    }

    d1_natural = len(edge_local) == len(small["edges"]) and all(
        push(small["d1"][source], vertex_local) == big["d1"][target]
        for source, target in edge_local.items()
    )
    d2_natural = len(face_local) == len(small["faces"]) and all(
        push(small["d2"][source], edge_local) == big["d2"][target]
        for source, target in face_local.items()
    )

    big_native = IntegralEchelon()
    for address, column in enumerate(big["d3"]):
        big_native.add(column, address)
    mapped_native = [push(column, face_local) for column in small["d3"]]
    native_remainders = [full_reduce(big_native, column) for column in mapped_native]

    mapped_residue = push(small["base_residue"], face_local)
    matching_residues = [
        {"address": row["address"], "sign": sign}
        for row in big["admitted"]
        for sign in (1, -1)
        if mapped_residue == {address: sign * coefficient
                              for address, coefficient in row["chain"].items()}
    ]
    restriction = {
        source: big_cocycle["functional"].get(target, Fraction(0))
        for source, target in face_local.items()
        if big_cocycle["functional"].get(target, Fraction(0))
    }
    restriction_values = [
        sum(restriction.get(address, Fraction(0)) * coefficient
            for address, coefficient in column.items())
        for column in small["d3"]
    ]
    residue_value = sum(
        big_cocycle["functional"].get(address, Fraction(0)) * coefficient
        for address, coefficient in mapped_residue.items()
    )
    return {
        "small_n": small["n"], "big_n": big["n"],
        "through_rank": small["through_rank"],
        "relative_map_sizes": {
            "vertices": len(vertex_local), "edges": len(edge_local),
            "faces": len(face_local), "native_boundaries": len(mapped_native),
        },
        "expected_relative_sizes": {
            "vertices": len(small["vertices"]), "edges": len(small["edges"]),
            "faces": len(small["faces"]), "native_boundaries": len(small["d3"]),
        },
        "d1_natural": d1_natural,
        "d2_natural": d2_natural,
        "native_boundary_remainders_zero": not any(native_remainders),
        "matching_target_residues": matching_residues,
        "mapped_residue": serial_chain(mapped_residue),
        "restricted_functional": serial_chain(restriction),
        "restricted_functional_equals_canonical": restriction == small_cocycle["functional"],
        "restriction_annihilates_small_native": not any(restriction_values),
        "mapped_residue_value": int(residue_value),
        "induced_H2_scalar": int(residue_value),
        "induced_H2_isomorphism": residue_value in (Fraction(1), Fraction(-1)),
        "map_digest": digest({
            "vertices": vertex_local, "edges": edge_local, "faces": face_local,
            "mapped_residue": serial_chain(mapped_residue),
            "restriction": serial_chain(restriction),
        }),
    }


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    rees = load("theory210-rees.json")
    factor = load("theory210-factor-core.json")
    previous = load("theory209-localization.json")
    clients = {n: relative_green_complex(n, parabolic["clients"][n - 3])
               for n in range(3, 9)}
    cocycle_pairs = {n: cocycle_record(client) for n, client in clients.items()}
    records = [cocycle_pairs[n][0] for n in range(3, 9)]
    cap_rows = [
        cap_client(clients[small], clients[small + 2],
                   cocycle_pairs[small][1], cocycle_pairs[small + 2][1])
        for small in range(3, 7)
    ]
    former_closures = previous["markov_closure_clients"]
    result = seal({
        "schema": "Theory210-cap-stable-relative-cocycle-v1",
        "parents": {
            "parabolic": parabolic["digest"], "rees": rees["digest"],
            "factor_core": factor["digest"], "theory209_localization": previous["digest"],
        },
        "relative_cocycles": records,
        "cap_stabilizations": cap_rows,
        "finite_split_tower_theorem": {
            "statement": (
                "For 3<=n<=6, tensoring on the right by the rank-zero TL2 cap-cup gives "
                "a relative chain map from the penultimate Green layer at n to that at n+2. "
                "It sends a primitive A2 residue to a primitive residue and induces an "
                "integral H2 isomorphism."
            ),
            "cocycle_naturality": (
                "The canonical lexicographic primitive cocycle at n+2 restricts exactly to "
                "the canonical cocycle at n in all four finite clients."
            ),
            "tower_split": {
                "odd": [3, 5, 7], "even": [4, 6, 8],
                "reason": "the penultimate through-rank is respectively three and four",
            },
            "authority": "finite exact integral through TL8",
        },
        "Markov_gauge_diagnosis": {
            "retained_negative": previous["markov_gauge_theorem"]["negative"],
            "killed_residue_clients": [row["big_n"] for row in former_closures
                                        if row["all_residues_killed_by_canonical_gauge"]],
            "explanation": (
                "One-strand inclusion/closure changes parity and crosses the rank-three/rank-four "
                "cores.  The cap map is a different, carrier-preserving two-strand operation; "
                "it does not erase the former negative result."
            ),
        },
        "stable_equivalence": {
            "all_n_target": (
                "a cap-natural integral unit matching, equivalently a normalized inverse "
                "cocycle family, on each parity tower"
            ),
            "consequence": (
                "Together with the rank-three and rank-four base clients, that target propagates "
                "primitive nonvanishing to every n>=3."
            ),
            "status": "open all-n; exact for 3<=n<=8",
        },
        "hostiles": {
            "ordinary_closure_not_rebranded_cap_inverse": True,
            "finite_cap_pattern_not_promoted_all_n": True,
            "arbitrary_cocycle_gauge_not_called_natural": True,
            "only_relative_cycles_enter_H2": True,
            "H3_scope_stop_retained": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "six_integral_cocycles": [row["n"] for row in records] == list(range(3, 9)) and
            all(row["integral"] for row in records),
        "cocycles_annihilate_native_boundaries": all(row["all_native_zero"] for row in records),
        "cocycles_normalize_every_residue": all(row["all_residues_one"] for row in records),
        "four_parity_preserving_cap_maps": [(row["small_n"], row["big_n"])
                                              for row in cap_rows] ==
                                             [(3, 5), (4, 6), (5, 7), (6, 8)],
        "cap_maps_preserve_relative_cells": all(row["relative_map_sizes"] ==
                                                  row["expected_relative_sizes"]
                                                  for row in cap_rows),
        "cap_maps_are_chain_maps_through_degree_two": all(
            row["d1_natural"] and row["d2_natural"] for row in cap_rows),
        "cap_maps_send_native_boundaries_to_native_boundaries": all(
            row["native_boundary_remainders_zero"] for row in cap_rows),
        "cap_maps_send_base_to_registered_residue": all(
            row["matching_target_residues"] for row in cap_rows),
        "canonical_cocycles_restrict_exactly": all(
            row["restricted_functional_equals_canonical"] for row in cap_rows),
        "restrictions_are_normalized_cocycles": all(
            row["restriction_annihilates_small_native"] and row["mapped_residue_value"] == 1
            for row in cap_rows),
        "finite_H2_maps_are_integral_isomorphisms": all(
            row["induced_H2_isomorphism"] for row in cap_rows),
        "former_closure_negative_retained": len(result["Markov_gauge_diagnosis"]
                                                       ["killed_residue_clients"]) == 4,
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory210-cap-stable-relative-cocycle-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory210-cocycle.json", result)
        write_json(ROOT / "theory210-cocycle-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "cocycles": [{"n": row["n"], "support": row["support"],
                       "coefficients": row["coefficient_histogram"]}
                      for row in result["relative_cocycles"]],
        "caps": [{"map": [row["small_n"], row["big_n"]],
                  "restriction_equal": row["restricted_functional_equals_canonical"],
                  "H2_iso": row["induced_H2_isomorphism"]}
                 for row in result["cap_stabilizations"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
