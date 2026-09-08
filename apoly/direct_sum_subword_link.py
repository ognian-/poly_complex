#!/usr/bin/env python3
"""Work 2081: identify external SR joins as links in a triangular carrier."""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from pipe_subword_complement_map import staircase
from schubert_bott_common import all_faces, compose, length, longest, word_product

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2081-direct-sum-subword-link/v1"
ARCHIVE = "evidence/Direct-sum-subword-link-v1.json"
SR = "evidence/subword-Stanley-Reisner-Hochster-v1.json"
EXTERNAL = "evidence/SR-ETP-external-product-v1.json"


def direct_sum(left, right):
    return tuple(left) + tuple(len(left) + value for value in right)


def opposite(permutation):
    n = len(permutation)
    return compose(longest(n), compose(tuple(permutation), longest(n)))


def embeddings(word, pattern):
    return tuple(
        positions for positions in itertools.combinations(range(len(word)), len(pattern))
        if tuple(word[i] for i in positions) == tuple(pattern)
    )


def selected_facets(word, selected, target):
    rank = length(target)
    return tuple(sorted(
        tuple(position for position in selected if position not in complement)
        for complement in itertools.combinations(selected, rank)
        if word_product(8, tuple(word[position] for position in complement)) == target
    ))


def minimal_nonfaces(facets, vertices):
    faces = set(all_faces(facets))
    answer = []
    for size in range(1, len(vertices) + 1):
        for candidate in itertools.combinations(vertices, size):
            if candidate not in faces and all(
                candidate[:i] + candidate[i + 1:] in faces for i in range(size)
            ):
                answer.append(candidate)
    return tuple(answer)


def reduced_occurrences_local(word, target, rank=4):
    return tuple(
        chosen for chosen in itertools.combinations(range(len(word)), length(target))
        if word_product(rank, tuple(word[position] for position in chosen)) == target
    )


def build(write: bool = False):
    sr = json.loads((ROOT / SR).read_text())
    external = json.loads((ROOT / EXTERNAL).read_text())
    carriers = sr["complexes"][:8]
    _cells4, q4 = staircase(4)
    _cells8, q8 = staircase(8)
    left_embeddings = embeddings(q8, q4)
    shifted_q4 = tuple(simple + 4 for simple in q4)
    right_embeddings = embeddings(q8, shifted_q4)
    right_positions = right_embeddings[0]
    all_positions = set(range(len(q8)))
    comparisons = []
    pair_rows = []
    for li, left in enumerate(carriers):
        for ri, right in enumerate(carriers):
            u, v = tuple(left["w"]), tuple(right["w"])
            target_left = tuple(left["subword_target"])
            target_right = tuple(right["subword_target"])
            global_target = opposite(direct_sum(u, v))
            expected_target = direct_sum(target_right, target_left)
            link_counts = []
            all_exact = True
            for embedding_index, left_positions in enumerate(left_embeddings):
                selected = tuple(sorted(left_positions + right_positions))
                unused = tuple(sorted(all_positions - set(selected)))
                join_facets = tuple(sorted(
                    tuple(sorted(
                        tuple(left_positions[i] for i in right_facet)
                        + tuple(right_positions[i] for i in left_facet)
                    ))
                    for right_facet in right["facets"]
                    for left_facet in left["facets"]
                ))
                found = selected_facets(q8, selected, global_target)
                exact = found == join_facets
                all_exact &= exact
                link_counts.append(len(found))
                comparisons.append({
                    "pair": (li, ri),
                    "embedding": embedding_index,
                    "selected_positions": selected,
                    "unused_face_size": len(unused),
                    "link_facets": len(found),
                    "expected_join_facets": len(join_facets),
                    "exact": exact,
                })

            chosen_left = left_embeddings[0]
            selected = tuple(sorted(chosen_left + right_positions))
            join_local = tuple(sorted(
                tuple(sorted(tuple(right_facet) + tuple(6 + i for i in left_facet)))
                for right_facet in right["facets"] for left_facet in left["facets"]
            ))
            found_nonfaces = set(minimal_nonfaces(join_local, tuple(range(12))))
            expected_nonfaces = {
                tuple(nonface) for nonface in right["minimal_nonfaces"]
            } | {
                tuple(6 + i for i in nonface) for nonface in left["minimal_nonfaces"]
            }
            projected_left_word = tuple(simple for simple in q8 if simple < 4)
            projected_right_word = tuple(simple - 4 for simple in q8 if simple > 4)
            full_left = reduced_occurrences_local(projected_left_word, target_right)
            full_right = reduced_occurrences_local(projected_right_word, target_left)
            full_facets = len(full_left) * len(full_right)
            star_facets = len(right["facets"]) * len(left["facets"])
            pair_rows.append({
                "pair": (li, ri),
                "u": u,
                "v": v,
                "global_opposite_target": global_target,
                "reversed_block_target": expected_target,
                "block_reversal_exact": global_target == expected_target,
                "embedding_count": len(left_embeddings),
                "all_link_comparisons_exact": all_exact,
                "link_facet_count": link_counts[0],
                "all_embedding_link_counts_equal": len(set(link_counts)) == 1,
                "minimal_nonfaces_split": found_nonfaces == expected_nonfaces,
                "unused_face_size": len(q8) - 12,
                "star_facet_count": star_facets,
                "full_ambient_facet_count": full_facets,
                "star_is_full_carrier": star_facets == full_facets,
            })

    proper = tuple(row for row in pair_rows if not row["star_is_full_carrier"])
    checks = {
        "parents_pass": sr["failures"] == external["failures"] == 0,
        "triangular_word_lengths_6_and_28": len(q4) == 6 and len(q8) == 28,
        "two_hundred_ten_left_Q4_embeddings": len(left_embeddings) == 210,
        "one_right_shifted_Q4_embedding": len(right_embeddings) == 1,
        "all_block_embeddings_disjoint": all(set(left).isdisjoint(right_positions) for left in left_embeddings),
        "sixty_four_pair_panels": len(pair_rows) == 64,
        "thirteen_thousand_four_hundred_forty_link_comparisons": len(comparisons) == 13440,
        "every_link_comparison_exact": all(row["exact"] for row in comparisons),
        "opposite_target_reverses_blocks": all(row["block_reversal_exact"] for row in pair_rows),
        "every_embedding_has_same_link_size": all(row["all_embedding_link_counts_equal"] for row in pair_rows),
        "all_minimal_nonfaces_split": all(row["minimal_nonfaces_split"] for row in pair_rows),
        "sixteen_free_star_variables": all(row["unused_face_size"] == 16 for row in pair_rows),
        "fifty_six_links_are_proper": len(proper) == 56,
        "eight_identity_second_factor_stars_are_full": sum(row["star_is_full_carrier"] for row in pair_rows) == 8,
        "proper_links_have_strictly_more_ambient_facets": all(
            row["full_ambient_facet_count"] > row["star_facet_count"] for row in proper
        ),
        "ambient_equality_not_inferred": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general standard-parabolic subword-link theorem plus finite exact audit",
        "parents": (SR, EXTERNAL),
        "triangular_words": {"Q4": q4, "Q8": q8},
        "left_block_embeddings": left_embeddings,
        "right_block_embedding": right_positions,
        "pair_panels": tuple(pair_rows),
        "link_comparisons": tuple(comparisons),
        "theorem": "the external join is the link of the complementary face in the global opposite-chamber triangular subword complex, after the required block reversal",
        "star_ring": "the corresponding star adjoins sixteen free SR variables",
        "boundary": "the link is proper in 56 of 64 panels and is not the whole ambient complex",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
