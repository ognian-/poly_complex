"""Exact helpers for Works 1648--1676.

Work 1677 deliberately reconstructs promoted seams without importing this
module.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product


Q = Fraction


def inv_mod(value: int, prime: int) -> int:
    value %= prime
    if not value:
        raise ZeroDivisionError("zero has no inverse")
    return pow(value, prime - 2, prime)


def a3_action(a: int, b: int, gauge: tuple[int, int, int],
              prime: int) -> tuple[int, int]:
    g1, g2, g3 = gauge
    return (
        g2 * a * inv_mod(g1, prime) % prime,
        g3 * b * inv_mod(g2, prime) % prime,
    )


def a3_orbit(a: int, b: int, prime: int) -> tuple[tuple[int, int], ...]:
    units = range(1, prime)
    return tuple(sorted({
        a3_action(a, b, gauge, prime)
        for gauge in product(units, repeat=3)
    }))


def a3_stabilizer(a: int, b: int, prime: int) -> tuple[tuple[int, int, int], ...]:
    units = range(1, prime)
    return tuple(
        gauge for gauge in product(units, repeat=3)
        if a3_action(a, b, gauge, prime) == (a % prime, b % prime)
    )


def rank_q(matrix) -> int:
    if not matrix:
        return 0
    work = [[Q(value) for value in row] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next(
            (row for row in range(rank, len(work)) if work[row][column]),
            None,
        )
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [entry / scale for entry in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [
                    left - scale * right
                    for left, right in zip(work[row], work[rank])
                ]
        rank += 1
    return rank


def determinant(matrix):
    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("determinant requires a square matrix")
    work = [[Q(value) for value in row] for row in matrix]
    answer = Q(1)
    for column in range(size):
        pivot = next(
            (row for row in range(column, size) if work[row][column]),
            None,
        )
        if pivot is None:
            return Q(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        pivot_value = work[column][column]
        answer *= pivot_value
        for row in range(column + 1, size):
            if work[row][column]:
                scale = work[row][column] / pivot_value
                work[row] = [
                    left - scale * right
                    for left, right in zip(work[row], work[column])
                ]
    return answer


def matmul(left, right):
    return tuple(tuple(
        sum(left[i][k] * right[k][j] for k in range(len(right)))
        for j in range(len(right[0]))
    ) for i in range(len(left)))


def identity(size: int):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def transpose(matrix):
    return tuple(zip(*matrix))


def matvec(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def incidence_path(vertices: int):
    """Columns are oriented edges i -> i+1."""
    return tuple(tuple(
        -1 if vertex == edge else 1 if vertex == edge + 1 else 0
        for edge in range(vertices - 1)
    ) for vertex in range(vertices))


def incidence_cycle(vertices: int):
    """Columns are cyclic oriented edges i -> i+1 mod n."""
    return tuple(tuple(
        -1 if vertex == edge else 1 if vertex == (edge + 1) % vertices else 0
        for edge in range(vertices)
    ) for vertex in range(vertices))
