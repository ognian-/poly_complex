#!/usr/bin/env python3
"""Work 2510: attach free UX fillers through the actual 54-face boundary."""
from __future__ import annotations

import argparse

from relative_presentation_descent_common import emit, matmul, rank
from work2_native_prism_homology import spanning_tree
from work2_native_prism_incidence import reconstruct


def build(write: bool = False):
    data = reconstruct()
    d1 = data["d_face"]
    d2 = data["z_packet"]
    vertices, faces = data["vertices"], data["faces"]
    tree, chords = spanning_tree(vertices, faces)
    square_zero = matmul(d1, d2)
    before_h1 = len(faces) - rank(d1)
    after_h1 = len(faces) - rank(d1) - rank(d2)
    after_h2 = len(data["squares"]) - rank(d2)
    partial = tuple(tuple(row[j] for j in range(13)) for row in d2)
    partial_h1 = len(faces) - rank(d1) - rank(partial)
    fi = {face: i for i, face in enumerate(faces)}
    checks = {
        "actual_boundary_has_54_rows_14_columns": len(d2) == 54 and len(d2[0]) == 14,
        "actual_boundary_is_not_registry_identity": len(d2) != len(d2[0]),
        "actual_chain_square_zero": all(value == 0 for row in square_zero for value in row),
        "actual_filler_boundary_rank_fourteen": rank(d2) == 14,
        "native_cycle_rank_before_fourteen": before_h1 == 14,
        "all_actual_packet_homology_killed": after_h1 == 0,
        "no_new_top_homology": after_h2 == 0,
        "thirteen_actual_fillers_leave_rank_one": partial_h1 == 1,
        "cellular_euler_characteristic_one": len(vertices) - len(faces) + len(data["squares"]) == 1,
        "spanning_tree_has_40_edges": len(tree) == 40,
        "each_attaching_loop_has_one_private_chord": all(
            sum(packet["coefficient"].get(chord, 0) != 0 for chord in chords) == 1
            for packet in data["squares"]),
        "free_filled_realization_retracts_to_tree": len(chords) == len(data["squares"]),
    }
    return emit(2510, "Work2-actual-free-attachment", {
        "parent": "evidence/Work2-native-prism-homology-v1.json",
        "actual_relative_chain": {
            "route_rank": len(vertices),
            "face_rank": len(faces),
            "filler_rank": len(data["squares"]),
            "face_boundary_rank": rank(d1),
            "filler_boundary_rank": rank(d2),
            "filler_boundary_columns": tuple(tuple((i, value) for i, value in enumerate(
                tuple(d2[row][column] for row in range(len(d2)))) if value)
                for column in range(14)),
        },
        "homology": {"before_attachment_H1": before_h1,
                     "after_attachment_H1": after_h1,
                     "after_attachment_H2": after_h2,
                     "thirteen_filler_control_H1": partial_h1},
        "tree_face_indices": tuple(fi[face] for face in tree),
        "theorem": "the formal UX extension has an honest 54-by-14 cellular boundary map and kills exactly the native cycle lattice",
        "provenance": "formal relative extension; the columns are not historical source-native Work2 3-cells",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
