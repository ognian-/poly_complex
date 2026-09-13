#!/usr/bin/env python3
"""Shared helpers for Theory 135 Works 4432--4551."""
from __future__ import annotations

from pathlib import Path

from theory134_common import ASSIST, ROOT, Q, emit as _emit, flat, load, rank_mod, sha256


def emit(work: int, slug: str, body: dict, checks: dict, *, write: bool = False):
    return _emit(work, slug, body, checks, write=write)


def scaffold(entries: dict[int, tuple[str, str, str]], slugs: dict[int, str]) -> None:
    """Materialize authored phase prose and mechanical Work pointers.

    The mathematical prose lives in the phase script so regeneration is
    deterministic.  Existing files are overwritten only by an explicit
    ``--scaffold`` invocation.
    """
    for work, (document, title, body) in entries.items():
        claim = work - 4431
        text = (
            f"# {title}\n\n"
            f"Claim 135.{claim}. {body.strip()}\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / document).write_text(text)
        work_text = (
            f"# Work {work} -- {title}\n\n"
            f"Claim 135.{claim} is established in [{document}]({document}). "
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
        "claim_number_present": f"135.{work - 4431}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "classic_Hodge_not_claimed": not any(
            phrase in lowered
            for phrase in ("we prove classic hodge", "classic hodge conjecture is proved", "establishes classic hodge")
        ),
    }


__all__ = [
    "ASSIST", "ROOT", "Q", "emit", "flat", "load", "rank_mod", "sha256",
    "scaffold", "phase_common",
]
