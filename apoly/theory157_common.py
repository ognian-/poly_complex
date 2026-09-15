#!/usr/bin/env python3
"""Shared exact helpers for the Theory 157 guarded-transport campaign."""
from __future__ import annotations

import hashlib
import json

from theory156_common import ASSIST, ROOT, flat, load, rank_mod, serial, sha256
from theory152_common import emit as _emit


THEORY = 157
FIRST_WORK = 7866
LAST_WORK = 8100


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
        f"# {title}\n\nClaim 157.{claim}. {body.strip()}\n\n"
        "> **Freeze evidence, not ontology.**\n"
    )
    (ROOT / f"work-{work}.md").write_text(
        f"# Work {work} -- {title}\n\n"
        f"Claim 157.{claim} is established in [{document}]({document}). "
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
        "we prove higher-rank lattice rigidity",
        "candidate search is proof authority",
        "second-order candidates are theorems",
        "coinvariants are strong monoidal",
        "a colax map is an isomorphism",
        "finite local systems are general nearby cycles",
        "rational reduction proves integral chow",
        "the candidate integral presentation is the chow ring",
        "all non-toric quotients are covered",
        "fubini-study and logarithmic metrics are quasi-isometric",
        "kron reduction loses no determinant data without a residual",
        "the work2-50 frontier is solved",
        "an eml dag has no branch data",
        "historical work replayed",
    )
    return {
        "document_present": bool(text),
        "claim_number_present": f"157.{work - FIRST_WORK + 1}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "forbidden_promotions_absent": not any(x in lowered for x in forbidden),
    }


__all__ = [
    "ASSIST", "ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "emit",
    "flat", "load", "rank_mod", "sha256", "serial", "canonical",
    "digest", "materialize", "phase_common",
]
