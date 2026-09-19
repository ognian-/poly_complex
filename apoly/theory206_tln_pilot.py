#!/usr/bin/env python3
"""Nearby finite TL_n action clients for cube/theta residual stabilization."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction

from theory201_math import (
    dyck_pairing, full_binary_trees, tl_generator_pairing, tl_multiply, tree_dyck,
)
from theory204_k7_two_lift import boundary, canonical_cycle, operations_commute
from theory205_diamond_syzygy import IntegralEchelon
from theory205_k7_threefaces import orient_three_boundary
from theory206_common import ROOT, finalize_panel, seal, write_json


def exact_rank(columns):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, index)
    return len(basis.rows)


def client(n):
    trees = full_binary_trees(n + 1)
    diagrams = [dyck_pairing(tree_dyck(tree)) for tree in trees]
    diagram_index = {diagram: index for index, diagram in enumerate(diagrams)}
    generators = [tl_generator_pairing(n, index) for index in range(n - 1)]
    operations = [(side, index) for side in ("L", "R") for index in range(n - 1)]
    table = {}
    for source, diagram in enumerate(diagrams):
        for side, index in operations:
            pair = ((generators[index], diagram) if side == "L"
                    else (diagram, generators[index]))
            loops, target = tl_multiply(n, *pair)
            if loops == 0 and target in diagram_index and diagram_index[target] != source:
                table[source, (side, index)] = diagram_index[target]
    edges = sorted({tuple(sorted((source, target))) for (source, _op), target in table.items()})
    edge_index = {edge: index for index, edge in enumerate(edges)}
    adjacency = [set() for _ in diagrams]
    for left, right in edges:
        adjacency[left].add(right); adjacency[right].add(left)

    diamond_families = defaultdict(list)
    for source in range(len(diagrams)):
        for left, right in itertools.combinations(operations, 2):
            if not operations_commute(left, right):
                continue
            a, b = table.get((source, left)), table.get((source, right))
            if a is None or b is None or a == b:
                continue
            sink_left = table.get((a, right))
            sink_right = table.get((b, left))
            if sink_left is None or sink_left != sink_right:
                continue
            sink = sink_left
            cycle = canonical_cycle((source, a, sink, b))
            if len(set(cycle)) != 4:
                continue
            chord_count = sum(right_vertex in adjacency[left_vertex]
                              for left_vertex, right_vertex in itertools.combinations(cycle, 2))
            if chord_count != 4:
                continue
            diamond_families[cycle].append({
                "source": source, "sink": sink,
                "operations": (left, right),
                "intermediates": tuple(sorted((a, b))),
            })
    diamond_cycles = sorted(diamond_families)
    diamond_boundaries = [boundary(cycle, edge_index) for cycle in diamond_cycles]
    diamond_address = {frozenset(cycle): index for index, cycle in enumerate(diamond_cycles)}

    cube_families = {}
    for source in range(len(diagrams)):
        for triple in itertools.combinations(operations, 3):
            if not all(operations_commute(left, right)
                       for left, right in itertools.combinations(triple, 2)):
                continue
            vertices = {0: source}; valid = True
            for mask in range(1, 8):
                selected = [triple[index] for index in range(3) if mask >> index & 1]
                outcomes = set()
                for permutation in itertools.permutations(selected):
                    target = source
                    for operation in permutation:
                        target = table.get((target, operation))
                        if target is None:
                            break
                    outcomes.add(target)
                if None in outcomes or len(outcomes) != 1:
                    valid = False; break
                vertices[mask] = outcomes.pop()
            if not valid or len(set(vertices.values())) != 8:
                continue
            faces = []
            for coordinate in range(3):
                for bit in (0, 1):
                    key = frozenset(value for mask, value in vertices.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in diamond_address:
                        valid = False; break
                    faces.append(diamond_address[key])
                if not valid:
                    break
            if valid:
                cube_families.setdefault(tuple(sorted(faces)), (source, triple))
    cube_boundaries = []
    for faces in sorted(cube_families):
        signs = orient_three_boundary(faces, diamond_boundaries)
        cube_boundaries.append({face: signs[face] for face in faces})

    endpoint_graphs = defaultdict(lambda: defaultdict(set))
    for address, witnesses in enumerate(diamond_families[cycle] for cycle in diamond_cycles):
        for witness in witnesses:
            endpoint_graphs[(witness["source"], witness["sink"])][
                witness["intermediates"]].add(address)
    theta_families = {}
    for endpoints, path_graph in endpoint_graphs.items():
        mids = sorted({vertex for edge in path_graph for vertex in edge})
        for triple in itertools.combinations(mids, 3):
            pairs = list(itertools.combinations(triple, 2))
            if all(tuple(sorted(pair)) in path_graph for pair in pairs):
                for faces in itertools.product(*(path_graph[tuple(sorted(pair))] for pair in pairs)):
                    if len(set(faces)) == 3:
                        theta_families.setdefault(tuple(sorted(faces)), (endpoints, triple))
    theta_boundaries = []
    for faces in sorted(theta_families):
        signs = orient_three_boundary(faces, diamond_boundaries)
        theta_boundaries.append({face: signs[face] for face in faces})

    boundary_rank = exact_rank(diamond_boundaries)
    cube_rank = exact_rank(cube_boundaries)
    cube_theta_rank = exact_rank(cube_boundaries + theta_boundaries)
    components = 0; unseen = set(range(len(diagrams)))
    while unseen:
        components += 1; stack = [unseen.pop()]
        while stack:
            for target in adjacency[stack.pop()] & unseen:
                unseen.remove(target); stack.append(target)
    cycle_rank = len(edges) - len(diagrams) + components
    return {
        "n": n, "vertices": len(diagrams), "operations": len(operations),
        "edges": len(edges), "components": components, "graph_cycle_rank": cycle_rank,
        "diamonds": len(diamond_cycles), "diamond_boundary_rank": boundary_rank,
        "diamond_syzygy_rank": len(diamond_cycles) - boundary_rank,
        "cubes": len(cube_boundaries), "cube_boundary_rank": cube_rank,
        "directed_thetas": len(theta_boundaries),
        "cube_theta_boundary_rank": cube_theta_rank,
        "cube_only_residual": len(diamond_cycles) - boundary_rank - cube_rank,
        "cube_theta_residual": len(diamond_cycles) - boundary_rank - cube_theta_rank,
        "all_diamond_cycles_span_graph_cycles": boundary_rank == cycle_rank,
    }


def build(write=False):
    rows = [client(n) for n in range(3, 7)]
    result = seal({
        "schema": "Theory206-nearby-TLn-higher-coherence-pilot-v1",
        "clients": rows,
        "sequence_fields": {
            key: [row[key] for row in rows]
            for key in ("vertices", "edges", "diamonds", "diamond_syzygy_rank",
                        "cubes", "cube_boundary_rank", "directed_thetas",
                        "cube_theta_boundary_rank", "cube_theta_residual")
        },
        "interpretation": (
            "The directed-theta enrichment is tested at four adjacent finite Catalan sizes; "
            "the data expose size dependence and do not authorize an asymptotic formula."
        ),
        "authority": "exact finite TL diagram multiplication and sparse rational incidence ranks",
    })
    tl6 = rows[-1]
    checks = {
        "four_adjacent_clients": [row["n"] for row in rows] == [3, 4, 5, 6],
        "catalan_vertex_counts": [row["vertices"] for row in rows] == [5, 14, 42, 132],
        "all_graphs_connected": all(row["components"] == 1 for row in rows),
        "diamond_spans_cycle_space": all(row["all_diamond_cycles_span_graph_cycles"] for row in rows),
        "residuals_nonnegative": all(row["cube_theta_residual"] >= 0 for row in rows),
        "TL6_edges_reproduced": tl6["edges"] == 476,
        "TL6_diamonds_reproduced": tl6["diamonds"] == 780 and tl6["diamond_syzygy_rank"] == 435,
        "TL6_cubes_reproduced": tl6["cubes"] == 611 and tl6["cube_boundary_rank"] == 421,
        "TL6_thetas_reproduced": tl6["directed_thetas"] == 64 and
            tl6["cube_theta_boundary_rank"] == 434,
        "TL6_residual_one_reproduced": tl6["cube_theta_residual"] == 1,
    }
    panel = finalize_panel({
        "schema": "Theory206-nearby-TLn-higher-coherence-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory206-tln-pilot.json", result)
        write_json(ROOT / "theory206-tln-pilot-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "clients": result["clients"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
