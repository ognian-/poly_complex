#!/usr/bin/env python3
"""Resolve the TL6 cube quotient by directed and graph-only theta cells."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction

from theory201_math import dyck_pairing, full_binary_trees, tree_dyck
from theory205_diamond_syzygy import IntegralEchelon, modular_rank, serial_chain
from theory205_k7_threefaces import orient_three_boundary
from theory205_threecell_receiver import action_table, parse_chain
from theory206_common import ROOT, finalize_panel, load, seal, write_json


def chain_add(target, source, scalar=Fraction(1)):
    for key, value in source.items():
        candidate = target.get(key, Fraction(0)) + scalar * value
        if candidate:
            target[key] = candidate
        else:
            target.pop(key, None)


def rank(columns):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, index)
    return len(basis.rows)


def directed_theta_families(packet, diamonds):
    table = action_table(packet)
    endpoint_graphs = defaultdict(lambda: defaultdict(set))
    for row in diamonds:
        for witness in row["witnesses"]:
            source, sink = witness["source"], witness["sink"]
            mids = tuple(sorted(table[source, tuple(operation)]
                                for operation in witness["operations"]))
            if len(set(mids)) != 2:
                continue
            endpoint_graphs[(source, sink)][mids].add(row["address"])
    families = {}
    for endpoints, edges in endpoint_graphs.items():
        vertices = sorted({vertex for edge in edges for vertex in edge})
        for triple in itertools.combinations(vertices, 3):
            pairs = list(itertools.combinations(triple, 2))
            if not all(tuple(sorted(pair)) in edges for pair in pairs):
                continue
            choices = [edges[tuple(sorted(pair))] for pair in pairs]
            for faces in itertools.product(*choices):
                if len(set(faces)) != 3:
                    continue
                key = tuple(sorted(faces))
                families.setdefault(key, []).append({
                    "source": endpoints[0], "sink": endpoints[1],
                    "intermediate_vertices": list(triple),
                })
    return families


def graph_theta_families(diamonds):
    """Forget arrow direction but retain registered diamond faces."""
    endpoint_graphs = defaultdict(lambda: defaultdict(set))
    for row in diamonds:
        vertices = set(row["vertices"])
        witness = row["witnesses"][0]
        endpoints = tuple(sorted((witness["source"], witness["sink"])))
        mids = tuple(sorted(vertices - set(endpoints)))
        endpoint_graphs[endpoints][mids].add(row["address"])
        endpoint_graphs[mids][endpoints].add(row["address"])
    families = {}
    for endpoints, edges in endpoint_graphs.items():
        vertices = sorted({vertex for edge in edges for vertex in edge})
        for triple in itertools.combinations(vertices, 3):
            pairs = list(itertools.combinations(triple, 2))
            if not all(tuple(sorted(pair)) in edges for pair in pairs):
                continue
            choices = [edges[tuple(sorted(pair))] for pair in pairs]
            for faces in itertools.product(*choices):
                if len(set(faces)) != 3:
                    continue
                key = tuple(sorted(faces))
                families.setdefault(key, []).append({
                    "endpoints": list(endpoints),
                    "intermediate_vertices": list(triple),
                })
    return families


def oriented_records(families, diamond_boundaries, directed):
    records, columns = [], []
    for address, (faces, witnesses) in enumerate(sorted(families.items())):
        signs = orient_three_boundary(faces, diamond_boundaries)
        chain = {face: signs[face] for face in faces}
        columns.append(chain)
        records.append({
            "address": address, "diamond_faces": list(faces),
            "boundary": serial_chain(chain), "directed": directed,
            "canonical_witness": min(witnesses, key=lambda row: tuple(row.values())),
            "witness_count": len(witnesses),
        })
    return records, columns


def residuals_against(columns, representatives):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, ("receiver", index))
    rows = []
    independent = []
    for index, representative in enumerate(representatives):
        reduced, _ = basis.reduce(representative)
        before = len(basis.rows)
        if reduced:
            basis.add(reduced, ("quotient", index))
        if len(basis.rows) > before:
            independent.append(index)
        rows.append({"representative": index, "residual": serial_chain(reduced),
                     "zero": not reduced})
    return independent, rows


def reflection_data(packet, diamonds, diamond_boundaries, cubes, directed_faces):
    n = 6
    trees = full_binary_trees(7)
    diagrams = [dyck_pairing(tree_dyck(tree)) for tree in trees]
    old_index = {diagram: index for index, diagram in enumerate(diagrams)}
    inverse_relabel = {old: new for new, old in enumerate(packet["vertex_relabel_new_to_old"])}
    vertex = {}
    for old, diagram in enumerate(diagrams):
        reflected = tuple(sorted(tuple(sorted((2 * n - 1 - left, 2 * n - 1 - right)))
                                 for left, right in diagram))
        vertex[inverse_relabel[old]] = inverse_relabel[old_index[reflected]]

    edges = [tuple(row) for row in packet["common_edges"] + packet["tl_only_edges"]]
    edge_index = {edge: index for index, edge in enumerate(edges)}
    edge_map = {}
    for index, (left, right) in enumerate(edges):
        mapped = (vertex[left], vertex[right])
        target = tuple(sorted(mapped))
        edge_map[index] = (edge_index[target], 1 if mapped == target else -1)
    by_vertices = {frozenset(row["vertices"]): row["address"] for row in diamonds}
    diamond_map, diamond_sign = {}, {}
    for row, column in zip(diamonds, diamond_boundaries):
        target = by_vertices[frozenset(vertex[value] for value in row["vertices"])]
        transformed = {}
        for edge, coefficient in column.items():
            mapped_edge, sign = edge_map[edge]
            transformed[mapped_edge] = coefficient * sign
        target_column = diamond_boundaries[target]
        if transformed == target_column:
            sign = 1
        elif transformed == {key: -value for key, value in target_column.items()}:
            sign = -1
        else:
            raise ValueError("reflection does not respect an oriented diamond")
        diamond_map[row["address"]] = target
        diamond_sign[row["address"]] = sign

    def transform(chain):
        result = {}
        for face, coefficient in chain.items():
            result[diamond_map[face]] = coefficient * diamond_sign[face]
        return result

    cube_keys = {tuple(sorted(column)) for column in cubes}
    theta_keys = {tuple(sorted(faces)) for faces in directed_faces}
    cubes_preserved = all(tuple(sorted(transform(column))) in cube_keys for column in cubes)
    theta_preserved = all(tuple(sorted(diamond_map[face] for face in faces)) in theta_keys
                          for faces in directed_faces)
    return {
        "vertex_permutation": [vertex[index] for index in range(132)],
        "diamond_permutation": [diamond_map[index] for index in range(len(diamonds))],
        "diamond_orientation_signs": [diamond_sign[index] for index in range(len(diamonds))],
        "involution": all(vertex[vertex[index]] == index for index in vertex),
        "fixed_vertices": sum(vertex[index] == index for index in vertex),
        "cubes_preserved": cubes_preserved,
        "directed_thetas_preserved": theta_preserved,
        "transform": transform,
    }


def quotient_involution(columns, representatives, transform):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, ("receiver", index))
    for index, representative in enumerate(representatives):
        independent, _ = basis.add(representative, ("quotient", index))
        if not independent:
            raise ValueError("quotient representatives are not independent")
    matrix = []
    for index, representative in enumerate(representatives):
        reduced, provenance = basis.reduce(transform(representative), {("input", index): Fraction(1)})
        if reduced:
            raise ValueError("reflection leaves the full diamond kernel")
        matrix.append([serial_chain({0: -provenance.get(("quotient", target), 0)}).get("0", 0)
                       for target in range(len(representatives))])
    trace = sum(Fraction(matrix[index][index]) for index in range(len(matrix)))
    dimension = len(matrix)
    return {
        "matrix_rows_by_input": matrix,
        "trace": int(trace),
        "plus_eigenspace_dimension": int((dimension + trace) / 2),
        "minus_eigenspace_dimension": int((dimension - trace) / 2),
    }


def support_anatomy(representatives, diamonds):
    rows = []
    for index, representative in enumerate(representatives):
        support = sorted(representative)
        vertices = sorted({vertex for face in support for vertex in diamonds[face]["vertices"]})
        adjacency = {face: set() for face in support}
        for left, right in itertools.combinations(support, 2):
            if len(set(diamonds[left]["vertices"]) & set(diamonds[right]["vertices"])) >= 2:
                adjacency[left].add(right); adjacency[right].add(left)
        components = 0
        unseen = set(support)
        while unseen:
            components += 1
            stack = [unseen.pop()]
            while stack:
                for target in adjacency[stack.pop()] & unseen:
                    unseen.remove(target); stack.append(target)
        rows.append({
            "address": index, "support": support, "support_size": len(support),
            "coefficient_set": sorted({int(value) for value in representative.values()}),
            "diamond_types": dict(sorted(Counter(diamonds[face]["kind"] for face in support).items())),
            "vertex_count": len(vertices), "face_adjacency_components": components,
        })
    return rows


def build(write=False):
    packet = load("theory204-native-k7-tl6-data.json")
    syzygy = load("theory205-diamond-syzygy.json")
    receiver = load("theory205-threecell-receiver.json")
    diamonds = syzygy["diamonds"]
    diamond_boundaries = [parse_chain(row["boundary"]) for row in diamonds]
    cube_boundaries = [parse_chain(row["boundary"]) for row in receiver["cubes"]]
    representatives = [parse_chain(row) for row in receiver["residual_quotient"]["representatives"]]

    directed_families = directed_theta_families(packet, diamonds)
    graph_families = graph_theta_families(diamonds)
    directed_records, directed_boundaries = oriented_records(
        directed_families, diamond_boundaries, True)
    graph_records, graph_boundaries = oriented_records(graph_families, diamond_boundaries, False)
    directed_keys = set(directed_families)
    graph_only = [row for row in graph_records
                  if tuple(row["diamond_faces"]) not in directed_keys]
    graph_only_boundaries = [parse_chain(row["boundary"]) for row in graph_only]

    directed_independent, directed_reductions = residuals_against(
        cube_boundaries + directed_boundaries, representatives)
    graph_independent, graph_reductions = residuals_against(
        cube_boundaries + graph_boundaries, representatives)
    reflection = reflection_data(packet, diamonds, diamond_boundaries, cube_boundaries,
                                 directed_families)
    old_action = quotient_involution(cube_boundaries, representatives, reflection["transform"])
    last_representatives = [parse_chain(row["residual"])
                            for row in directed_reductions if not row["zero"]]
    last_action = quotient_involution(cube_boundaries + directed_boundaries,
                                      last_representatives, reflection["transform"])

    directed_rank = rank(directed_boundaries)
    graph_rank = rank(graph_boundaries)
    cube_directed_rank = rank(cube_boundaries + directed_boundaries)
    cube_graph_rank = rank(cube_boundaries + graph_boundaries)
    primes = (2, 3, 5, 101, 1009)
    modular = {str(prime): modular_rank(cube_boundaries + directed_boundaries,
                                         len(diamonds), prime) for prime in primes}
    exceptional = last_representatives[0]
    exceptional_faces = tuple(sorted(exceptional))
    exceptional_graph = next(row for row in graph_only
                             if tuple(row["diamond_faces"]) == exceptional_faces)

    result = seal({
        "schema": "Theory206-TL6-theta-residual-v1",
        "parent_digests": {"diamond": syzygy["digest"], "cube": receiver["digest"]},
        "residual_support_anatomy": support_anatomy(representatives, diamonds),
        "directed_theta_cells": directed_records,
        "directed_theta_count": len(directed_records),
        "directed_theta_rank": directed_rank,
        "cube_plus_directed_theta_rank": cube_directed_rank,
        "cube_plus_directed_theta_modular_ranks": modular,
        "directed_theta_quotient": {
            "dimension": len(directed_independent),
            "independent_source_representatives": directed_independent,
            "reductions": directed_reductions,
        },
        "graph_theta_control": {
            "count": len(graph_records), "rank": graph_rank,
            "graph_only_count": len(graph_only),
            "graph_only_cells": graph_only,
            "cube_plus_graph_rank": cube_graph_rank,
            "remaining_quotient_dimension": len(graph_independent),
        },
        "exceptional_residual": {
            "chain": serial_chain(exceptional),
            "diamond_faces": list(exceptional_faces),
            "graph_theta_witness": exceptional_graph["canonical_witness"],
            "directed_theta_authorized": exceptional_faces in directed_keys,
            "diagnosis": (
                "a registered three-square graph sphere whose third path is a cospan under "
                "the operation arrows; graph incidence fills it, directed composition does not"
            ),
        },
        "reflection": {key: value for key, value in reflection.items() if key != "transform"},
        "old_residual_reflection_action": old_action,
        "exceptional_reflection_action": last_action,
        "catalan_fourteen_test": {
            "dimension_equals_C4": len(representatives) == 14,
            "natural_C4_basis_constructed": False,
            "receiver_stable": False,
            "theta_enriched_dimension": len(directed_independent),
            "verdict": "numerical coincidence only; no Catalan module is promoted",
        },
        "authority": "exact finite directed-incidence and rational/modular quotient computation",
        "scope_stop": "Graph-only theta cells remain hostile controls until a planar or globular filler is constructed.",
    })
    checks = {
        "fourteen_support_profiles": len(result["residual_support_anatomy"]) == 14,
        "sixty_four_directed_thetas": len(directed_records) == 64,
        "every_directed_theta_closes": all(
            not _sum_diamond_chain(chain, diamond_boundaries)
            for chain in directed_boundaries),
        "directed_theta_rank_sixty_four": directed_rank == 64,
        "directed_thetas_fill_thirteen_new_directions": cube_directed_rank == 434,
        "modular_rank_434": set(modular.values()) == {434},
        "one_exceptional_direction": len(directed_independent) == 1,
        "exceptional_chain_is_777_778_779": serial_chain(exceptional) == {"777": 1, "778": -1, "779": 1},
        "exceptional_not_directed": not result["exceptional_residual"]["directed_theta_authorized"],
        "graph_control_has_86_thetas": len(graph_records) == 86 and len(graph_only) == 22,
        "graph_erasure_fills_all_fourteen": cube_graph_rank == 435 and not graph_independent,
        "reflection_is_native_involution": reflection["involution"] and
            reflection["cubes_preserved"] and reflection["directed_thetas_preserved"],
        "catalan_identification_rejected": not result["catalan_fourteen_test"]["natural_C4_basis_constructed"],
    }
    panel = finalize_panel({
        "schema": "Theory206-TL6-theta-residual-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory206-residual.json", result)
        write_json(ROOT / "theory206-residual-computation-panel.json", panel)
    return panel, result


def _sum_diamond_chain(chain, diamond_boundaries):
    total = {}
    for face, coefficient in chain.items():
        chain_add(total, diamond_boundaries[face], coefficient)
    return total


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "directed_thetas": result["directed_theta_count"],
        "cube_theta_rank": result["cube_plus_directed_theta_rank"],
        "remaining": result["directed_theta_quotient"]["dimension"],
        "exceptional": result["exceptional_residual"],
        "reflection": result["old_residual_reflection_action"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
