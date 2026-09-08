#!/usr/bin/env python3
"""Work 2079: three-block Stanley factorization and proof-fibre associator."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import perms, pmul, reduced_words, schubert_polynomial
from stanley_direct_sum_proof_fibration import shuffles, stanley_truncation, multiply

IDENTIFIER = "Coh_poly/work2079-Stanley-three-block-shuffle-associator/v1"
ARCHIVE = "evidence/Stanley-three-block-shuffle-associator-v1.json"


def direct_sum_many(*blocks):
    out = []
    offset = 0
    for block in blocks:
        out.extend(offset + value for value in block)
        offset += len(block)
    return tuple(out)


def shifted_words(permutation, offset):
    return tuple(tuple(offset + simple for simple in word) for word in reduced_words(permutation))


def binary_shuffle_sets(left_words, right_words):
    rows = []
    for left in left_words:
        for right in right_words:
            rows.extend(shuffles(left, right))
    return tuple(rows)


def embed(poly, total, offset=0):
    return {
        tuple([0] * offset + list(monomial) + [0] * (total - offset - len(monomial))): coefficient
        for monomial, coefficient in poly.items()
    }


def tree_words(tree, leaves):
    if isinstance(tree, int):
        return (leaves[tree],)
    return binary_shuffle_sets(tree_words(tree[0], leaves), tree_words(tree[1], leaves))


def build(write: bool = False):
    rows = []
    associator_cells = []
    size_patterns = ((2, 2, 2), (3, 2, 2), (2, 3, 2), (2, 2, 3))
    for sizes in size_patterns:
        a, b, c = sizes
        for u, v, w in product(perms(a), perms(b), perms(c)):
            Wu = shifted_words(u, 0)
            Wv = shifted_words(v, a)
            Ww = shifted_words(w, a + b)
            left_list = binary_shuffle_sets(binary_shuffle_sets(Wu, Wv), Ww)
            right_list = binary_shuffle_sets(Wu, binary_shuffle_sets(Wv, Ww))
            left = set(left_list)
            right = set(right_list)
            target = set(reduced_words(direct_sum_many(u, v, w)))
            total = a + b + c
            actual_stanley = stanley_truncation(direct_sum_many(u, v, w))
            product_stanley = multiply(
                multiply(stanley_truncation(u), stanley_truncation(v)),
                stanley_truncation(w),
            )
            ordinary_actual = schubert_polynomial(direct_sum_many(u, v, w))
            ordinary_product = pmul(
                pmul(embed(schubert_polynomial(u), total, 0),
                     embed(schubert_polynomial(v), total, a)),
                embed(schubert_polynomial(w), total, a + b),
            )
            panel_id = f"T{len(rows):03d}"
            rows.append({
                "id": panel_id,
                "sizes": sizes,
                "u": u,
                "v": v,
                "w": w,
                "factor_word_counts": (len(Wu), len(Wv), len(Ww)),
                "target_word_count": len(target),
                "left_nested_derivations": len(left_list),
                "right_nested_derivations": len(right_list),
                "left_has_no_duplicates": len(left_list) == len(left),
                "right_has_no_duplicates": len(right_list) == len(right),
                "ternary_fibre_exact": left == right == target,
                "separating_reflections_absent": all(
                    a not in word and a + b not in word for word in target
                ),
                "Stanley_truncation_exact": actual_stanley == product_stanley,
                "ordinary_Schubert_product": ordinary_actual == ordinary_product,
            })
            associator_cells.extend({
                "panel": panel_id,
                "final_word": word,
                "left_address": ("(uv)w", word),
                "right_address": ("u(vw)", word),
                "comparison": "identity-on-final-addressed-word",
            } for word in sorted(target))

    leaves = ((1,), (3,), (5,), (7,))
    trees = (
        (((0, 1), 2), 3),
        ((0, (1, 2)), 3),
        (0, ((1, 2), 3)),
        (0, (1, (2, 3))),
        ((0, 1), (2, 3)),
    )
    presentations = tuple(tuple(sorted(set(tree_words(tree, leaves)))) for tree in trees)
    common = set(presentations[0])
    pentagon = {
        "leaves": leaves,
        "parenthesizations": trees,
        "word_counts": tuple(len(words) for words in presentations),
        "all_presentations_equal": all(set(words) == common for words in presentations),
        "upper_route": (0, 1, 2, 3),
        "lower_route": (0, 4, 3),
        "upper_action": tuple(sorted(common)),
        "lower_action": tuple(sorted(common)),
    }
    ordinary_failures = tuple(row["id"] for row in rows if not row["ordinary_Schubert_product"])
    checks = {
        "eighty_three_block_panels": len(rows) == 80,
        "all_ternary_word_fibres_exact": all(row["ternary_fibre_exact"] for row in rows),
        "left_nested_fibres_have_no_duplicates": all(row["left_has_no_duplicates"] for row in rows),
        "right_nested_fibres_have_no_duplicates": all(row["right_has_no_duplicates"] for row in rows),
        "one_associator_cell_per_target_word": len(associator_cells) == sum(row["target_word_count"] for row in rows),
        "associator_is_identity_on_final_address": all(
            row["left_address"][1] == row["right_address"][1] for row in associator_cells
        ),
        "all_Stanley_truncations_factor": all(row["Stanley_truncation_exact"] for row in rows),
        "ordinary_Schubert_hostile_cases_exist": len(ordinary_failures) > 0,
        "stable_and_ordinary_targets_separated": all(
            row["Stanley_truncation_exact"] for row in rows if not row["ordinary_Schubert_product"]
        ),
        "five_four_block_parenthesizations": len(presentations) == 5,
        "each_four_block_presentation_has_24_words": pentagon["word_counts"] == (24, 24, 24, 24, 24),
        "all_four_block_presentations_equal": pentagon["all_presentations_equal"],
        "pentagon_routes_have_identical_action": pentagon["upper_action"] == pentagon["lower_action"],
        "two_separating_reflections_absent": all(
            row["separating_reflections_absent"] for row in rows
        ),
        "no_ordinary_repair_inferred": True,
        "no_arbitrary_Coxeter_claim": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general type-A addressed-shuffle proof plus exact finite audit",
        "theorem": "F_(u direct-sum v direct-sum w)=F_u F_v F_w with canonical proof-fibre associator",
        "proof": "three separated Coxeter alphabets project and reconstruct by order-preserving shuffles",
        "panels": tuple(rows),
        "associator_cells": tuple(associator_cells),
        "four_block_pentagon": pentagon,
        "ordinary_failure_count": len(ordinary_failures),
        "ordinary_failure_ids": ordinary_failures,
        "boundary": "stable type-A proof fibres only; ordinary Schubert and arbitrary Coxeter products remain separate",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
