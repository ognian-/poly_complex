#!/usr/bin/env python3
"""Exact finite helpers for the nonlinear coefficiented descent campaign."""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd


def transpose(A):
    return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0]))) if A else ()


def matmul(A, B):
    if not A:
        return ()
    if not B:
        return tuple(() for _ in A)
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))


def matvec(A, x):
    return tuple(sum(row[j] * x[j] for j in range(len(x))) for row in A)


def rank_q(A):
    M = [list(map(Q, row)) for row in A]
    if not M:
        return 0
    rows, cols = len(M), len(M[0])
    rank = column = 0
    while rank < rows and column < cols:
        pivot = next((i for i in range(rank, rows) if M[i][column]), None)
        if pivot is None:
            column += 1
            continue
        M[rank], M[pivot] = M[pivot], M[rank]
        value = M[rank][column]
        M[rank] = [x / value for x in M[rank]]
        for i in range(rows):
            if i != rank and M[i][column]:
                scale = M[i][column]
                M[i] = [a - scale * b for a, b in zip(M[i], M[rank])]
        rank += 1
        column += 1
    return rank


def rank_mod(A, p):
    M = [[int(x) % p for x in row] for row in A]
    if not M:
        return 0
    rows, cols = len(M), len(M[0])
    rank = column = 0
    while rank < rows and column < cols:
        pivot = next((i for i in range(rank, rows) if M[i][column]), None)
        if pivot is None:
            column += 1
            continue
        M[rank], M[pivot] = M[pivot], M[rank]
        inverse = pow(M[rank][column], -1, p)
        M[rank] = [(x * inverse) % p for x in M[rank]]
        for i in range(rows):
            if i != rank and M[i][column]:
                scale = M[i][column]
                M[i] = [(a - scale * b) % p for a, b in zip(M[i], M[rank])]
        rank += 1
        column += 1
    return rank


def homology_ranks(dims, boundaries, rank=rank_q):
    ranks = {degree: rank(boundaries.get(degree, ())) for degree in dims}
    return {degree: dims[degree] - ranks.get(degree, 0) - ranks.get(degree + 1, 0)
            for degree in dims}


def cohomology_ranks(dims, coboundaries, rank=rank_q):
    ranks = {degree: rank(coboundaries.get(degree, ())) for degree in dims}
    return {degree: dims[degree] - ranks.get(degree, 0) - ranks.get(degree - 1, 0)
            for degree in dims}


def square_zero(boundaries):
    return all(not any(x for row in matmul(boundaries[degree - 1], matrix) for x in row)
               for degree, matrix in boundaries.items() if degree - 1 in boundaries)


def kernel_size_mod(A, p):
    columns = len(A[0]) if A else 0
    return p ** (columns - rank_mod(A, p))


def smith_determinantal_divisors(A):
    if not A:
        return ()
    r = rank_q(A)
    values = []
    previous = 1
    for size in range(1, r + 1):
        divisor = 0
        for rows in combinations(range(len(A)), size):
            for cols in combinations(range(len(A[0])), size):
                if size == 1:
                    determinant = A[rows[0]][cols[0]]
                elif size == 2:
                    determinant = (A[rows[0]][cols[0]] * A[rows[1]][cols[1]]
                                   - A[rows[0]][cols[1]] * A[rows[1]][cols[0]])
                else:
                    raise ValueError("campaign fixtures use minors of size at most two")
                divisor = gcd(divisor, abs(determinant))
        values.append(divisor // previous)
        previous = divisor
    return tuple(values)


def truncated_multiply(a, b, order, modulus=None):
    answer = [0] * order
    for i, x in enumerate(a[:order]):
        for j, y in enumerate(b[:order - i]):
            answer[i + j] += x * y
    if modulus is not None:
        answer = [x % modulus for x in answer]
    return tuple(answer)


def mc_axis_solutions(p):
    return tuple((x, y) for x, y in product(range(p), repeat=2) if x * y % p == 0)


def orientation_kind(left_into_two, right_into_two):
    if left_into_two and right_into_two:
        return "sink"
    if not left_into_two and not right_into_two:
        return "source"
    return "mixed"


def powerset(n, include_empty=True):
    start = 0 if include_empty else 1
    return tuple(item for size in range(start, n + 1) for item in combinations(range(n), size))

