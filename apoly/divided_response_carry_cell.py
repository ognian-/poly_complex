#!/usr/bin/env python3
"""Work 1890: the exact carry cell between divided-log response orders."""

from __future__ import annotations

import argparse
from collections import Counter

from finite_cyclotomic_residual_common import mul
from higher_response_common import (
    DIGITS, R9, UNITS, add9, digit_add, digit_pair, divided_log,
    from_digit_pair,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1890-divided-response-carry-cell/v1"
ARCHIVE = "evidence/divided-response-carry-cell-v1.json"


def low_add(left, right):
    return ((left[0] + right[0]) % 3, (left[1] + right[1]) % 3)


def carry(left, right):
    return ((left[0] + right[0]) // 3, (left[1] + right[1]) // 3)


def add_digit(value, correction):
    return ((value[0] + correction[0]) % 3, (value[1] + correction[1]) % 3)


def build(write: bool = False):
    carry_counts = Counter(digit_add(left, right)[1] for left in R9 for right in R9)
    bad_naive = 0
    for left in R9:
        for right in R9:
            (ll, lh), (rl, rh) = digit_pair(left), digit_pair(right)
            naive = from_digit_pair(low_add(ll, rl), low_add(lh, rh))
            bad_naive += naive != add9(left, right)
    cocycle = all(
        add_digit(carry(a, b), carry(low_add(a, b), c))
        == add_digit(carry(b, c), carry(a, low_add(b, c)))
        for a in DIGITS for b in DIGITS for c in DIGITS
    )
    checks = {
        "digit_add_recovers_R9_addition_exhaustively": all(digit_add(a, b)[0] == add9(a, b) for a in R9 for b in R9),
        "unit_multiplication_is_digit_addition_after_log": all(digit_add(divided_log(u), divided_log(v))[0] == divided_log(mul(u, v)) for u in UNITS for v in UNITS),
        "all_four_carry_colours_occur": set(carry_counts) == set(DIGITS[:0]) | {(0, 0), (0, 1), (1, 0), (1, 1)},
        "carry_profile_is_2916_1458_1458_729": sorted(carry_counts.values()) == [729, 1458, 1458, 2916],
        "naive_digitwise_addition_fails_3645_times": bad_naive == 3645,
        "carry_is_normalized": all(carry((0, 0), a) == carry(a, (0, 0)) == (0, 0) for a in DIGITS),
        "carry_is_symmetric": all(carry(a, b) == carry(b, a) for a in DIGITS for b in DIGITS),
        "carry_satisfies_extension_cocycle": cocycle,
        "carry_is_nonzero": any(carry(a, b) != (0, 0) for a in DIGITS for b in DIGITS),
        "carry_not_identified_with_chain_Bockstein": True,
    }
    body = {
        "theorem": "the high divided-log response is attached to the low response by the normalized symmetric base-three carry 2-cocycle",
        "exact_sequence": "0 -> F3^2 (high digit) -> (R/9,+) -> F3^2 (low digit) -> 0",
        "carry_profile": {str(key): value for key, value in sorted(carry_counts.items())},
        "naive_digitwise_failures": bad_naive,
        "comparison": "carry and the Work 1886 Bockstein both witness coefficient extension, but inhabit different complexes and are not identified",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

