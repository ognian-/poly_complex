"""Shared exact helpers for Works 2471--2534.

The campaign capstone must not import this module.  Evidence emitted here is
sealed by the repository's established artifact format and explicitly records
that no historical Work script was replayed.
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
        inv = lambda x: 1 / x
        zero = Q(0)
    else:
        a = [[int(x) % modulus for x in row] for row in matrix]
        inv = lambda x: pow(int(x), -1, modulus)
        zero = 0
    r = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][column] != zero), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        q = inv(a[r][column])
        a[r] = [(x * q) if modulus is None else (x * q) % modulus for x in a[r]]
        for i in range(len(a)):
            q = a[i][column]
            if i != r and q != zero:
                a[i] = [(x - q * y) if modulus is None else (x - q * y) % modulus
                        for x, y in zip(a[i], a[r])]
        r += 1
    return r


def determinant(matrix) -> int:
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


def determinantal_divisors(matrix):
    from math import gcd
    if not matrix or not matrix[0]:
        return (1,)
    rows, columns = len(matrix), len(matrix[0])
    answer = [1]
    for size in range(1, min(rows, columns) + 1):
        value = 0
        for rr in combinations(range(rows), size):
            for cc in combinations(range(columns), size):
                minor = tuple(tuple(matrix[i][j] for j in cc) for i in rr)
                value = gcd(value, abs(determinant(minor)))
        answer.append(value)
    return tuple(answer)


def matmul(left, right):
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def transpose(matrix):
    return tuple(zip(*matrix)) if matrix else ()
