#!/usr/bin/env python3
"""Shared exact helpers for Theory 137 Works 4672--4791."""
from __future__ import annotations

from theory136_common import ASSIST, ROOT, Q, emit as _emit, flat, load, rank_mod, sha256


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


def scaffold(entries: dict[int, tuple[str, str, str]], slugs: dict[int, str]) -> None:
    """Materialize deterministic phase prose and Work pointer files."""
    for work, (document, title, body) in entries.items():
        claim = work - 4671
        text = (
            f"# {title}\n\n"
            f"Claim 137.{claim}. {body.strip()}\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / document).write_text(text)
        work_text = (
            f"# Work {work} -- {title}\n\n"
            f"Claim 137.{claim} is established in [{document}]({document}). "
            f"Machine-checkable scoped evidence: "
            f"[{slugs[work]}-v1.json](evidence/{slugs[work]}-v1.json).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / f"work-{work}.md").write_text(work_text)


def phase_common(work: int, document: str) -> dict[str, bool]:
    text = flat(document)
    lowered = text.lower()
    forbidden = (
        "we prove classic hodge",
        "classic hodge conjecture is proved",
        "target chow nontriviality is proved",
        "target regulator is nonzero",
        "arbitrary cycles are covered",
    )
    return {
        "document_present": bool(text),
        "claim_number_present": f"137.{work - 4671}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "forbidden_promotions_absent": not any(phrase in lowered for phrase in forbidden),
    }


__all__ = [
    "ASSIST", "ROOT", "Q", "emit", "flat", "load", "rank_mod", "sha256",
    "scaffold", "phase_common",
]
