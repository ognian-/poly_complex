"""Shared exact helpers for Theory 112 Works 2735--2798.

Finite spectral experiments, numerical truncations, and reflective search have
no proof authority.  The independent checker and capstone must not import
this module.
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


__all__ = ["Q", "ROOT", "emit", "flat", "load", "rank", "sha256"]
