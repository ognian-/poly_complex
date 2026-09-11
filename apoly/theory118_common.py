#!/usr/bin/env python3
"""Shared exact helpers for Theory 118 Works 3071--3134."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
Q = Fraction


def emit(work: int, slug: str, body: dict, checks: dict, *, write=False):
    """Emit a deterministic receipt with the campaign authority boundary."""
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


def canonical(value) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True)


def rank_q(matrix):
    rows = [[Q(entry) for entry in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        chosen = next((row for row in range(pivot, len(rows))
                       if rows[row][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        scale = rows[pivot][column]
        rows[pivot] = [entry / scale for entry in rows[pivot]]
        for row in range(len(rows)):
            if row == pivot or rows[row][column] == 0:
                continue
            scale = rows[row][column]
            rows[row] = [entry - scale * base
                         for entry, base in zip(rows[row], rows[pivot])]
        pivot += 1
    return pivot


__all__ = [
    "ROOT", "Q", "canonical", "emit", "flat", "load", "rank_q", "sha256",
]
