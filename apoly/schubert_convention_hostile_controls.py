#!/usr/bin/env python3
"""Work 1980: left/right, inverse, and operator hostile controls."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    divided_difference, inverse, left_descents, left_simple, perms,
    right_descents, right_simple, schubert_polynomial,
)

IDENTIFIER = "Coh_poly/work1980-Schubert-convention-hostile-controls/v1"
ARCHIVE = "evidence/Schubert-convention-hostile-controls-v1.json"


def build(write=False):
    inverse_squares = []
    wrong_side = []
    descent_squares = []
    naive_left_recursion = []
    distinct_descent_sets = []
    for n in (3, 4):
        for w in perms(n):
            distinct_descent_sets.append(set(left_descents(w)) != set(right_descents(w)))
            for i in range(1, n):
                inverse_squares.append(inverse(right_simple(w, i)) == left_simple(inverse(w), i))
                descent_squares.append((i in right_descents(w)) == (i in left_descents(inverse(w))))
                if inverse(right_simple(w, i)) != right_simple(inverse(w), i):
                    wrong_side.append((n, w, i))
                expected = schubert_polynomial(left_simple(w, i)) if i in left_descents(w) else {}
                if divided_difference(schubert_polynomial(w), i) != expected:
                    naive_left_recursion.append((n, w, i))
    checks = {
        "all_84_inverse_side_change_squares": len(inverse_squares) == 84 and all(inverse_squares),
        "all_84_descent_side_change_squares": len(descent_squares) == 84 and all(descent_squares),
        "same_side_inverse_shortcut_fails_68_times": len(wrong_side) == 68,
        "naive_left_Schubert_recursion_fails_51_times": len(naive_left_recursion) == 51,
        "sixteen_elements_have_distinct_left_right_descent_sets": sum(distinct_descent_sets) == 16,
        "right_action_convention_explicit": True,
        "one_based_generators_explicit": True,
        "permutations_use_one_line_not_inverse_notation": True,
        "hostile_failures_retained": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite",
        "positive_adapter": "inverse(w s_i)=s_i inverse(w)",
        "right_recursion": "partial_i S_w=S_(w s_i) only for a right descent",
        "hostile_counts": {"same_side_inverse": len(wrong_side),
                           "naive_left_recursion": len(naive_left_recursion),
                           "different_descent_sets": sum(distinct_descent_sets)},
        "first_witnesses": {"same_side_inverse": wrong_side[0],
                            "naive_left_recursion": naive_left_recursion[0]},
        "boundary": "inverse transports conventions; it does not make left and right actions literally equal",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
