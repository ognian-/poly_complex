#!/usr/bin/env python3
"""Shared exact helpers for Theory 113 Works 2799--2862."""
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


def rank(matrix, prime=None):
    rows = [[Q(x) if prime is None else int(x) % prime for x in row]
            for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        selected = next((r for r in range(pivot, len(rows))
                         if rows[r][column]), None)
        if selected is None:
            continue
        rows[pivot], rows[selected] = rows[selected], rows[pivot]
        if prime is None:
            q = rows[pivot][column]
            rows[pivot] = [x / q for x in rows[pivot]]
        else:
            q = pow(rows[pivot][column], -1, prime)
            rows[pivot] = [x * q % prime for x in rows[pivot]]
        for r in range(len(rows)):
            if r == pivot or not rows[r][column]:
                continue
            q = rows[r][column]
            rows[r] = [x - q * y if prime is None else (x - q * y) % prime
                       for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


__all__ = ["ROOT", "Q", "emit", "flat", "load", "rank", "sha256"]
