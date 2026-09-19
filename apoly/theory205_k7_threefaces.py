#!/usr/bin/env python3
"""Complete addressed K7 face lattice through three-cells."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, deque
from fractions import Fraction

from theory201_math import full_binary_trees, tree_rotations
from theory204_k7_two_lift import add_scaled, boundary, induced_cycles
from theory205_common import ROOT, finalize_panel, seal, write_json
from theory205_diamond_syzygy import IntegralEchelon, modular_rank, serial_chain


def tree_diagonals(tree):
    """Map a seven-leaf binary tree to its octagon triangulation."""
    diagonals = []

    def visit(node, start, is_root=False):
        if node == "x":
            return start + 1
        split = visit(node[0], start)
        end = visit(node[1], split)
        if not is_root:
            diagonals.append((start, end))
        return end

    end = visit(tree, 0, True)
    assert end == 7 and len(diagonals) == 5
    return frozenset(diagonals)


def face_sets(triangulations, dimension):
    required = 5 - dimension
    return sorted({frozenset(subset) for triangulation in triangulations
                   for subset in itertools.combinations(sorted(triangulation), required)},
                  key=lambda row: tuple(sorted(row)))


def supporting_vertices(required, triangulations):
    return tuple(index for index, triangulation in enumerate(triangulations)
                 if required <= triangulation)


def orient_three_boundary(incident_faces, two_boundaries):
    """Orient the connected boundary sphere by edge cancellation."""
    edge_occurrences = {}
    for face in incident_faces:
        for edge, coefficient in two_boundaries[face].items():
            edge_occurrences.setdefault(edge, []).append((face, coefficient))
    if any(len(rows) != 2 for rows in edge_occurrences.values()):
        raise ValueError("three-face boundary is not a closed pseudomanifold")
    adjacency = {face: [] for face in incident_faces}
    for rows in edge_occurrences.values():
        (left, left_coefficient), (right, right_coefficient) = rows
        adjacency[left].append((right, -left_coefficient / right_coefficient))
        adjacency[right].append((left, -right_coefficient / left_coefficient))
    signs = {min(incident_faces): Fraction(1)}
    queue = deque(signs)
    while queue:
        face = queue.popleft()
        for target, ratio in adjacency[face]:
            candidate = signs[face] * ratio
            if target in signs and signs[target] != candidate:
                raise ValueError("inconsistent three-face orientation")
            if target not in signs:
                signs[target] = candidate
                queue.append(target)
    if set(signs) != set(incident_faces) or any(abs(value) != 1 for value in signs.values()):
        raise ValueError("incomplete or nonunit orientation")
    return signs


def chain_boundary(chain, columns):
    result = {}
    for index, coefficient in chain.items():
        add_scaled(result, columns[index], coefficient)
    return result


def build(write=False):
    packet = json.loads((ROOT / "theory204-native-k7-tl6-data.json").read_text())
    trees = full_binary_trees(7)
    old_triangulations = [tree_diagonals(tree) for tree in trees]
    triangulations = [old_triangulations[old]
                      for old in packet["vertex_relabel_new_to_old"]]
    common = [tuple(row) for row in packet["common_edges"]]
    rotation_only = [tuple(row) for row in packet["rotation_only_edges"]]
    edges = common + rotation_only
    edge_index = {edge: index for index, edge in enumerate(edges)}

    face_lattice = {dimension: face_sets(triangulations, dimension)
                    for dimension in range(6)}
    face_vertices = {
        dimension: [supporting_vertices(face, triangulations)
                    for face in face_lattice[dimension]]
        for dimension in range(6)
    }
    vertex_to_address = {vertices[0]: index
                         for index, vertices in enumerate(face_vertices[0])}
    edge_vertex_sets = {frozenset(vertices) for vertices in face_vertices[1]}
    graph_edge_sets = {frozenset(edge) for edge in edges}

    # Preserve Theory204's oriented K7 two-face addresses so the next phase can
    # transport its existing fillers without a hidden permutation.
    two_cycles = induced_cycles(132, edges, (4, 5))
    poset_two_by_vertices = {
        frozenset(vertices): face
        for face, vertices in zip(face_lattice[2], face_vertices[2])
    }
    if set(map(frozenset, two_cycles)) != set(poset_two_by_vertices):
        raise ValueError("induced and face-poset two-faces disagree")
    two_required = [poset_two_by_vertices[frozenset(cycle)] for cycle in two_cycles]
    two_boundaries = [boundary(cycle, edge_index) for cycle in two_cycles]
    two_index_by_required = {face: index for index, face in enumerate(two_required)}

    three_records, three_boundaries = [], []
    for address, required in enumerate(face_lattice[3]):
        incident = sorted(index for face, index in two_index_by_required.items()
                          if required < face and len(face) == len(required) + 1)
        signs = orient_three_boundary(incident, two_boundaries)
        chain = {face: signs[face] for face in incident}
        facet_lengths = Counter(len(two_cycles[face]) for face in incident)
        vertices = supporting_vertices(required, triangulations)
        if len(vertices) == 8 and dict(facet_lengths) == {4: 6}:
            kind = "cube-K3xK3xK3"
        elif len(vertices) == 10 and dict(facet_lengths) == {4: 5, 5: 2}:
            kind = "pentagonal-prism-K4xK3"
        elif len(vertices) == 14 and dict(facet_lengths) == {4: 3, 5: 6}:
            kind = "associahedron-K5"
        else:
            kind = "unclassified"
        three_boundaries.append(chain)
        three_records.append({
            "address": address, "required_diagonals": sorted(required),
            "vertices": vertices, "kind": kind,
            "facet_lengths": {str(key): value for key, value in sorted(facet_lengths.items())},
            "boundary": serial_chain(chain),
        })

    d2_echelon, d3_echelon = IntegralEchelon(), IntegralEchelon()
    for index, column in enumerate(two_boundaries):
        d2_echelon.add(column, index)
    for index, column in enumerate(three_boundaries):
        d3_echelon.add(column, index)
    primes = (2, 3, 5, 101, 1009)
    d2_modular = {str(p): modular_rank(two_boundaries, len(edges), p) for p in primes}
    d3_modular = {str(p): modular_rank(three_boundaries, len(two_cycles), p) for p in primes}
    boundary_square_residuals = [chain_boundary(column, two_boundaries)
                                 for column in three_boundaries]
    kind_counts = Counter(row["kind"] for row in three_records)

    first = three_boundaries[0]
    deleted = dict(first)
    deleted.pop(next(iter(deleted)))
    unsigned = {key: abs(value) for key, value in first.items()}
    rotation_match = all(
        len(old_triangulations[left] - old_triangulations[right]) == 1
        and len(old_triangulations[right] - old_triangulations[left]) == 1
        for left, tree in enumerate(trees)
        for target in tree_rotations(tree)
        for right in [trees.index(target)]
    )
    result = seal({
        "schema": "Theory205-K7-three-face-lattice-v1",
        "polygon": "octagon",
        "face_vector": [len(face_lattice[dimension]) for dimension in range(6)],
        "tree_triangulation": {
            "bijection": len(set(old_triangulations)) == 132,
            "rotation_is_diagonal_flip": rotation_match,
            "new_vertex_to_diagonals": [sorted(row) for row in triangulations],
            # JSON object keys are strings.  Normalize before sealing so the
            # packet digest survives a write/read round trip.
            "vertex_face_address": {str(key): value
                                    for key, value in vertex_to_address.items()},
        },
        "one_skeleton": {"edges": len(edges),
                         "face_poset_matches_graph": edge_vertex_sets == graph_edge_sets},
        "two_faces": [
            {"address": index, "required_diagonals": sorted(required),
             "vertices": two_cycles[index], "length": len(two_cycles[index]),
             "boundary": serial_chain(two_boundaries[index])}
            for index, required in enumerate(two_required)
        ],
        "three_faces": three_records,
        "three_face_types": dict(sorted(kind_counts.items())),
        "chain_ranks": {
            "d2_rational": len(d2_echelon.rows), "d3_rational": len(d3_echelon.rows),
            "d2_modular": d2_modular, "d3_modular": d3_modular,
            "ker_d2": len(two_boundaries) - len(d2_echelon.rows),
            "ker_d3": len(three_boundaries) - len(d3_echelon.rows),
        },
        "boundary_square_zero": all(not row for row in boundary_square_residuals),
        "hostiles": {
            "deleted_facet_residual": serial_chain(chain_boundary(deleted, two_boundaries)),
            "unsigned_boundary_residual": serial_chain(chain_boundary(unsigned, two_boundaries)),
        },
        "authority": "exact face-poset reconstruction and rational/modular incidence algebra",
    })
    checks = {
        "complete_face_vector": result["face_vector"] == [132, 330, 300, 120, 20, 1],
        "tree_triangulation_bijection": result["tree_triangulation"]["bijection"],
        "rotation_equals_diagonal_flip": rotation_match,
        "face_poset_one_skeleton_matches_K7": result["one_skeleton"]["face_poset_matches_graph"],
        "two_face_models_match": len(two_required) == 300,
        "all_120_three_faces_classified": len(three_records) == 120 and "unclassified" not in kind_counts,
        "boundary_square_zero": result["boundary_square_zero"],
        "d2_rank_199": len(d2_echelon.rows) == 199 and set(d2_modular.values()) == {199},
        "d3_rank_101": len(d3_echelon.rows) == 101 and set(d3_modular.values()) == {101},
        "exact_chain_dimensions": result["chain_ranks"]["ker_d2"] == 101 and
            result["chain_ranks"]["ker_d3"] == 19,
        "deleted_facet_hostile": bool(result["hostiles"]["deleted_facet_residual"]),
        "unsigned_hostile": bool(result["hostiles"]["unsigned_boundary_residual"]),
    }
    panel = finalize_panel({
        "schema": "Theory205-K7-three-face-panel-v1", "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory205-k7-threefaces.json", result)
        write_json(ROOT / "theory205-k7-threefaces-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "face_vector": result["face_vector"], "types": result["three_face_types"],
        "ranks": result["chain_ranks"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
