#!/usr/bin/env python3
"""Shared exact helpers for Theory 114 Works 2863--2910."""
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


def flat(path: str) -> str:
    return " ".join((ROOT / path).read_text().split())


def load(path: str):
    return json.loads((ROOT / path).read_text())


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rank(matrix):
    rows = [[Q(x) for x in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        chosen = next((r for r in range(pivot, len(rows))
                       if rows[r][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        q = rows[pivot][column]
        rows[pivot] = [x / q for x in rows[pivot]]
        for r in range(len(rows)):
            if r == pivot or rows[r][column] == 0:
                continue
            q = rows[r][column]
            rows[r] = [x - q * y for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


def matmul(a, b):
    if not a or not b:
        return []
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


__all__ = ["ROOT", "Q", "emit", "flat", "load", "matmul", "rank", "sha256"]
