#!/usr/bin/env python3
"""Finite boundary/height controls for a conditional prime-polynomial theorem.

These finite controls do not verify the missing growing-degree exceptional-
mass estimate, and they do not infer digit normality from samples.
"""
from __future__ import annotations

import argparse
from math import factorial

from theory241_common import ROOT, load, seal, write_json


def digits(n: int, base: int) -> tuple[int, ...]:
    if n < 0 or base < 2:
        raise ValueError("nonnegative numeral and base >=2 required")
    if n == 0:
        return (0,)
    result = []
    while n:
        result.append(n % base)
        n //= base
    return tuple(reversed(result))


def occurrences(seq: tuple[int, ...], word: tuple[int, ...]) -> int:
    return sum(seq[i:i + len(word)] == word
               for i in range(len(seq) - len(word) + 1))


def rising_coefficients(k: int) -> tuple[int, ...]:
    coeffs = [1]
    for j in range(k):
        nxt = [0] * (len(coeffs) + 1)
        for degree, coefficient in enumerate(coeffs):
            nxt[degree] += j * coefficient
            nxt[degree + 1] += coefficient
        coeffs = nxt
    return tuple(coeffs)


def polynomial(coeffs: tuple[int, ...], x: int) -> int:
    value = 0
    for coefficient in reversed(coeffs):
        value = value * x + coefficient
    return value


def primes_below(limit: int) -> tuple[int, ...]:
    return tuple(n for n in range(2, limit + 1)
                 if all(n % divisor for divisor in range(2, int(n ** .5) + 1)))


def build(write: bool = False) -> dict:
    cases = []
    boundary_checks = []
    ps = primes_below(53)
    for base, word in ((2, (0,)), (2, (1, 0)), (2, (1, 0, 1)),
                       (10, (0,)), (10, (1, 0)), (10, (2, 0, 2))):
        for family in ("powers", "rising", "negative-rising"):
            blocks = []
            for index, p in enumerate(ps):
                k = 1 + index % 4
                value = p ** k if family == "powers" else polynomial(rising_coefficients(k), p)
                if family == "negative-rising":
                    value = -value
                blocks.append(digits(abs(value), base))
            merged = tuple(d for block in blocks for d in block)
            internal = sum(occurrences(block, word) for block in blocks)
            cross = occurrences(merged, word) - internal
            legal = 0 <= cross <= (len(word) - 1) * (len(blocks) - 1)
            boundary_checks.append(legal)
            cases.append({"base": base, "word": list(word), "family": family,
                          "blocks": len(blocks), "internal": internal,
                          "cross_boundary": cross, "bound": (len(word) - 1) * (len(blocks) - 1),
                          "passed": legal})
    height_checks = []
    for k in range(1, 11):
        coefficients = rising_coefficients(k)
        height_checks.append(max(abs(c) for c in coefficients) <= factorial(k)
                             and polynomial(coefficients, 7) == factorial(k + 6) // factorial(6))
    checks = {
        "all_boundary_controls": all(boundary_checks),
        "all_rising_height_and_gamma_ratio_controls": all(height_checks),
        "zero_is_single_digit": digits(0, 10) == (0,),
        "negative_requires_absolute_value": digits(abs(-123), 10) == (1, 2, 3),
        "word_occurrences_overlap": occurrences((1, 1, 1), (1, 1)) == 2,
        "zero_padding_changes_boundary_observer": digits(1000, 10)[-3:] == (0, 0, 0),
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    row = seal({
        "schema": "Theory246-prime-polynomial-finite-transfer-controls-v1",
        "parent_synthesis_digest": load("theory245-synthesis.json")["digest"],
        "carrier": "finite addressed numeral blocks; powers and rising factorials at primes <=53",
        "boundary_cases": cases,
        "height_k_range": [1, 10],
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": 0,
        "analytic_hypothesis_status": "uniform exceptional-mass estimate not checked or proved",
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory246-prime-transfer.json", row)
    return row


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({"checks": result["check_count"], "passed": result["passed"],
           "finite_boundary_cases": len(result["boundary_cases"])})
