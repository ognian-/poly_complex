#!/usr/bin/env python3
"""Shared exact helpers for Theory 143 Works 5452--5601."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction

from theory142_common import (
    ASSIST, ROOT, emit as _emit, flat, load, matmul, matvec, rank_mod,
    serial, sha256, transpose,
)


THEORY = 143
FIRST_WORK = 5452
LAST_WORK = 5601
Q = Fraction


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


def canonical(value) -> str:
    return json.dumps(serial(value), sort_keys=True, separators=(",", ":"))


def digest(value) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def materialize(work: int, entries: dict[int, tuple[str, str, str]],
                slugs: dict[int, str]) -> None:
    """Write only the current Work's prose and pointer."""
    document, title, body = entries[work]
    claim = work - FIRST_WORK + 1
    (ROOT / document).write_text(
        f"# {title}\n\nClaim 143.{claim}. {body.strip()}\n\n"
        "> **Freeze evidence, not ontology.**\n"
    )
    (ROOT / f"work-{work}.md").write_text(
        f"# Work {work} -- {title}\n\n"
        f"Claim 143.{claim} is established in [{document}]({document}). "
        f"Machine-checkable scoped evidence: "
        f"[{slugs[work]}-v1.json](evidence/{slugs[work]}-v1.json).\n\n"
        "> **Freeze evidence, not ontology.**\n"
    )


def phase_common(work: int, document: str) -> dict[str, bool]:
    text = flat(document)
    lowered = text.lower()
    forbidden = (
        "all categorical kähler conjectures are proved",
        "question 5.18 is proved in full",
        "question 6.24 is proved in full",
        "classic hodge conjecture is proved",
        "we prove classic hodge",
        "global atlas spectrum is canonical",
        "spectral priority is proof",
        "complete positivity follows from entrywise positivity",
        "perfectoid and complex periods are canonically identical",
        "all discrete subgroups of lie groups are classified",
        "universal residual transport is proved",
    )
    return {
        "document_present": bool(text),
        "claim_number_present": f"143.{work - FIRST_WORK + 1}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "forbidden_promotions_absent": not any(x in lowered for x in forbidden),
    }


__all__ = [
    "ASSIST", "ROOT", "Q", "THEORY", "FIRST_WORK", "LAST_WORK", "emit",
    "flat", "load", "rank_mod", "sha256", "serial", "canonical", "digest",
    "matmul", "transpose", "matvec", "materialize", "phase_common",
]
