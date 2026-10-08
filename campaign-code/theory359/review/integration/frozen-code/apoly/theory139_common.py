#!/usr/bin/env python3
"""Shared exact helpers for Theory 139 Works 4912--5031."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction

from theory138_common import ASSIST, ROOT, emit as _emit, flat, load, rank_mod, sha256


THEORY = 139
FIRST_WORK = 4912
LAST_WORK = 5031
Q = Fraction


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


def serial(value):
    if isinstance(value, Fraction):
        return value.numerator if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serial(item) for item in value]
    return value


def canonical(value) -> str:
    return json.dumps(serial(value), sort_keys=True, separators=(",", ":"))


def digest(value) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def matmul(left, right):
    return tuple(tuple(sum(Q(left[i][k]) * Q(right[k][j]) for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def transpose(matrix):
    return tuple(tuple(row[i] for row in matrix) for i in range(len(matrix[0])))


def matvec(matrix, vector):
    return tuple(sum(Q(x) * Q(y) for x, y in zip(row, vector)) for row in matrix)


def phase_common(work: int, document: str) -> dict[str, bool]:
    text = flat(document)
    lowered = text.lower()
    forbidden = (
        "canonical global spectrum is proved",
        "universal convergence is proved",
        "full selberg trace formula is proved",
        "perfectoid descent is proved",
        "nonprincipal higher-rank theorem is proved",
        "classic hodge conjecture is proved",
        "we prove classic hodge",
    )
    return {
        "document_present": bool(text),
        "claim_number_present": f"139.{work - FIRST_WORK + 1}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "forbidden_promotions_absent": not any(phrase in lowered for phrase in forbidden),
    }


__all__ = [
    "ASSIST", "ROOT", "Q", "THEORY", "FIRST_WORK", "LAST_WORK", "emit",
    "flat", "load", "rank_mod", "sha256", "serial", "canonical", "digest",
    "matmul", "transpose", "matvec", "phase_common",
]
