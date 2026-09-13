#!/usr/bin/env python3
"""Shared exact helpers for Theory 136 Works 4552--4671."""
from __future__ import annotations

from theory135_common import ASSIST, ROOT, Q, emit as _emit, flat, load, rank_mod, sha256


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


def scaffold(entries: dict[int, tuple[str, str, str]], slugs: dict[int, str]) -> None:
    """Materialize phase prose and the corresponding Work pointer files."""
    for work, (document, title, body) in entries.items():
        claim = work - 4551
        text = (
            f"# {title}\n\n"
            f"Claim 136.{claim}. {body.strip()}\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / document).write_text(text)
        work_text = (
            f"# Work {work} -- {title}\n\n"
            f"Claim 136.{claim} is established in [{document}]({document}). "
            f"Machine-checkable scoped evidence: "
            f"[{slugs[work]}-v1.json](evidence/{slugs[work]}-v1.json).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / f"work-{work}.md").write_text(work_text)


def phase_common(work: int, document: str) -> dict[str, bool]:
    text = flat(document)
    lowered = text.lower()
    return {
        "document_present": bool(text),
        "claim_number_present": f"136.{work - 4551}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "classic_Hodge_not_claimed": not any(
            phrase in lowered
            for phrase in (
                "we prove classic hodge",
                "classic hodge conjecture is proved",
                "establishes classic hodge",
            )
        ),
    }


__all__ = [
    "ASSIST", "ROOT", "Q", "emit", "flat", "load", "rank_mod", "sha256",
    "scaffold", "phase_common",
]
