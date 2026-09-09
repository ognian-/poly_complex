"""Exact small-matrix helpers for Works 2513--2519."""
from __future__ import annotations

from fractions import Fraction

Q = Fraction


def matrix(rows):
    return tuple(tuple(Q(value) for value in row) for row in rows)


def transpose(a):
    return tuple(zip(*a)) if a else ()


def mul(a, b):
    if not a or not b:
        return ()
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(left, right))
                 for left, right in zip(a, b))


def sub(a, b):
    return tuple(tuple(x - y for x, y in zip(left, right))
                 for left, right in zip(a, b))


def gram(a, target_metric=None):
    if target_metric is None:
        target_metric = identity(len(a))
    return mul(transpose(a), mul(target_metric, a))


def residual(a, source_metric=None, target_metric=None):
    if source_metric is None:
        source_metric = identity(len(a[0]))
    return sub(gram(a, target_metric), source_metric)


def identity(n):
    return matrix(tuple(tuple(int(i == j) for j in range(n)) for i in range(n)))


def quadratic(metric, vector):
    column = tuple((Q(value),) for value in vector)
    return mul(transpose(column), mul(metric, column))[0][0]


def determinant_2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def trace_2(a):
    return a[0][0] + a[1][1]


def serialize(a):
    return tuple(tuple(int(x) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
                       for x in row) for row in a)
