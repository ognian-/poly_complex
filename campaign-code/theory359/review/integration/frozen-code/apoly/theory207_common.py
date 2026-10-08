#!/usr/bin/env python3
"""Deterministic shared machinery for Theory207."""
from __future__ import annotations

import hashlib
import json
import numbers
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 207
FIRST_WORK = 20193
LAST_WORK = 20384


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
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, default=json_default)


def digest(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def file_digest(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, sort_keys=True, indent=2,
                               ensure_ascii=True, default=json_default) + "\n")


def load(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    return json.loads(path.read_text())


def seal(value):
    value["digest"] = digest(value)
    return value


def valid_digest(value):
    candidate = dict(value)
    claimed = candidate.pop("digest", None)
    return claimed is not None and claimed == digest(candidate)


def finalize_panel(panel, checks):
    panel["checks"] = checks
    panel["check_count"] = len(checks)
    panel["passed"] = sum(bool(value) for value in checks.values())
    panel["failures"] = sum(not bool(value) for value in checks.values())
    return seal(panel)


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def serial_chain(chain):
    result = {}
    for key, value in sorted(chain.items()):
        if not value:
            continue
        numerator = value.numerator if hasattr(value, "numerator") else int(value)
        denominator = value.denominator if hasattr(value, "denominator") else 1
        result[str(key)] = int(numerator) if denominator == 1 else f"{numerator}/{denominator}"
    return result


COMPANION_ROLES = (
    ("", "", ""),
    ("-verification", " verification",
     " The exact, finite, formal, or source-scoped checker independently verifies the assertion."),
    ("-guard", " guard",
     " Carrier, coefficients, incidence, normalization, authority, and first information loss remain explicit."),
    ("-atlas", " atlas consequence",
     " The result receives a typed atlas address without automatic promotion."),
)


def topic_rows(start_work, topics):
    rows, work = [], start_work
    for slug, title, statement, detail in topics:
        for suffix, title_suffix, statement_suffix in COMPANION_ROLES:
            rows.append((work, slug + suffix, title + title_suffix,
                         statement + statement_suffix, detail))
            work += 1
    return rows


def evidence_name(slug):
    return f"Theory207-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, (work, slug, title, statement, detail) in enumerate(rows):
        claim = start_claim + offset
        document = f"theory207-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 207.{claim}.** {statement}\n\n{detail.rstrip()}\n\n"
            f"The scoped phase record is `{panel_path.name}` (digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n")
        write_json(ROOT / "evidence" / receipt, {
            "schema": "Theory207-claim-evidence-v1", "theory": THEORY,
            "phase": phase, "work": work, "claim": f"207.{claim}",
            "document": document, "panel": panel_path.name,
            "panel_digest": panel["digest"], "phase_checks": panel["checks"],
            "historical_work_replays": 0, "automatic_promotions": 0,
            "commit_policy": "semantic-phase-boundary",
        })
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 207.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: [{receipt}](evidence/{receipt}).\n\n"
            "> **Freeze evidence, not ontology.**\n")
