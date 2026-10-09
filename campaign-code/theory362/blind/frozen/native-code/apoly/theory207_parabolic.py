#!/usr/bin/env python3
"""Catalan-indexed rank-two parabolic residue spheres for finite TL actions."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction

from theory200_math import noncrossing_pairings
from theory201_math import (
    dyck_pairing, full_binary_trees, tl_generator_pairing, tl_multiply, tree_dyck,
)
from theory204_k7_two_lift import boundary, canonical_cycle, operations_commute
from theory205_diamond_syzygy import IntegralEchelon
from theory207_common import ROOT, finalize_panel, seal, serial_chain, write_json


def catalan(n):
    return math.comb(2 * n, n) // (n + 1)


def exact_rank(columns):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, index)
    return len(basis.rows)


def position_label(n, position):
    return ("T", position) if position < n else ("B", 2 * n - 1 - position)


def factor_key(n, diagram, slot):
    """Outside factors of a block-diagonal TL_i tensor TL3 tensor TL_j diagram."""
    intervals = ((0, slot), (slot, slot + 3), (slot + 3, n))
    groups = [[] for _ in intervals]
    for left, right in diagram:
        labels = (position_label(n, left), position_label(n, right))
        locations = []
        for _side, index in labels:
            locations.append(next((block for block, (lo, hi) in enumerate(intervals)
                                   if lo <= index < hi), None))
        if None in locations or locations[0] != locations[1]:
            return None
        block = locations[0]
        offset = intervals[block][0]
        groups[block].append(tuple(sorted((side, index - offset) for side, index in labels)))
    return tuple(tuple(sorted(group)) for group in groups)


def action_data(n):
    trees = full_binary_trees(n + 1)
    diagrams = [dyck_pairing(tree_dyck(tree)) for tree in trees]
    diagram_index = {diagram: index for index, diagram in enumerate(diagrams)}
    generators = [tl_generator_pairing(n, index) for index in range(n - 1)]
    operations = [(side, index) for side in ("L", "R") for index in range(n - 1)]
    full, active = {}, {}
    for source, diagram in enumerate(diagrams):
        for side, index in operations:
            pair = ((generators[index], diagram) if side == "L"
                    else (diagram, generators[index]))
            loops, target = tl_multiply(n, *pair)
            target_index = diagram_index[target]
            full[source, (side, index)] = (target_index, loops)
            if loops == 0 and target_index != source:
                active[source, (side, index)] = target_index
    edges = sorted({tuple(sorted((source, target)))
                    for (source, _operation), target in active.items()})
    return {
        "n": n, "diagrams": diagrams, "operations": operations,
        "full": full, "active": active, "edges": edges,
    }


def diamond_data(action):
    diagrams, operations, active, edges = (
        action["diagrams"], action["operations"], action["active"], action["edges"])
    edge_index = {edge: index for index, edge in enumerate(edges)}
    adjacency = [set() for _ in diagrams]
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    families = defaultdict(list)
    for source in range(len(diagrams)):
        for first, second in itertools.combinations(operations, 2):
            if not operations_commute(first, second):
                continue
            a, b = active.get((source, first)), active.get((source, second))
            if a is None or b is None or a == b:
                continue
            sink = active.get((a, second))
            if sink is None or sink != active.get((b, first)):
                continue
            cycle = canonical_cycle((source, a, sink, b))
            if len(set(cycle)) != 4:
                continue
            chords = sum(right_vertex in adjacency[left_vertex]
                         for left_vertex, right_vertex in itertools.combinations(cycle, 2))
            if chords != 4:
                continue
            families[cycle].append({
                "source": source, "sink": sink,
                "operations": (first, second),
                "intermediates": tuple(sorted((a, b))),
            })
    cycles = sorted(families)
    return {
        "cycles": cycles, "families": families,
        "boundaries": [boundary(cycle, edge_index) for cycle in cycles],
        "edge_index": edge_index,
    }


def normalize_dependency(relation):
    relation = dict(relation)
    if relation and relation[min(relation)] < 0:
        relation = {key: -value for key, value in relation.items()}
    return relation


def orbit_partition(action, slot):
    local = {(side, index) for side in ("L", "R") for index in (slot, slot + 1)}
    unseen = set(range(len(action["diagrams"])))
    result = []
    while unseen:
        root = min(unseen)
        orbit, stack = {root}, [root]
        while stack:
            source = stack.pop()
            for operation in local:
                target = action["full"][source, operation][0]
                if target not in orbit:
                    orbit.add(target)
                    stack.append(target)
        unseen -= orbit
        result.append(tuple(sorted(orbit)))
    return local, result


def parabolic_client(n):
    action = action_data(n)
    diamonds = diamond_data(action)
    cycles, families, boundaries = (
        diamonds["cycles"], diamonds["families"], diamonds["boundaries"])
    residues, orbit_profiles = [], Counter()
    slot_profiles = []
    for slot in range(n - 2):
        local, orbits = orbit_partition(action, slot)
        slot_residues = []
        for orbit in orbits:
            orbit_set = set(orbit)
            faces = [address for address, cycle in enumerate(cycles)
                     if set(cycle) <= orbit_set and any(
                         set(witness["operations"]) <= local
                         for witness in families[cycle])]
            local_edges = sorted({edge for face in faces for edge in boundaries[face]})
            basis, dependencies = IntegralEchelon(), []
            for face in faces:
                independent, relation = basis.add(boundaries[face], face)
                if not independent:
                    dependencies.append(normalize_dependency(relation))
            h2 = len(dependencies)
            h1 = len(local_edges) - (len(orbit) - 1) - len(basis.rows)
            orbit_profiles[len(orbit), len(local_edges), len(faces), h1, h2] += 1
            if len(orbit) != 5 or h2 != 1:
                continue
            keys = {factor_key(n, action["diagrams"][vertex], slot) for vertex in orbit}
            if None in keys or len({(key[0], key[2]) for key in keys}) != 1:
                raise ValueError("five-state orbit did not retain fixed outside factors")
            local_factors = {key[1] for key in keys}
            outside = next(iter({(key[0], key[2]) for key in keys}))
            row = {
                "n": n, "slot": slot, "orbit": list(orbit),
                "faces": faces, "edges": local_edges,
                "fundamental_cycle": serial_chain(dependencies[0]),
                "cell_profile": [len(orbit), len(local_edges), len(faces)],
                "boundary_ranks": [len(orbit) - 1, len(basis.rows)],
                "homology_ranks": [1, h1, h2],
                "outside_factor_key": outside,
                "local_factor_count": len(local_factors),
            }
            slot_residues.append(row)
            residues.append(row)
        expected = catalan(slot) * catalan(n - 3 - slot)
        slot_profiles.append({
            "slot": slot, "left_catalan": catalan(slot),
            "right_catalan": catalan(n - 3 - slot),
            "expected_product": expected, "spherical_residues": len(slot_residues),
            "outside_factor_keys_unique": len({str(row["outside_factor_key"])
                                                for row in slot_residues}),
        })
    return {
        "n": n, "vertices": len(action["diagrams"]), "edges": len(action["edges"]),
        "diamonds": len(cycles), "slot_profiles": slot_profiles,
        "residue_count": len(residues), "expected_catalan": catalan(n - 2),
        "residues": residues,
        "orbit_profile": [
            {"orbit_vertices": key[0], "orbit_edges": key[1], "orbit_faces": key[2],
             "h1": key[3], "h2": key[4], "count": count}
            for key, count in sorted(orbit_profiles.items())
        ],
    }


def build(write=False):
    clients = [parabolic_client(n) for n in range(3, 9)]
    result = seal({
        "schema": "Theory207-parabolic-A2-residue-census-v1",
        "clients": clients,
        "residue_count_sequence": [row["residue_count"] for row in clients],
        "catalan_sequence": [catalan(n - 2) for n in range(3, 9)],
        "total_addressed_residues": sum(row["residue_count"] for row in clients),
        "theorem_schema": (
            "A block-diagonal TL_i tensor TL3 tensor TL_j orbit is a five-state integral "
            "two-sphere; at slot i there are C_i C_j such orbits, and Catalan convolution "
            "gives C_(n-2) addressed rank-two residue spheres in TL_n."
        ),
        "authority": "exact finite TL multiplication, addressed incidence, and rational/integral echelon certificates",
        "scope_stop": "The census does not yet show that these spheres span or become homologous globally.",
    })
    checks = {
        "six_exact_clients": [row["n"] for row in clients] == list(range(3, 9)),
        "catalan_vertex_counts": [row["vertices"] for row in clients] ==
            [5, 14, 42, 132, 429, 1430],
        "catalan_residue_counts": result["residue_count_sequence"] == [1, 2, 5, 14, 42, 132],
        "slotwise_convolution": all(
            slot["spherical_residues"] == slot["expected_product"]
            for row in clients for slot in row["slot_profiles"]),
        "explicit_outside_factor_bijection": all(
            slot["outside_factor_keys_unique"] == slot["expected_product"]
            for row in clients for slot in row["slot_profiles"]),
        "every_residue_is_563_sphere": all(
            residue["cell_profile"] == [5, 6, 3] and
            residue["boundary_ranks"] == [4, 2] and
            residue["homology_ranks"] == [1, 0, 1]
            for row in clients for residue in row["residues"]),
        "local_factor_is_full_TL3": all(
            residue["local_factor_count"] == 5
            for row in clients for residue in row["residues"]),
        "no_other_local_H2_profile": all(
            profile["h2"] == 0 or
            (profile["orbit_vertices"], profile["orbit_edges"], profile["orbit_faces"],
             profile["h1"], profile["h2"]) == (5, 6, 3, 0, 1)
            for row in clients for profile in row["orbit_profile"]),
        "deleted_face_kills_local_H2": all(
            len(residue["fundamental_cycle"]) == 3 and
            all(value not in (0, "0") for value in residue["fundamental_cycle"].values())
            for row in clients for residue in row["residues"]),
        "total_196_addressed": result["total_addressed_residues"] == 196,
    }
    panel = finalize_panel({
        "schema": "Theory207-parabolic-A2-residue-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory207-parabolic.json", result)
        write_json(ROOT / "theory207-parabolic-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "residue_counts": result["residue_count_sequence"],
        "total": result["total_addressed_residues"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
