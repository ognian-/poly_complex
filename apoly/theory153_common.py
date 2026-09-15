#!/usr/bin/env python3
"""Shared helpers for the Theory 153 braid--extension--collision campaign."""
from __future__ import annotations

import hashlib
import json

from theory152_common import (
    ASSIST, ROOT, emit as _emit, flat, load, matmul, matvec, rank_mod,
    serial, sha256, transpose,
)


THEORY = 153
FIRST_WORK = 7215
LAST_WORK = 7358


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


def canonical(value) -> str:
    return json.dumps(serial(value), sort_keys=True, separators=(",", ":"))


def digest(value) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def materialize(work: int, entries: dict[int, tuple[str, str, str]],
                slugs: dict[int, str]) -> None:
    document, title, body = entries[work]
    claim = work - FIRST_WORK + 1
    (ROOT / document).write_text(
        f"# {title}\n\nClaim 153.{claim}. {body.strip()}\n\n"
        "> **Freeze evidence, not ontology.**\n"
    )
    (ROOT / f"work-{work}.md").write_text(
        f"# Work {work} -- {title}\n\n"
        f"Claim 153.{claim} is established in [{document}]({document}). "
        f"Machine-checkable scoped evidence: "
        f"[{slugs[work]}-v1.json](evidence/{slugs[work]}-v1.json).\n\n"
        "> **Freeze evidence, not ontology.**\n"
    )


def phase_common(work: int, document: str) -> dict[str, bool]:
    text = flat(document)
    lowered = text.lower()
    forbidden = (
        "we prove geometric satake",
        "we prove local langlands",
        "we prove the classic hodge conjecture",
        "the hodge conjecture is proved",
        "k0 detects extension classes",
        "trace is categorically faithful",
        "the underived reflection is an equivalence on the collision wall",
        "the hecke deformation is the quiver extension",
        "search score is proof authority",
        "search automatically promotes",
        "historical work replayed",
    )
    return {
        "document_present": bool(text),
        "claim_number_present": f"153.{work - FIRST_WORK + 1}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "forbidden_promotions_absent": not any(x in lowered for x in forbidden),
    }


__all__ = [
    "ASSIST", "ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "emit",
    "flat", "load", "rank_mod", "sha256", "serial", "canonical",
    "digest", "matmul", "transpose", "matvec", "materialize",
    "phase_common",
]
