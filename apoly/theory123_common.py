#!/usr/bin/env python3
"""Shared exact helpers for Theory 123 Works 3383--3446."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
ASSIST = ROOT.parent / "poly-assist"
Q = Fraction


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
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


def rank_mod(rows, prime: int = 1000003) -> int:
    matrix = [[int(x) % prime for x in row] for row in rows]
    matrix = [row for row in matrix if any(row)]
    if not matrix:
        return 0
    pivot = 0
    for column in range(len(matrix[0])):
        chosen = next((i for i in range(pivot, len(matrix)) if matrix[i][column]), None)
        if chosen is None:
            continue
        matrix[pivot], matrix[chosen] = matrix[chosen], matrix[pivot]
        inverse = pow(matrix[pivot][column], -1, prime)
        matrix[pivot] = [(inverse * x) % prime for x in matrix[pivot]]
        for i in range(pivot + 1, len(matrix)):
            if not matrix[i][column]:
                continue
            scale = matrix[i][column]
            matrix[i] = [(x - scale * y) % prime for x, y in zip(matrix[i], matrix[pivot])]
        pivot += 1
        if pivot == len(matrix):
            break
    return pivot


__all__ = ["ASSIST", "ROOT", "Q", "emit", "flat", "load", "rank_mod", "sha256"]
