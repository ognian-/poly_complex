"""Exact small-matrix helpers for Works 1587--1610.

The independent reconstruction in Work 1611 deliberately does not import
this module.
"""
from __future__ import annotations
from fractions import Fraction as F

Matrix = tuple[tuple[F, ...], ...]


def matrix(rows) -> Matrix:
    return tuple(tuple(F(x) for x in row) for row in rows)


def zero(n: int, m: int | None = None) -> Matrix:
    return tuple(tuple(F(0) for _ in range(n if m is None else m)) for _ in range(n))


def transpose(a: Matrix) -> Matrix:
    return tuple(tuple(row) for row in zip(*a))


def add(*matrices: Matrix) -> Matrix:
    if not matrices:
        return ()
    return tuple(tuple(sum((a[i][j] for a in matrices), F(0))
                       for j in range(len(matrices[0][0])))
                 for i in range(len(matrices[0])))


def scale(c, a: Matrix) -> Matrix:
    c = F(c)
    return tuple(tuple(c * x for x in row) for row in a)


def sub(a: Matrix, b: Matrix) -> Matrix:
    return add(a, scale(-1, b))


def multiply(a: Matrix, b: Matrix) -> Matrix:
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
                       for j in range(len(b[0])))
                 for i in range(len(a)))


def bracket(a: Matrix, b: Matrix) -> Matrix:
    return sub(multiply(a, b), multiply(b, a))


def star_commutator(a: Matrix) -> Matrix:
    return bracket(transpose(a), a)


def commutator_linear(base: Matrix, direction: Matrix) -> Matrix:
    return add(bracket(transpose(base), direction),
               bracket(transpose(direction), base))


def trace(a: Matrix) -> F:
    return sum((a[i][i] for i in range(len(a))), F(0))


def encode(a: Matrix):
    return tuple(tuple(str(x) for x in row) for row in a)


def diagonal(a: Matrix) -> bool:
    return all(i == j or x == 0 for i, row in enumerate(a) for j, x in enumerate(row))


def off_diagonal(a: Matrix) -> bool:
    return all(a[i][i] == 0 for i in range(len(a)))
