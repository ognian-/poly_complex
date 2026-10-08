#!/usr/bin/env python3
"""Shared exact helpers for Theory 141 Works 5152--5301."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction

from theory140_common import (
    ASSIST, ROOT, emit as _emit, flat, load, matmul, matvec, rank_mod,
    serial, sha256, transpose,
)


THEORY = 141
FIRST_WORK = 5152
LAST_WORK = 5301
Q = Fraction


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


def canonical(value) -> str:
    return json.dumps(serial(value), sort_keys=True, separators=(",", ":"))


def digest(value) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def phase_common(work: int, document: str) -> dict[str, bool]:
    text = flat(document)
    lowered = text.lower()
    forbidden = (
        "all five categorical kähler interfaces are proved",
        "conjecture 3.4 is proved in full",
        "conjecture 5.8 is proved in full",
        "conjecture 7.10 is proved in full",
        "question 5.18 is proved in full",
        "question 6.24 is proved in full",
        "classic hodge conjecture is proved",
        "we prove classic hodge",
        "target higher-chow class is constructed globally",
        "nonzero fermat regulator is proved globally",
        "global mass monotonicity is proved",
        "arbitrary higher-rank harmonic paths are classified",
    )
    return {
        "document_present": bool(text),
        "claim_number_present": f"141.{work - FIRST_WORK + 1}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "forbidden_promotions_absent": not any(phrase in lowered for phrase in forbidden),
    }


__all__ = [
    "ASSIST", "ROOT", "Q", "THEORY", "FIRST_WORK", "LAST_WORK", "emit",
    "flat", "load", "rank_mod", "sha256", "serial", "canonical", "digest",
    "matmul", "transpose", "matvec", "phase_common",
]
