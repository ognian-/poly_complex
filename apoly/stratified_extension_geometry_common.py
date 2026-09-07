"""Exact small-model helpers for Works 1616--1642.

Work 1643 must reconstruct the promoted finite spine without this module.
"""
from __future__ import annotations

from fractions import Fraction
from math import gcd


Q = Fraction


def inv_mod(value: int, prime: int) -> int:
    value %= prime
    if not value:
        raise ZeroDivisionError("zero has no inverse")
    return pow(value, prime - 2, prime)


def a2_action(u: int, g1: int, g2: int, prime: int) -> int:
    return (g2 * u * inv_mod(g1, prime)) % prime


def a2_orbit(u: int, prime: int) -> tuple[int, ...]:
    units = range(1, prime)
    return tuple(sorted({a2_action(u, g1, g2, prime)
                         for g1 in units for g2 in units}))


def a2_stabilizer(u: int, prime: int) -> tuple[tuple[int, int], ...]:
    units = range(1, prime)
    return tuple((g1, g2) for g1 in units for g2 in units
                 if a2_action(u, g1, g2, prime) == u % prime)


def rank_q(matrix) -> int:
    if not matrix:
        return 0
    work = [[Q(value) for value in row] for row in matrix]
    columns = len(work[0]); rank = 0
    for column in range(columns):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [value / scale for value in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [a - scale * b for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def determinant(matrix) -> Q:
    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("determinant requires a square matrix")
    if not matrix:
        return Q(1)
    work = [[Q(value) for value in row] for row in matrix]
    answer = Q(1)
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column]), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        pivot_value = work[column][column]; answer *= pivot_value
        for row in range(column + 1, size):
            if work[row][column]:
                scale = work[row][column] / pivot_value
                work[row] = [a - scale*b for a, b in zip(work[row], work[column])]
    return answer


def reduced_fraction(numerator: int, denominator: int) -> tuple[int, int]:
    if denominator == 0:
        raise ZeroDivisionError
    sign = -1 if denominator < 0 else 1
    d = gcd(abs(numerator), abs(denominator))
    return sign * numerator // d, sign * denominator // d
