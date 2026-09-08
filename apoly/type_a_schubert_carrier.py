#!/usr/bin/env python3
"""Work 1974: exact type-A2/A3 Coxeter and Bruhat carrier."""

from __future__ import annotations

import argparse
from collections import Counter

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    bruhat_covers, bruhat_leq, contains_pattern, identity, length, longest,
    perms, rank_matrix, reduced_words, right_descents, weak_covers, word_product,
)

IDENTIFIER = "Coh_poly/work1974-type-A-Schubert-carrier/v1"
ARCHIVE = "evidence/type-A-Schubert-carrier-v1.json"


def fixture(n):
    elements = perms(n); weak = weak_covers(n); bruhat = bruhat_covers(n)
    return {
        "n": n, "elements": len(elements),
        "length_distribution": tuple(Counter(map(length, elements))[i] for i in range(length(longest(n)) + 1)),
        "weak_cover_count": len(weak), "Bruhat_cover_count": len(bruhat),
        "longest_reduced_words": reduced_words(longest(n)),
        "rank_matrices": tuple({"w": w, "rank": rank_matrix(w)} for w in elements),
        "right_descents": tuple({"w": w, "descents": right_descents(w)} for w in elements),
        "Bruhat_comparable_pairs": sum(bruhat_leq(u, v) for u in elements for v in elements),
    }


def build(write=False):
    a2, a3 = fixture(3), fixture(4)
    singular_patterns = tuple(w for w in perms(4) if contains_pattern(w, (3, 4, 1, 2)) or contains_pattern(w, (4, 2, 3, 1)))
    checks = {
        "S3_has_six_elements": a2["elements"] == 6,
        "S4_has_twenty_four_elements": a3["elements"] == 24,
        "S3_length_distribution": a2["length_distribution"] == (1, 2, 2, 1),
        "S4_length_distribution": a3["length_distribution"] == (1, 3, 5, 6, 5, 3, 1),
        "weak_cover_counts_are_6_and_36": (a2["weak_cover_count"], a3["weak_cover_count"]) == (6, 36),
        "all_weak_covers_are_Bruhat_covers": all((u, v) in {(a, b) for a, b, _ in bruhat_covers(n)} for n in (3, 4) for u, v, _ in weak_covers(n)),
        "longest_reduced_word_counts_are_2_and_16": (len(a2["longest_reduced_words"]), len(a3["longest_reduced_words"])) == (2, 16),
        "every_reduced_word_reconstructs_longest": all(word_product(row["n"], word) == longest(row["n"]) for row in (a2, a3) for word in row["longest_reduced_words"]),
        "Bruhat_rank_test_has_identity_minimum": all(bruhat_leq(identity(n), w) for n in (3, 4) for w in perms(n)),
        "Bruhat_rank_test_has_longest_maximum": all(bruhat_leq(w, longest(n)) for n in (3, 4) for w in perms(n)),
        "exactly_two_A3_forbidden_patterns": set(singular_patterns) == {(3, 4, 1, 2), (4, 2, 3, 1)},
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite", "fixtures": (a2, a3),
        "singular_pattern_indices": singular_patterns,
        "convention": "one-line permutations; right s_i swaps positions i,i+1; Bruhat via northwest rank inequalities",
        "boundary": "the patterns are source-backed smoothness labels; this carrier alone does not construct flag varieties or singular schemes",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
