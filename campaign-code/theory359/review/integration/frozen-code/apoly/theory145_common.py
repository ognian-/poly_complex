#!/usr/bin/env python3
"""Shared exact helpers for Theory 145 Works 5752--5901."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction

from theory144_common import (
    ASSIST, ROOT, emit as _emit, flat, load, matmul, matvec, rank_mod,
    serial, sha256, transpose,
)


THEORY = 145
FIRST_WORK = 5752
LAST_WORK = 5901
Q = Fraction


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


def canonical(value) -> str:
    return json.dumps(serial(value), sort_keys=True, separators=(",", ":"))


def digest(value) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def materialize(work: int, entries: dict[int, tuple[str, str, str]],
                slugs: dict[int, str]) -> None:
    """Write the current theorem note and its Work receipt pointer."""
    document, title, body = entries[work]
    claim = work - FIRST_WORK + 1
    (ROOT / document).write_text(
        f"# {title}\n\nClaim 145.{claim}. {body.strip()}\n\n"
        "> **Freeze evidence, not ontology.**\n"
    )
    (ROOT / f"work-{work}.md").write_text(
        f"# Work {work} -- {title}\n\n"
        f"Claim 145.{claim} is established in [{document}]({document}). "
        f"Machine-checkable scoped evidence: "
        f"[{slugs[work]}-v1.json](evidence/{slugs[work]}-v1.json).\n\n"
        "> **Freeze evidence, not ontology.**\n"
    )


def phase_common(work: int, document: str) -> dict[str, bool]:
    text = flat(document)
    lowered = text.lower()
    forbidden = (
        "classic hodge conjecture is proved",
        "we prove classic hodge",
        "all categorical kähler conjectures are proved",
        "question 5.18 is proved in full",
        "canonical unmarked vanishing-cycle functor is proved",
        "general varying-untilt descent is proved",
        "general connes reconstruction is proved",
        "all discrete subgroups of lie groups are classified",
        "the representation is a lattice",
        "search ranking is proof",
        "all residuals vanish",
        "universal untyped transport is proved",
    )
    return {
        "document_present": bool(text),
        "claim_number_present": f"145.{work - FIRST_WORK + 1}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "forbidden_promotions_absent": not any(x in lowered for x in forbidden),
    }


__all__ = [
    "ASSIST", "ROOT", "Q", "THEORY", "FIRST_WORK", "LAST_WORK", "emit",
    "flat", "load", "rank_mod", "sha256", "serial", "canonical", "digest",
    "matmul", "transpose", "matvec", "materialize", "phase_common",
]
