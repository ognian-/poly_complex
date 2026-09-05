"""Exact finite helpers for the canonical comparison-prism campaign."""
from __future__ import annotations

from fractions import Fraction


Q = Fraction
BASIS = ("1", "alpha", "beta", "omega")
DEGREE = {"1": 0, "alpha": 1, "beta": 1, "omega": 2}


def exterior_mul(left: str, right: str):
    return {
        ("1", "1"): ("1", 1), ("1", "alpha"): ("alpha", 1),
        ("1", "beta"): ("beta", 1), ("1", "omega"): ("omega", 1),
        ("alpha", "1"): ("alpha", 1), ("beta", "1"): ("beta", 1),
        ("omega", "1"): ("omega", 1), ("alpha", "beta"): ("omega", 1),
        ("beta", "alpha"): ("omega", -1),
    }.get((left, right), (None, 0))


def ql_add(left, right):
    """Add a+b*lambda pairs over Q, with lambda^2 supplied only to multiplication."""
    return (Q(left[0]) + Q(right[0]), Q(left[1]) + Q(right[1]))


def ql_scale(value, item):
    return (Q(value) * Q(item[0]), Q(value) * Q(item[1]))


def ql_mul(left, right, lambda_squared):
    a, b = map(Q, left); c, d = map(Q, right); delta = Q(lambda_squared)
    return (a * c + b * d * delta, a * d + b * c)


def matrix_vector_ql(matrix, vector, lambda_squared):
    return tuple(ql_add(*((ql_mul(entry, value, lambda_squared) for entry, value in zip(row, vector)))) if len(row) == 2 else None for row in matrix)


def matrix_mul(left, right):
    return tuple(tuple(sum(Q(left[i][k]) * Q(right[k][j]) for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def matrix_det2(matrix):
    return Q(matrix[0][0]) * Q(matrix[1][1]) - Q(matrix[0][1]) * Q(matrix[1][0])


def exterior_matrix(matrix):
    """Matrix of Lambda^*A on (1,alpha,beta,omega)."""
    a, b = map(Q, matrix[0]); c, d = map(Q, matrix[1])
    return ((Q(1), 0, 0, 0), (0, a, b, 0), (0, c, d, 0), (0, 0, 0, a * d - b * c))
