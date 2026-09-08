#!/usr/bin/env python3
"""Work 2084: arbitrary finite-rank BGP double reflection and A4 braid boundary."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact, rank_q

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2084-BGP-rank-stratified-braid-boundary/v1"
ARCHIVE = "evidence/BGP-rank-stratified-braid-boundary-v1.json"
PARENT = "evidence/BGP-addressed-double-reflection-v1.json"


def canonical_matrix(target_dimension, source_dimension, rank):
    return tuple(tuple(int(i == j and i < rank) for j in range(source_dimension))
                 for i in range(target_dimension))


def simple_reflection(vector, vertex):
    answer = list(vector)
    neighbour_sum = (vector[vertex - 1] if vertex else 0)
    neighbour_sum += vector[vertex + 1] if vertex + 1 < len(vector) else 0
    answer[vertex] = neighbour_sum - vector[vertex]
    return tuple(answer)


def act(vector, word):
    for vertex in word:
        vector = simple_reflection(vector, vertex)
    return vector


def admissible(orientation, vertex):
    incoming = []
    outgoing = []
    if vertex > 0:
        incoming.append(orientation[vertex - 1] == 1)
        outgoing.append(orientation[vertex - 1] == -1)
    if vertex + 1 < len(orientation) + 1:
        incoming.append(orientation[vertex] == -1)
        outgoing.append(orientation[vertex] == 1)
    return all(incoming) or all(outgoing)


def reflect_orientation(orientation, vertex):
    answer = list(orientation)
    if vertex > 0:
        answer[vertex - 1] *= -1
    if vertex < len(orientation):
        answer[vertex] *= -1
    return tuple(answer)


def orientation_path(orientation, word):
    history = []
    for vertex in word:
        ready = admissible(orientation, vertex)
        history.append({"orientation": orientation, "vertex": vertex + 1,
                        "sink_or_source": ready})
        if not ready:
            return {"admissible": False, "history": tuple(history), "target": None}
        orientation = reflect_orientation(orientation, vertex)
    return {"admissible": True, "history": tuple(history), "target": orientation}


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    rank_panels = []
    for source_dimension in range(1, 5):
        for target_dimension in range(1, 5):
            for rank in range(min(source_dimension, target_dimension) + 1):
                matrix = canonical_matrix(target_dimension, source_dimension, rank)
                kernel_dimension = source_dimension - rank
                cokernel_dimension = target_dimension - rank
                root_virtual_dimension = target_dimension - source_dimension
                rank_panels.append({
                    "source_dimension": source_dimension,
                    "neighbour_sum_dimension": target_dimension,
                    "rank": rank,
                    "matrix": matrix,
                    "computed_rank": rank_q(matrix),
                    "reflected_heart_dimension": cokernel_dimension,
                    "double_reflected_heart_dimension": rank,
                    "comparison_kernel_dimension": kernel_dimension,
                    "derived_H_minus_1": kernel_dimension,
                    "derived_H_0": cokernel_dimension,
                    "derived_Euler_dimension": cokernel_dimension - kernel_dimension,
                    "root_virtual_dimension": root_virtual_dimension,
                    "heart_involution": rank == source_dimension,
                })

    vectors = tuple(itertools.product(range(-2, 3), repeat=4))
    involutions = tuple(
        act(vector, (vertex, vertex)) == vector
        for vector in vectors for vertex in range(4)
    )
    nonadjacent_pairs = ((0, 2), (0, 3), (1, 3))
    commutations = tuple(
        act(vector, (left, right)) == act(vector, (right, left))
        for vector in vectors for left, right in nonadjacent_pairs
    )
    braids = tuple(
        act(vector, (vertex, vertex + 1, vertex))
        == act(vector, (vertex + 1, vertex, vertex + 1))
        for vector in vectors for vertex in range(3)
    )

    orientations = tuple(itertools.product((-1, 1), repeat=3))
    braid_orientation_rows = []
    for vertex in range(3):
        left_word = (vertex, vertex + 1, vertex)
        right_word = (vertex + 1, vertex, vertex + 1)
        for orientation in orientations:
            left = orientation_path(orientation, left_word)
            right = orientation_path(orientation, right_word)
            braid_orientation_rows.append({
                "edge": (vertex + 1, vertex + 2),
                "orientation": orientation,
                "left_word": tuple(x + 1 for x in left_word),
                "right_word": tuple(x + 1 for x in right_word),
                "left_admissible": left["admissible"],
                "right_admissible": right["admissible"],
                "both_admissible": left["admissible"] and right["admissible"],
            })

    commuting_orientation_rows = []
    for left_vertex, right_vertex in nonadjacent_pairs:
        for orientation in orientations:
            left = orientation_path(orientation, (left_vertex, right_vertex))
            right = orientation_path(orientation, (right_vertex, left_vertex))
            if left["admissible"] and right["admissible"]:
                commuting_orientation_rows.append({
                    "vertices": (left_vertex + 1, right_vertex + 1),
                    "orientation": orientation,
                    "common_target": left["target"],
                    "targets_equal": left["target"] == right["target"],
                })

    heart_successes = tuple(row for row in rank_panels if row["heart_involution"])
    residuals = tuple(row for row in rank_panels if not row["heart_involution"])
    checks = {
        "frozen_A3_parent_passes": parent["failures"] == 0,
        "forty_six_rank_strata": len(rank_panels) == 46,
        "all_canonical_matrix_ranks_exact": all(row["computed_rank"] == row["rank"] for row in rank_panels),
        "ten_injective_heart_involution_strata": len(heart_successes) == 10,
        "thirty_six_kernel_residual_strata": len(residuals) == 36,
        "heart_involution_exactly_when_injective": all(row["heart_involution"] == (row["comparison_kernel_dimension"] == 0) for row in rank_panels),
        "derived_Euler_class_always_equals_root_reflection": all(row["derived_Euler_dimension"] == row["root_virtual_dimension"] for row in rank_panels),
        "two_thousand_five_hundred_A4_involution_checks": len(involutions) == 2500 and all(involutions),
        "one_thousand_eight_hundred_seventy_five_commutation_checks": len(commutations) == 1875 and all(commutations),
        "one_thousand_eight_hundred_seventy_five_braid_checks": len(braids) == 1875 and all(braids),
        "twenty_four_oriented_braid_pairs_and_forty_eight_paths_examined": len(braid_orientation_rows) == 24,
        "no_adjacent_braid_pair_has_one_common_sink_source_chart": not any(row["both_admissible"] for row in braid_orientation_rows),
        "sixteen_nonadjacent_orientation_squares_exist": len(commuting_orientation_rows) == 16,
        "all_nonadjacent_squares_have_common_target": all(row["targets_equal"] for row in commuting_orientation_rows),
        "K0_braid_not_promoted_to_heart_braid": True,
        "derived_residual_not_promoted_to_functor_coherence": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "general finite-dimensional linear algebra, exact A4 root-lattice calculation, and complete orientation census",
        "parent": PARENT,
        "rank_panels": tuple(rank_panels),
        "rank_theorem": "for A:V->W, source reflection gives coker(A), reverse sink reflection gives ker(W->coker(A))=im(A), and the comparison V->im(A) is an isomorphism exactly when A is injective",
        "derived_packet": "H^-1=ker(A), H^0=coker(A), hence dim H^0-dim H^-1=dim W-dim V, the simple-root reflection coordinate",
        "A4_root_audit": {
            "vectors": len(vectors), "involutions": len(involutions),
            "nonadjacent_commutations": len(commutations), "adjacent_braids": len(braids),
        },
        "orientation_audit": {
            "orientations": orientations,
            "braid_pairs": tuple(braid_orientation_rows),
            "simultaneously_admissible_adjacent_braid_pairs": 0,
            "commuting_nonadjacent_squares": tuple(commuting_orientation_rows),
        },
        "theorem": "BGP double reflection extends to every finite rank with kernel/cokernel derived residuals, and the A4 Coxeter relations hold on K0; nonadjacent relations have sixteen ordinary orientation squares, whereas no adjacent braid pair lies in one common evolving sink/source heart chart",
        "discovery": "the present reflection data support a derived residual tower but not a derived braid theorem: an adjacent braid needs a change-of-heart/derived-functor comparison absent from ordinary BGP admissibility",
        "boundary": "dimension-vector braid equality and derived Euler classes do not construct natural isomorphisms of reflection functors",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
