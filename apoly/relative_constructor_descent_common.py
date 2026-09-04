"""Deterministic helpers for Works 1028--1044.

Work 1045's independent reconstruction must not import this module.
"""
from __future__ import annotations

from fractions import Fraction
from typing import Hashable, Iterable

from semantic_comparison_common import canonical, digest, payload_bytes, root


Vector = dict[Hashable, int]


def clean(vector: Vector) -> Vector:
    return {key: value for key, value in vector.items() if value}


def add(*vectors: Vector) -> Vector:
    answer: Vector = {}
    for vector in vectors:
        for key, value in vector.items():
            answer[key] = answer.get(key, 0) + value
    return clean(answer)


def scale(coefficient: int, vector: Vector) -> Vector:
    return clean({key: coefficient * value for key, value in vector.items()})


def linear_combination(terms: Iterable[tuple[int, Vector]]) -> Vector:
    return add(*(scale(coefficient, vector) for coefficient, vector in terms))


def rank_q(matrix: list[list[int | Fraction]]) -> int:
    if not matrix:
        return 0
    work = [[Fraction(value) for value in row] for row in matrix]
    rows, columns = len(work), len(work[0])
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        value = work[rank][column]
        work[rank] = [entry / value for entry in work[rank]]
        for row in range(rows):
            if row == rank or not work[row][column]:
                continue
            value = work[row][column]
            work[row] = [left - value * right for left, right in zip(work[row], work[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


__all__ = [
    "Vector", "add", "canonical", "clean", "digest", "linear_combination",
    "payload_bytes", "rank_q", "root", "scale",
]

