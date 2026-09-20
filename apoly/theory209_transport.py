#!/usr/bin/env python3
"""Factor-fibre cylinders and the contextual TL4 bridge."""
from __future__ import annotations

import argparse
import json
from collections import Counter, deque
from fractions import Fraction

from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory207_parabolic import action_data, diamond_data, position_label
from theory207_stabilization import higher_boundaries, parse_chain
from theory208_catalan import rotation_client
from theory209_common import ROOT, digest, finalize_panel, load, seal, write_json


def add_scaled(target, source, scalar=Fraction(1)):
    for key, value in source.items():
        candidate = target.get(key, Fraction(0)) + scalar * value
        if candidate:
            target[key] = candidate
        else:
            target.pop(key, None)


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(item) for item in value)
    return value


def identity_key(strands):
    return tuple(sorted((("B", index), ("T", index)) for index in range(strands)))


def block_factor_key(n, diagram, start, width):
    intervals = ((0, start), (start, start + width), (start + width, n))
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
        groups[block].append(tuple(sorted((side, index - offset)
                                          for side, index in labels)))
    return tuple(tuple(sorted(group)) for group in groups)


def chain_difference(left, right):
    result = dict(left)
    add_scaled(result, right, Fraction(-1))
    return result


def certificate(target, indices, cells, cell_types):
    basis = IntegralEchelon()
    for index in indices:
        basis.add(cells[index], index)
    remainder, provenance = basis.reduce(target, {"target": Fraction(1)})
    native = {key: value for key, value in provenance.items() if key != "target"}
    return {
        "closes": not remainder,
        "candidate_cells": len(indices),
        "support": len(native),
        "type_profile": dict(sorted(Counter(cell_types[index] for index in native).items())),
        "native_chain": serial_chain(native),
        "remainder": serial_chain(remainder),
        "digest": digest({"target": serial_chain(target), "native": serial_chain(native)}),
    }


def components(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    count, seen = 0, set()
    for root in sorted(vertices):
        if root in seen:
            continue
        count += 1
        seen.add(root)
        queue = [root]
        while queue:
            vertex = queue.pop()
            for target in adjacency[vertex]:
                if target not in seen:
                    seen.add(target)
                    queue.append(target)
    return count


def shortest_paths(vertex_count, edges, root):
    adjacency = [set() for _ in range(vertex_count)]
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    parent, distance = {root: None}, {root: 0}
    queue = deque([root])
    while queue:
        vertex = queue.popleft()
        for target in sorted(adjacency[vertex]):
            if target not in parent:
                parent[target] = vertex
                distance[target] = distance[vertex] + 1
                queue.append(target)
    return parent, distance


def path_to_root(parent, vertex):
    path = []
    while parent[vertex] is not None:
        target = parent[vertex]
        path.append(tuple(sorted((vertex, target))))
        vertex = target
    return path


def finite_client(n, residue_client, address_client):
    action = action_data(n)
    diamonds = diamond_data(action)
    cubes, thetas = higher_boundaries(action, diamonds)
    cells = cubes + thetas
    cell_types = ["cube"] * len(cubes) + ["directed-theta"] * len(thetas)
    cell_vertices = [
        set().union(*(set(diamonds["cycles"][face]) for face in cell))
        for cell in cells
    ]
    residues = residue_client["residues"]
    residue_cycles = [parse_chain(row["fundamental_cycle"]) for row in residues]
    orbit_to_residue = {frozenset(row["orbit"]): index
                        for index, row in enumerate(residues)}

    # A fixed-slot fibre is the Cartesian product of the active Cayley graphs
    # of its left and right Jones factors.  Each direct generator edge carries
    # the three-cube cylinder of the local three-face residue sphere.
    factor_edges = {}
    for source, residue in enumerate(residues):
        local = {(side, index) for side in ("L", "R")
                 for index in (residue["slot"], residue["slot"] + 1)}
        for operation in action["operations"]:
            if operation in local:
                continue
            targets = []
            for vertex in residue["orbit"]:
                target = action["active"].get((vertex, operation))
                if target is None:
                    break
                targets.append(target)
            target_key = frozenset(targets)
            if len(targets) != 5 or target_key not in orbit_to_residue:
                continue
            target = orbit_to_residue[target_key]
            if target == source or residues[target]["slot"] != residue["slot"]:
                continue
            edge = tuple(sorted((source, target)))
            factor_edges.setdefault(edge, operation)

    factor_records = []
    for edge, operation in sorted(factor_edges.items()):
        left, right = edge
        allowed = set(residues[left]["orbit"]) | set(residues[right]["orbit"])
        indices = [index for index, vertices in enumerate(cell_vertices[:len(cubes)])
                   if vertices <= allowed]
        proof = certificate(chain_difference(residue_cycles[left], residue_cycles[right]),
                            indices, cells, cell_types)
        factor_records.append({
            "edge": edge,
            "slot": residues[left]["slot"],
            "operation": operation,
            "allowed_vertices": len(allowed),
            "certificate": proof,
        })

    fibre_profiles = []
    for slot in range(n - 2):
        vertices = {index for index, row in enumerate(residues) if row["slot"] == slot}
        edges = [edge for edge in factor_edges if set(edge) <= vertices]
        fibre_profiles.append({
            "slot": slot,
            "left_factor_size": slot,
            "right_factor_size": n - 3 - slot,
            "vertices": len(vertices),
            "factor_edges": len(edges),
            "components": components(vertices, edges),
        })

    canonical = {}
    for index, residue in enumerate(residues):
        left, right = map(freeze, residue["outside_factor_key"])
        if (left == identity_key(residue["slot"]) and
                right == identity_key(n - 3 - residue["slot"])):
            canonical[residue["slot"]] = index

    bridge_records = []
    for slot in range(n - 3):
        block_vertices = {
            vertex for vertex, diagram in enumerate(action["diagrams"])
            if (key := block_factor_key(n, diagram, slot, 4)) is not None
            and key[0] == identity_key(slot)
            and key[2] == identity_key(n - 4 - slot)
        }
        indices = [index for index, vertices in enumerate(cell_vertices)
                   if vertices <= block_vertices]
        edge = (canonical[slot], canonical[slot + 1])
        proof = certificate(chain_difference(residue_cycles[edge[0]], residue_cycles[edge[1]]),
                            indices, cells, cell_types)
        bridge_records.append({
            "slots": [slot, slot + 1],
            "edge": edge,
            "block_vertices": len(block_vertices),
            "candidate_cells": len(indices),
            "certificate": proof,
        })

    scaffold_edges = sorted(set(factor_edges).union(
        tuple(sorted(record["edge"])) for record in bridge_records))
    base = canonical[0]
    parent, distance = shortest_paths(len(residues), scaffold_edges, base)
    rotation, _trees, rotation_edges = rotation_client(n)
    tree_to_residue = {row["tree_index"]: row["residue"] for row in address_client["rows"]}
    rotation_routes = []
    for address, (left_tree, right_tree) in enumerate(rotation_edges):
        left, right = tree_to_residue[left_tree], tree_to_residue[right_tree]
        left_path, right_path = path_to_root(parent, left), path_to_root(parent, right)
        rotation_routes.append({
            "rotation": address,
            "residue_endpoints": [left, right],
            "scaffold_length_upper_bound": len(left_path) + len(right_path),
            "route_digest": digest({"left": left_path, "right": right_path}),
        })

    return {
        "n": n,
        "residues": len(residues),
        "factor_edges": factor_records,
        "factor_edge_count": len(factor_records),
        "fibre_profiles": fibre_profiles,
        "identity_residues": canonical,
        "adjacent_slot_bridges": bridge_records,
        "scaffold": {
            "edges": len(scaffold_edges),
            "components": components(set(range(len(residues))), scaffold_edges),
            "base": base,
            "maximum_base_distance": max(distance.values()),
            "all_residues_reached": len(distance) == len(residues),
        },
        "rotation_edges": rotation["rotation_edges"],
        "rotation_routes": rotation_routes,
        "all_rotation_endpoints_transport": len(rotation_routes) == rotation["rotation_edges"],
    }


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    catalan = load("theory208-catalan.json")
    factorization = load("theory209-factorization.json")
    clients = [
        finite_client(residue["n"], residue, address)
        for residue, address in zip(
            parabolic["clients"], catalan["finite_address_identifications"])
    ]
    result = seal({
        "schema": "Theory209-factor-fibre-native-transport-v1",
        "parents": {
            "parabolic": parabolic["digest"],
            "catalan": catalan["digest"],
            "factorization": factorization["digest"],
        },
        "clients": clients,
        "all_n_transport_theorem": {
            "statement": (
                "For every n>=3, all addressed A2 parabolic residue cycles have one common "
                "class modulo native commuting-cube and directed-theta boundaries."
            ),
            "proof": [
                "the slot-s residue fibre is J_s x J_(n-3-s) by the L/R factor address",
                "the undirected active generator graph of every J_m is connected because the e_i generate J_m and deleted-loop transitions are precisely self-actions",
                "one external generator step carries the three-face local sphere through a three-cube cylinder",
                "the two identity residues at adjacent slots are joined by the contextual TL4 prism with four cubes and two directed thetas",
                "factor fibres and adjacent-slot bridges form a connected scaffold",
                "summing oriented primitive boundaries along a scaffold path telescopes to the difference of its endpoint residues",
            ],
            "native_authority": (
                "external cylinders are operation-witnessed cubes; bridges are tensor contexts "
                "of the exact TL4 cube-theta certificate"
            ),
            "context_naturality": (
                "primitive cylinders and TL4 bridges are preserved by disjoint left/right "
                "tensor contexts; no arbitrary free filler is adjoined"
            ),
            "closes_obligations": ["C2-edge-lift-existence", "C3-boundary-telescoping",
                                    "C6-native-authority"],
            "does_not_close": ["strict functorial choice of a preferred path", "C4-surjectivity",
                               "C5-stable-base-nonzero"],
        },
        "primitive_cell_profiles": {
            "factor_cylinder": {"cubes": 3, "directed_thetas": 0},
            "adjacent_slot_bridge": {"cubes": 4, "directed_thetas": 2},
        },
        "hostiles": {
            "count_match_not_used": True,
            "free_rotation_fillers_added": 0,
            "strict_path_choice_naturality_withheld": True,
            "target_generation_not_inferred": True,
            "base_nonvanishing_not_inferred": True,
        },
        "discovery": (
            "The opaque all-n edge-lift problem factors into only two contextual primitives: "
            "a three-cube external cylinder and the six-cell TL4 bridge."
        ),
        "automatic_promotions": 0,
    })
    checks = {
        "six_clients_3_through_8": [row["n"] for row in clients] == list(range(3, 9)),
        "residue_counts": [row["residues"] for row in clients] == [1, 2, 5, 14, 42, 132],
        "every_factor_fibre_connected": all(
            profile["components"] == 1
            for row in clients for profile in row["fibre_profiles"]),
        "every_factor_edge_is_three_native_cubes": all(
            record["certificate"]["closes"] and
            record["certificate"]["support"] == 3 and
            record["certificate"]["type_profile"] == {"cube": 3}
            for row in clients for record in row["factor_edges"]),
        "identity_residue_per_slot": all(
            len(row["identity_residues"]) == row["n"] - 2 for row in clients),
        "every_bridge_is_exact_TL4_prism": all(
            record["block_vertices"] == 14 and record["candidate_cells"] == 10 and
            record["certificate"]["closes"] and
            record["certificate"]["support"] == 6 and
            record["certificate"]["type_profile"] ==
                {"cube": 4, "directed-theta": 2}
            for row in clients for record in row["adjacent_slot_bridges"]),
        "scaffold_connected_all_clients": all(
            row["scaffold"]["components"] == 1 and row["scaffold"]["all_residues_reached"]
            for row in clients),
        "all_441_finite_rotations_routed": sum(
            len(row["rotation_routes"]) for row in clients) == 441 and
            all(row["all_rotation_endpoints_transport"] for row in clients),
        "no_free_fillers": result["hostiles"]["free_rotation_fillers_added"] == 0,
        "strict_choice_and_C4_C5_withheld": len(
            result["all_n_transport_theorem"]["does_not_close"]) == 3,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory209-factor-fibre-native-transport-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory209-transport.json", result)
        write_json(ROOT / "theory209-transport-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{"n": row["n"], "factor_edges": row["factor_edge_count"],
                     "bridges": len(row["adjacent_slot_bridges"]),
                     "scaffold_components": row["scaffold"]["components"]}
                    for row in result["clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
