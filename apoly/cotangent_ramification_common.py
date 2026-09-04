"""Exact deterministic helpers for Works 1048--1064.

The independent Work 1065 reconstruction must not import this module.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from typing import Iterable, Sequence

from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import (
    canonical,
    digest,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


Q = Fraction
Poly = dict[tuple[int, ...], Q]


def pclean(poly: Poly) -> Poly:
    return {tuple(exponents): Q(coefficient) for exponents, coefficient in poly.items() if coefficient}


def pconst(nvars: int, value: int | Fraction) -> Poly:
    return pclean({(0,) * nvars: Q(value)})


def pvar(nvars: int, index: int) -> Poly:
    exponents = [0] * nvars; exponents[index] = 1
    return {tuple(exponents): Q(1)}


def padd(*polys: Poly) -> Poly:
    answer: Poly = {}
    for poly in polys:
        for exponents, coefficient in poly.items():
            answer[exponents] = answer.get(exponents, Q(0)) + coefficient
    return pclean(answer)


def pscale(value: int | Fraction, poly: Poly) -> Poly:
    return pclean({exponents: Q(value) * coefficient for exponents, coefficient in poly.items()})


def psub(left: Poly, right: Poly) -> Poly:
    return padd(left, pscale(-1, right))


def pmul(*polys: Poly) -> Poly:
    if not polys:
        return {(0,): Q(1)}
    answer = pconst(len(next(iter(polys[0]), (0,))), 1)
    for poly in polys:
        product: Poly = {}
        for left_exp, left_coefficient in answer.items():
            for right_exp, right_coefficient in poly.items():
                exponents = tuple(a + b for a, b in zip(left_exp, right_exp))
                product[exponents] = product.get(exponents, Q(0)) + left_coefficient * right_coefficient
        answer = pclean(product)
    return answer


def ppow(poly: Poly, exponent: int) -> Poly:
    if exponent < 0:
        raise ValueError("polynomial exponent must be nonnegative")
    nvars = len(next(iter(poly), (0,)))
    answer = pconst(nvars, 1); base = poly; power = exponent
    while power:
        if power & 1:
            answer = pmul(answer, base)
        base = pmul(base, base); power //= 2
    return answer


def pderivative(poly: Poly, index: int) -> Poly:
    answer: Poly = {}
    for exponents, coefficient in poly.items():
        if exponents[index]:
            target = list(exponents); factor = target[index]; target[index] -= 1
            answer[tuple(target)] = answer.get(tuple(target), Q(0)) + factor * coefficient
    return pclean(answer)


def peval(poly: Poly, values: Sequence[int | Fraction]) -> Q:
    return sum((coefficient * __import__("functools").reduce(
        lambda a, pair: a * Q(pair[0]) ** pair[1], zip(values, exponents), Q(1)
    ) for exponents, coefficient in poly.items()), Q(0))


def psubst(poly: Poly, images: Sequence[Poly]) -> Poly:
    if not images:
        return pconst(0, peval(poly, ()))
    nvars = len(next(iter(images[0]), (0,)))
    answer = pconst(nvars, 0)
    for exponents, coefficient in poly.items():
        term = pconst(nvars, coefficient)
        for image, exponent in zip(images, exponents):
            term = pmul(term, ppow(image, exponent))
        answer = padd(answer, term)
    return answer


def pkey(poly: Poly):
    return tuple(sorted((exponents, coefficient.numerator, coefficient.denominator)
                        for exponents, coefficient in pclean(poly).items()))


def pterms(poly: Poly):
    return tuple({"exponents": exponents, "coefficient": coefficient}
                 for exponents, coefficient in sorted(pclean(poly).items()))


def pdeterminant(matrix: Sequence[Sequence[Poly]]) -> Poly:
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("polynomial determinant requires square matrix")
    nvars = 0
    for row in matrix:
        for entry in row:
            if entry:
                nvars = len(next(iter(entry)))
                break
        if nvars:
            break

    def rec(square):
        size = len(square)
        if size == 0:
            return pconst(nvars, 1)
        answer = pconst(nvars, 0)
        for column in range(size):
            minor = [list(row[:column]) + list(row[column + 1:]) for row in square[1:]]
            answer = padd(answer, pscale((-1) ** column, pmul(square[0][column], rec(minor))))
        return answer

    return rec(matrix)


def pminors(matrix: Sequence[Sequence[Poly]], size: int) -> tuple[Poly, ...]:
    if size == 0:
        nvars = len(next(iter(matrix[0][0]), (0,))) if matrix and matrix[0] else 0
        return (pconst(nvars, 1),)
    if not matrix:
        return ()
    values = []
    for rows in combinations(range(len(matrix)), size):
        for columns in combinations(range(len(matrix[0])), size):
            values.append(pdeterminant([[matrix[i][j] for j in columns] for i in rows]))
    return tuple(values)


def rank_q(matrix: Sequence[Sequence[int | Fraction]]) -> int:
    """Exact row rank over Q, including rectangular and empty matrices."""
    if not matrix:
        return 0
    columns = len(matrix[0])
    if any(len(row) != columns for row in matrix):
        raise ValueError("ragged matrix")
    work = [[Q(entry) for entry in row] for row in matrix]
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [entry / scale for entry in work[rank]]
        for row in range(len(work)):
            if row == rank or not work[row][column]:
                continue
            scale = work[row][column]
            work[row] = [left - scale * right for left, right in zip(work[row], work[rank])]
        rank += 1
        if rank == len(work):
            break
    return rank


def kernel_basis_q(matrix: Sequence[Sequence[int | Fraction]]) -> tuple[tuple[Q, ...], ...]:
    """A deterministic basis of the right kernel over Q."""
    if not matrix:
        return ()
    columns = len(matrix[0])
    work = [[Q(entry) for entry in row] for row in matrix]
    pivot_columns: list[int] = []
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry / scale for entry in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [left - scale * right for left, right in zip(work[row], work[pivot_row])]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == len(work):
            break
    free = [column for column in range(columns) if column not in pivot_columns]
    basis = []
    for free_column in free:
        vector = [Q(0) for _ in range(columns)]
        vector[free_column] = Q(1)
        for row, column in enumerate(pivot_columns):
            vector[column] = -work[row][free_column]
        basis.append(tuple(vector))
    return tuple(basis)


def transpose(matrix: Sequence[Sequence[object]]) -> list[list[object]]:
    if not matrix:
        return []
    return [list(column) for column in zip(*matrix)]


def matmul(left: Sequence[Sequence[object]], right: Sequence[Sequence[object]]):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    if len(left[0]) != len(right):
        raise ValueError("matrix dimensions do not compose")
    return [
        [sum((left[i][k] * right[k][j] for k in range(len(right))), 0)
         for j in range(len(right[0]))]
        for i in range(len(left))
    ]


def determinant(matrix: Sequence[Sequence[int | Fraction]]) -> Q:
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("determinant requires a square matrix")
    if n == 0:
        return Q(1)
    work = [[Q(entry) for entry in row] for row in matrix]
    answer = Q(1)
    for column in range(n):
        pivot = next((row for row in range(column, n) if work[row][column]), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        pivot_value = work[column][column]
        answer *= pivot_value
        for row in range(column + 1, n):
            if not work[row][column]:
                continue
            scale = work[row][column] / pivot_value
            for j in range(column, n):
                work[row][j] -= scale * work[column][j]
    return answer


def inverse_q(matrix: Sequence[Sequence[int | Fraction]]) -> list[list[Q]]:
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError("inverse requires a square matrix")
    work = [[Q(entry) for entry in row] + [Q(int(i == j)) for j in range(n)]
            for i, row in enumerate(matrix)]
    for column in range(n):
        pivot = next((row for row in range(column, n) if work[row][column]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [entry / scale for entry in work[column]]
        for row in range(n):
            if row == column or not work[row][column]:
                continue
            scale = work[row][column]
            work[row] = [left - scale * right for left, right in zip(work[row], work[column])]
    return [row[n:] for row in work]


def minors(matrix: Sequence[Sequence[int | Fraction]], size: int) -> tuple[Q, ...]:
    if size == 0:
        return (Q(1),)
    if not matrix:
        return ()
    row_sets = combinations(range(len(matrix)), size)
    column_sets = tuple(combinations(range(len(matrix[0])), size))
    values = []
    for rows in row_sets:
        for columns in column_sets:
            values.append(determinant([[matrix[i][j] for j in columns] for i in rows]))
    return tuple(values)


def gram(matrix: Sequence[Sequence[int | Fraction]]) -> list[list[Q]]:
    """Column Gram matrix A^T A."""
    return matmul(transpose(matrix), matrix)


def fibre_homology(matrix: Sequence[Sequence[int | Fraction]], source_dim: int | None = None,
                    target_dim: int | None = None) -> tuple[int, int]:
    """Dimensions (H_1,H_0) of a two-term Q-linear complex."""
    rows = len(matrix) if target_dim is None else target_dim
    columns = (len(matrix[0]) if matrix else 0) if source_dim is None else source_dim
    rank = rank_q(matrix)
    return columns - rank, rows - rank


def check_all(checks: dict[str, bool]) -> tuple[int, int]:
    return sum(bool(value) for value in checks.values()), sum(not bool(value) for value in checks.values())


__all__ = [
    "Poly", "Q", "canonical", "check_all", "determinant", "digest", "fibre_homology",
    "gram", "inverse_q", "kernel_basis_q", "matmul", "minors", "payload_bytes", "rank_q",
    "padd", "pclean", "pconst", "pderivative", "pdeterminant", "peval", "pkey",
    "pminors", "pmul", "ppow", "pscale", "psub", "psubst", "pterms", "pvar",
    "root", "seal_payload", "seal_report", "sha256_bytes", "sha256_path", "transpose",
]
