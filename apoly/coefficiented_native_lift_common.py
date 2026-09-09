#!/usr/bin/env python3
"""Finite exact helpers for the Coefficiented Relative Fibre campaign."""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations
from math import gcd


def transpose(A):
    if not A:
        return ()
    return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0])))


def matmul(A, B):
    if not A:
        return ()
    if not B:
        return tuple(() for _ in A)
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))


def rank_q(A):
    M = [list(map(Q, row)) for row in A]
    if not M:
        return 0
    rows, cols = len(M), len(M[0])
    rank = col = 0
    while rank < rows and col < cols:
        pivot = next((i for i in range(rank, rows) if M[i][col]), None)
        if pivot is None:
            col += 1
            continue
        M[rank], M[pivot] = M[pivot], M[rank]
        p = M[rank][col]
        M[rank] = [x / p for x in M[rank]]
        for i in range(rows):
            if i != rank and M[i][col]:
                q = M[i][col]
                M[i] = [a - q * b for a, b in zip(M[i], M[rank])]
        rank += 1
        col += 1
    return rank


def homology_ranks(dims, boundaries):
    """Rational homology ranks; boundary[d] maps C_d to C_(d-1)."""
    ranks = {degree: rank_q(boundaries.get(degree, ())) for degree in dims}
    return {degree: dims[degree] - ranks.get(degree, 0) - ranks.get(degree + 1, 0)
            for degree in dims}


def square_zero(boundaries):
    for degree, matrix in boundaries.items():
        lower = boundaries.get(degree - 1)
        if lower is not None and any(x for row in matmul(lower, matrix) for x in row):
            return False
    return True


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def minors(A, size):
    if size == 0:
        return (1,)
    if not A or size > len(A) or size > len(A[0]):
        return ()
    answer = []
    for rows in combinations(range(len(A)), size):
        for cols in combinations(range(len(A[0])), size):
            M = [[A[i][j] for j in cols] for i in rows]
            if size == 1:
                answer.append(M[0][0])
            elif size == 2:
                answer.append(det2(M))
            else:
                # Bareiss elimination, exact over integers.
                B = [row[:] for row in M]
                sign = 1
                previous = 1
                for k in range(size - 1):
                    if B[k][k] == 0:
                        pivot = next((i for i in range(k + 1, size) if B[i][k]), None)
                        if pivot is None:
                            B[-1][-1] = 0
                            break
                        B[k], B[pivot] = B[pivot], B[k]
                        sign *= -1
                    pivot = B[k][k]
                    for i in range(k + 1, size):
                        for j in range(k + 1, size):
                            B[i][j] = (B[i][j] * pivot - B[i][k] * B[k][j]) // previous
                    previous = pivot
                answer.append(sign * B[-1][-1])
    return tuple(answer)


def determinantal_divisors(A):
    r = rank_q(A)
    answer = []
    for size in range(1, r + 1):
        values = minors(A, size)
        g = 0
        for value in values:
            g = gcd(g, abs(value))
        answer.append(g)
    return tuple(answer)


def smith_factors(A):
    divs = determinantal_divisors(A)
    previous = 1
    answer = []
    for value in divs:
        answer.append(value // previous)
        previous = value
    return tuple(answer)


def lcm_monomials(monomials, variables=None):
    if variables is None:
        variables = len(monomials[0]) if monomials else 0
    return tuple(max((m[i] for m in monomials), default=0) for i in range(variables))


def monomial_subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def monomial_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def taylor_boundary(indices, generators):
    indices = tuple(indices)
    whole = lcm_monomials(tuple(generators[i] for i in indices), len(generators[0]))
    answer = {}
    for position, removed in enumerate(indices):
        rest = indices[:position] + indices[position + 1:]
        lower = lcm_monomials(tuple(generators[i] for i in rest), len(generators[0]))
        key = (rest, monomial_subtract(whole, lower))
        answer[key] = answer.get(key, 0) + (-1) ** position
    return {key: value for key, value in answer.items() if value}


def taylor_d2(indices, generators):
    answer = {}
    for (middle, a), ca in taylor_boundary(indices, generators).items():
        for (lower, b), cb in taylor_boundary(middle, generators).items():
            key = (lower, monomial_add(a, b))
            answer[key] = answer.get(key, 0) + ca * cb
    return {key: value for key, value in answer.items() if value}


def c5_sr_generators():
    cycle_edges = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
    nonedges = tuple((i, j) for i in range(5) for j in range(i + 1, 5)
                     if (i, j) not in cycle_edges)
    return tuple(tuple(int(k in edge) for k in range(5)) for edge in nonedges)


def powerset_nonempty(n):
    return tuple(I for size in range(1, n + 1) for I in combinations(range(n), size))


V_DIMS = {0: 3, 1: 2}
V_BOUNDARIES = {1: ((-1, -1), (1, 0), (0, 1))}
P1_ORBIT_DIMS = {0: 2, 1: 1, 2: 1}
P1_ORBIT_BOUNDARIES = {1: ((1,), (-1,)), 2: ((0,),)}


def image_mod(A, modulus, step=1):
    from itertools import product
    source = tuple(range(0, modulus, step))
    domain = tuple(product(source, repeat=len(A[0])))
    image = {tuple(sum(A[i][j] * x[j] for j in range(len(x))) % modulus
                   for i in range(len(A))) for x in domain}
    return {"domain": len(domain), "image": len(image),
            "kernel": len(domain) // len(image)}
