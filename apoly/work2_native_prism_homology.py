#!/usr/bin/env python3
"""Work 2507: integral native incidence homology and registry comparison."""
from __future__ import annotations

import argparse

from relative_presentation_descent_common import determinant, emit, rank
from work2_native_prism_incidence import reconstruct


def spanning_tree(vertices, faces):
    parent = {vertex: vertex for vertex in vertices}

    def find(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    def join(left, right):
        left, right = find(left), find(right)
        if left == right:
            return False
        parent[right] = left
        return True

    tree, chords = [], []
    for face in faces:
        (tree if join(*face) else chords).append(face)
    return tuple(tree), tuple(chords)


def build(write: bool = False):
    data = reconstruct()
    vertices, faces = data["vertices"], data["faces"]
    tree, chords = spanning_tree(vertices, faces)
    fi = {face: i for i, face in enumerate(faces)}
    chord_packet = tuple(tuple(
        packet["coefficient"].get(chord, 0) for packet in data["squares"]
    ) for chord in chords)
    det = determinant(chord_packet)
    cycle_rank = len(faces) - rank(data["d_face"])
    checks = {
        "native_route_graph_connected": len(data["components"]) == 1,
        "tree_has_v_minus_one_edges": len(tree) == len(vertices) - 1 == 40,
        "fourteen_complementary_chords": len(chords) == 14,
        "cycle_lattice_rank_fourteen": cycle_rank == 14,
        "packet_cycles_have_full_rank": rank(data["z_packet"]) == cycle_rank,
        "chord_minor_is_unimodular": abs(det) == 1,
        "packet_cycles_are_integral_basis": abs(det) == 1 and rank(data["z_packet"]) == cycle_rank,
        "registry_and_native_ranks_agree": len(data["squares"]) == cycle_rank,
        "registry_comparison_is_integral_isomorphism": abs(det) == 1,
        "not_only_a_rational_statement": det in (-1, 1),
    }
    return emit(2507, "Work2-native-prism-homology", {
        "parent": "evidence/Work2-native-prism-incidence-v1.json",
        "spanning_tree_face_indices": tuple(fi[face] for face in tree),
        "chord_face_indices": tuple(fi[face] for face in chords),
        "chord_packet_matrix": chord_packet,
        "chord_minor_determinant": det,
        "native_shifted_homology": {"H0": "Z", "H1": "Z^14"},
        "globular_reading": "the packet classes form an integral basis of native route--face H2",
        "comparison": "the Work 2455 free boundary-token module maps isomorphically onto this native cycle lattice",
        "theorem": "the registry cokernel did not overcount: its fourteen generators are exactly an integral basis of the reconstructed native incidence homology",
        "boundary": "homology is for the reconstructed route--face fragment, not an unknown larger completion",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
