"""Shared exact helpers for Works 2399--2470.

The campaign's independent capstone is required not to import this module.
All artifacts produced through :func:`emit` include a zero-replay receipt.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations

from reflected_matrix_tropical_common import emit_artifact

Q = Fraction


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return emit_artifact(
        f"Coh_poly/work{work}-{slug}/v1",
        f"evidence/{slug}-v1.json",
        {"work": work, **body},
        checks,
        write=write,
    )


def rank_q(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[Q(x) for x in row] for row in matrix]
    rank = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][column]
        a[rank] = [x / q for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][column]:
                q = a[i][column]
                a[i] = [x - q * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def determinant(matrix):
    """Bareiss determinant over the integers."""
    if not matrix:
        return 1
    a = [list(map(int, row)) for row in matrix]
    sign = previous = 1
    for k in range(len(a) - 1):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        q = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j] = (a[i][j] * q - a[i][k] * a[k][j]) // previous
        previous = q
    return sign * a[-1][-1]


def fitt_determinantal_divisors(matrix):
    """GCDs of minors, enough for the campaign's small Fitting packets."""
    from math import gcd

    if not matrix or not matrix[0]:
        return (1,)
    rows, columns = len(matrix), len(matrix[0])
    answer = [1]
    for size in range(1, min(rows, columns) + 1):
        divisor = 0
        for rr in combinations(range(rows), size):
            for cc in combinations(range(columns), size):
                minor = tuple(tuple(matrix[i][j] for j in cc) for i in rr)
                divisor = gcd(divisor, abs(determinant(minor)))
        answer.append(divisor)
    return tuple(answer)


def matmul(left, right):
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))

