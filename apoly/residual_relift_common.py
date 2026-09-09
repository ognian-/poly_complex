"""Shared exact helpers for Works 2535--2598.

The campaign's independent reconstruction and capstone deliberately do not
import this module.  Every artifact records that no historical Work was
replayed: old evidence is an input where pinned, never an executable oracle.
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
        {"work": work, "historical_work_replays": 0, **body},
        checks,
        write=write,
    )


def rank(matrix, modulus: int | None = None) -> int:
    """Rank over Q, or over F_p when ``modulus`` is supplied."""
    if not matrix or not matrix[0]:
        return 0
    if modulus is None:
        a = [[Q(x) for x in row] for row in matrix]
        zero = Q(0)
        inverse = lambda x: 1 / x
    else:
        a = [[int(x) % modulus for x in row] for row in matrix]
        zero = 0
        inverse = lambda x: pow(int(x), -1, modulus)
    pivot_row = 0
    for column in range(len(a[0])):
        pivot = next((row for row in range(pivot_row, len(a))
                      if a[row][column] != zero), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = inverse(a[pivot_row][column])
        a[pivot_row] = [
            value * scale if modulus is None else value * scale % modulus
            for value in a[pivot_row]
        ]
        for row in range(len(a)):
            if row == pivot_row or a[row][column] == zero:
                continue
            scale = a[row][column]
            a[row] = [
                value - scale * pivot_value if modulus is None
                else (value - scale * pivot_value) % modulus
                for value, pivot_value in zip(a[row], a[pivot_row])
            ]
        pivot_row += 1
    return pivot_row


def determinant(matrix) -> int:
    """Bareiss determinant over the integers."""
    if not matrix:
        return 1
    a = [list(map(int, row)) for row in matrix]
    sign = previous = 1
    for k in range(len(a) - 1):
        pivot = next((row for row in range(k, len(a)) if a[row][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        value = a[k][k]
        for row in range(k + 1, len(a)):
            for column in range(k + 1, len(a)):
                a[row][column] = (
                    a[row][column] * value - a[row][k] * a[k][column]
                ) // previous
        previous = value
    return sign * a[-1][-1]


def determinantal_divisors(matrix):
    from math import gcd
    if not matrix or not matrix[0]:
        return (1,)
    rows, columns = len(matrix), len(matrix[0])
    answer = [1]
    for size in range(1, min(rows, columns) + 1):
        value = 0
        for row_indices in combinations(range(rows), size):
            for column_indices in combinations(range(columns), size):
                minor = tuple(tuple(matrix[i][j] for j in column_indices)
                              for i in row_indices)
                value = gcd(value, abs(determinant(minor)))
        answer.append(value)
    return tuple(answer)


def matmul(left, right):
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def transpose(matrix):
    return tuple(zip(*matrix)) if matrix else ()

