"""Exact finite helpers for Works 1921--1965.

This module deliberately models finite algebraic shadows.  It contains no
analytic sheaves, completed tensor products, or source-theorem oracle.
Work 1966's clean-room reconstruction must not import it.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

Q = Fraction


def matmul(left, right):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [[sum(Q(left[i][k]) * Q(right[k][j]) for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def zeros(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def block_vertical(*blocks):
    return [list(row) for block in blocks for row in block]


def block_horizontal(*blocks):
    if not blocks:
        return []
    return [sum((list(block[i]) for block in blocks), []) for i in range(len(blocks[0]))]


def scale(value, matrix):
    return [[Q(value) * Q(entry) for entry in row] for row in matrix]


def kron(left, right):
    return [[Q(left[i][j]) * Q(right[a][b])
             for j in range(len(left[0])) for b in range(len(right[0]))]
            for i in range(len(left)) for a in range(len(right))]


def rank_q(matrix):
    if not matrix:
        return 0
    work = [[Q(x) for x in row] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        q = work[rank][column]
        work[rank] = [x / q for x in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                q = work[row][column]
                work[row] = [x - q * y for x, y in zip(work[row], work[rank])]
        rank += 1
    return rank


def matrix_is_zero(matrix):
    return all(Q(entry) == 0 for row in matrix for entry in row)


def clean_matrix(matrix):
    return tuple(tuple(int(x) if Q(x).denominator == 1 else (Q(x).numerator, Q(x).denominator)
                       for x in row) for row in matrix)


def interval_complex():
    """Cellular cochains on one oriented interval."""
    return {"dimensions": (2, 1), "d0": [[-1, 1]], "h": (1, 0)}


def mixed_interval_bicomplex():
    """Tensor of real and transverse interval cochains, with Koszul sign."""
    d = [[-1, 1]]
    d_r_00 = kron(d, identity(2))
    d_b_00 = kron(identity(2), d)
    d_b_10 = kron(identity(1), d)
    d_r_01 = kron(d, identity(1))
    total_d0 = block_vertical(d_r_00, d_b_00)
    total_d1 = block_horizontal(scale(-1, d_b_10), d_r_01)
    return {
        "bidegree_dimensions": {(0, 0): 4, (1, 0): 2, (0, 1): 2, (1, 1): 1},
        "d_r_00": d_r_00,
        "d_b_00": d_b_00,
        "d_b_10": d_b_10,
        "d_r_01": d_r_01,
        "total_dimensions": (4, 4, 1),
        "total_d0": total_d0,
        "total_d1": total_d1,
    }


def cohomology_dimensions(dimensions, differentials):
    ranks = tuple(rank_q(d) for d in differentials)
    return tuple(dimensions[i] - (ranks[i] if i < len(ranks) else 0)
                 - (ranks[i - 1] if i else 0) for i in range(len(dimensions)))


def chart_schema(leaf_dimension: int, transverse_dimension: int):
    return {
        "chart": f"B^{leaf_dimension} x Delta^{transverse_dimension}",
        "ambient_real_dimension": leaf_dimension + 2 * transverse_dimension,
        "V_complex_rank": leaf_dimension + transverse_dimension,
        "leaf_real_rank": leaf_dimension,
        "transverse_complex_rank": transverse_dimension,
        "generators": {
            "leaf": tuple(f"d/dt_{i + 1}" for i in range(leaf_dimension)),
            "transverse": tuple(f"d/dbar(z)_{j + 1}" for j in range(transverse_dimension)),
        },
        "mixed_differential": "d_R + bar_d",
    }


SEVEN_RANKS = (
    "leafwise-de-Rham", "transverse-Dolbeault", "internal-cochain",
    "Cech-descent", "response-filtration", "topological-attachment",
    "proof-coherence",
)


def typed_boundary(name, ranks, source, target, guards=()):
    return {
        "name": name,
        "rank_vector": tuple(ranks),
        "source": source,
        "target": target,
        "guards": tuple(guards),
    }


def all_binary_vectors(size):
    return tuple(product((0, 1), repeat=size))

