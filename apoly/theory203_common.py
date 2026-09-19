#!/usr/bin/env python3
"""Deterministic shared machinery for Theory 203."""
from __future__ import annotations

import hashlib
import json
import numbers
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 203
FIRST_WORK = 19361
LAST_WORK = 19616


def json_default(value):
    if isinstance(value, numbers.Integral):
        return int(value)
    if isinstance(value, numbers.Rational):
        numerator = value.numerator() if callable(value.numerator) else value.numerator
        denominator = value.denominator() if callable(value.denominator) else value.denominator
        return int(numerator) if int(denominator) == 1 else f"{int(numerator)}/{int(denominator)}"
    if isinstance(value, (set, frozenset, tuple)):
        return list(value)
    raise TypeError(type(value).__name__)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                      default=json_default)


def digest(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def file_digest(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(block)
    return hasher.hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True,
                               default=json_default) + "\n")


def load(name):
    return json.loads((ROOT / name).read_text())


def seal(value):
    value["digest"] = digest(value)
    return value


def valid_digest(value):
    candidate = dict(value)
    claimed = candidate.pop("digest", None)
    return claimed is not None and claimed == digest(candidate)


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def finalize_panel(panel, checks):
    panel["checks"] = checks
    panel["check_count"] = len(checks)
    panel["passed"] = sum(bool(value) for value in checks.values())
    panel["failures"] = sum(not bool(value) for value in checks.values())
    return seal(panel)


COMPANION_ROLES = (
    ("", "", ""),
    ("-verification", " verification",
     " The phase panel records this claim's authority and scope boundary; this receipt does not by itself promote the semantic assertion."),
    ("-guard", " guard",
     " Assumptions, coefficient system, authority, axiom boundary, and first information loss remain explicit."),
    ("-atlas", " atlas consequence",
     " The result receives a typed formal-kernel atlas address without retroactive authority promotion."),
)


def topic_rows(start_work, topics):
    rows = []
    work = start_work
    for slug, title, statement, detail in topics:
        for suffix, title_suffix, statement_suffix in COMPANION_ROLES:
            rows.append((work, slug + suffix, title + title_suffix,
                         statement + statement_suffix, detail))
            work += 1
    return rows


def evidence_name(slug):
    return f"Theory203-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory203-{slug}.md"
        receipt = evidence_name(slug)
        body = f"# {title}\n\n**Claim 203.{claim}.** {statement}\n\n"
        if detail:
            body += detail.rstrip() + "\n\n"
        body += (
            f"The scoped phase record is `{panel_path.name}` "
            f"(digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / document).write_text(body)
        write_json(ROOT / "evidence" / receipt, {
            "schema": "Theory203-claim-evidence-v1",
            "theory": THEORY,
            "phase": phase,
            "work": work,
            "claim": f"203.{claim}",
            "document": document,
            "panel": panel_path.name,
            "panel_digest": panel["digest"],
            "phase_checks": panel.get("checks", {}),
            "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0,
            "automatic_promotions": 0,
            "commit_policy": "semantic-phase-boundary",
        })
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 203.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: [{receipt}](evidence/{receipt}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


__all__ = [
    "ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "canonical", "digest",
    "evidence_name", "file_digest", "finalize_panel", "load", "safe", "seal",
    "topic_rows", "valid_digest", "write_claims", "write_json",
]
