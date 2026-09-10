"""Shared exact helpers for Works 2599--2670.

The independent reconstruction and capstone must not import this module.
SQLite is a derived index in this campaign; canonical evidence remains
content-addressed text.
"""
from __future__ import annotations

import hashlib
import json
import re
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
Q = Fraction


def emit(work: int, slug: str, body: dict, checks: dict, *, write=False):
    return emit_artifact(
        f"Coh_poly/work{work}-{slug}/v1",
        f"evidence/{slug}-v1.json",
        {"work": work, "historical_work_replays": 0, **body},
        checks, write=write,
    )


def load(path: str):
    return json.loads((ROOT / path).read_text())


def sha256(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def primary_evidence(work: int):
    links = re.findall(
        r"\((evidence/[^)]+\.json)\)",
        (ROOT / f"work-{work}.md").read_text(),
    )
    if not links:
        raise ValueError(f"Work {work} has no evidence link")
    return links[-1]


def transpose(matrix):
    return tuple(zip(*matrix)) if matrix else ()


def matmul(left, right):
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def madd(left, right, scalar=1):
    return tuple(tuple(left[i][j] + scalar * right[i][j]
                       for j in range(len(left[0])))
                 for i in range(len(left)))


def eye(n: int):
    return tuple(tuple(Q(int(i == j)) for j in range(n)) for i in range(n))


def rank(matrix):
    if not matrix:
        return 0
    rows = [[Q(value) for value in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0])):
        chosen = next((row for row in range(pivot, len(rows))
                       if rows[row][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        value = rows[pivot][column]
        rows[pivot] = [entry / value for entry in rows[pivot]]
        for row in range(len(rows)):
            if row == pivot or not rows[row][column]:
                continue
            value = rows[row][column]
            rows[row] = [a - value * b
                         for a, b in zip(rows[row], rows[pivot])]
        pivot += 1
    return pivot


def commutator(a, b):
    return madd(matmul(a, b), matmul(b, a), -1)


def compositions(n: int):
    for cuts in range(1 << max(n - 1, 0)):
        sizes, current = [], 1
        for i in range(n - 1):
            if cuts & (1 << i):
                sizes.append(current)
                current = 1
            else:
                current += 1
        sizes.append(current)
        yield tuple(sizes)


__all__ = [
    "Q", "ROOT", "commutator", "compositions", "emit", "eye", "load",
    "madd", "matmul", "primary_evidence", "rank", "sha256", "transpose",
]
