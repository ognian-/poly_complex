"""Shared exact helpers for Theory 111 Works 2671--2734.

Campaign search and numerical continuation have no proof authority.  The
independent checker and capstone do not import this module.
"""
from __future__ import annotations

import hashlib
import json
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
        checks,
        write=write,
    )


def load(path: str):
    return json.loads((ROOT / path).read_text())


def flat(path: str):
    return " ".join((ROOT / path).read_text().split())


def sha256(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def zero(n=2):
    return tuple(tuple(Q(0) for _ in range(n)) for _ in range(n))


def eye(n=2):
    return tuple(tuple(Q(int(i == j)) for j in range(n)) for i in range(n))


def transpose(a):
    return tuple(zip(*a)) if a else ()


def mm(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def ma(*matrices):
    return tuple(tuple(sum((a[i][j] for a in matrices), Q(0))
                       for j in range(len(matrices[0][0])))
                 for i in range(len(matrices[0])))


def ms(q, a):
    return tuple(tuple(q * x for x in row) for row in a)


def comm(a):
    return ma(mm(a, transpose(a)), ms(-1, mm(transpose(a), a)))


def bracket(a, b):
    return ma(mm(a, b), ms(-1, mm(b, a)))


def trace(a):
    return sum((a[i][i] for i in range(len(a))), Q(0))


def frobenius_sq(a):
    return sum((x * x for row in a for x in row), Q(0))


def rank(matrix):
    rows = [[Q(x) for x in row] for row in matrix]
    if not rows:
        return 0
    pivot = 0
    for col in range(len(rows[0])):
        selected = next((r for r in range(pivot, len(rows)) if rows[r][col]), None)
        if selected is None:
            continue
        rows[pivot], rows[selected] = rows[selected], rows[pivot]
        q = rows[pivot][col]
        rows[pivot] = [x / q for x in rows[pivot]]
        for r in range(len(rows)):
            if r == pivot or not rows[r][col]:
                continue
            q = rows[r][col]
            rows[r] = [x - q * y for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


__all__ = [
    "Q", "ROOT", "bracket", "comm", "emit", "eye", "flat",
    "frobenius_sq", "load", "ma", "mm", "ms", "rank", "sha256",
    "trace", "transpose", "zero",
]
