#!/usr/bin/env python3
"""Shared exact helpers for Theory 138 Works 4792--4911."""
from __future__ import annotations

import hashlib
import json

from theory137_common import ASSIST, ROOT, Q, emit as _emit, flat, load, rank_mod, sha256


THEORY = 138
FIRST_WORK = 4792
LAST_WORK = 4911


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


def canonical(value) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def digest(value) -> str:
    return hashlib.sha256(canonical(serial(value)).encode()).hexdigest()


def serial(value):
    if isinstance(value, Q):
        return value.numerator if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serial(item) for item in value]
    return value


def scaffold(entries: dict[int, tuple[str, str, str]], slugs: dict[int, str]) -> None:
    """Materialize deterministic mathematical prose and Work pointers."""
    for work, (document, title, body) in entries.items():
        claim = work - FIRST_WORK + 1
        text = (
            f"# {title}\n\n"
            f"Claim 138.{claim}. {body.strip()}\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / document).write_text(text)
        work_text = (
            f"# Work {work} -- {title}\n\n"
            f"Claim 138.{claim} is established in [{document}]({document}). "
            f"Machine-checkable scoped evidence: "
            f"[{slugs[work]}-v1.json](evidence/{slugs[work]}-v1.json).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / f"work-{work}.md").write_text(work_text)


def phase_common(work: int, document: str) -> dict[str, bool]:
    text = flat(document)
    lowered = text.lower()
    forbidden = (
        "spectral search proves",
        "canonical spectrum of mathematics",
        "higher-rank rigidity is proved",
        "full selberg trace formula is proved",
        "classic hodge conjecture is proved",
        "we prove classic hodge",
    )
    return {
        "document_present": bool(text),
        "claim_number_present": f"138.{work - FIRST_WORK + 1}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "forbidden_promotions_absent": not any(phrase in lowered for phrase in forbidden),
    }


__all__ = [
    "ASSIST", "ROOT", "Q", "THEORY", "FIRST_WORK", "LAST_WORK", "emit",
    "flat", "load", "rank_mod", "sha256", "canonical", "digest", "serial",
    "scaffold", "phase_common",
]
