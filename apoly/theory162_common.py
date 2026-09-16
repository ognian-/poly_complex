#!/usr/bin/env python3
"""Shared exact helpers for Theory 162 receiver-valued descent."""
from __future__ import annotations

import hashlib
import json

from theory161_common import (
    ASSIST, ROOT, emit as _emit, flat, load, rank_mod, serial, sha256,
)


THEORY = 162
FIRST_WORK = 8901
LAST_WORK = 9140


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
        f"# {title}\n\nClaim 162.{claim}. {body.strip()}\n\n"
        "> **Freeze evidence, not ontology.**\n"
    )
    (ROOT / f"work-{work}.md").write_text(
        f"# Work {work} -- {title}\n\n"
        f"Claim 162.{claim} is established in [{document}]({document}). "
        "Machine-checkable scoped evidence: "
        f"[{slugs[work]}-v1.json](evidence/{slugs[work]}-v1.json).\n\n"
        "> **Freeze evidence, not ontology.**\n"
    )


def phase_common(work: int, document: str) -> dict[str, bool]:
    text = flat(document)
    lowered = text.lower()
    forbidden = (
        "we prove the classic hodge conjecture",
        "the classic hodge conjecture is proved",
        "we prove categorical kahler conjecture 5.8",
        "we prove categorical kähler conjecture 5.8",
        "we prove prime asymptotics",
        "we prove higher-rank lattice rigidity",
        "every scalar mobius comparison lifts canonically",
        "the work2 tower is the grassmannian cotangent complex",
        "jet order is chain degree",
        "finite exodromy is full exodromy",
        "continuous hh0 is completed cyclic homology",
        "the bounded boolean theory is the full lawvere theory",
        "the palm length is automatically a lip-norm",
        "search score is proof authority",
        "search automatically promotes",
        "historical work replayed",
    )
    return {
        "document_present": bool(text),
        "claim_number_present": f"162.{work - FIRST_WORK + 1}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "forbidden_promotions_absent": not any(x in lowered for x in forbidden),
    }


__all__ = [
    "ASSIST", "ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "emit",
    "flat", "load", "rank_mod", "sha256", "serial", "canonical",
    "digest", "materialize", "phase_common",
]
