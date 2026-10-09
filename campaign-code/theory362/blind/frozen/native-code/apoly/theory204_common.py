#!/usr/bin/env python3
"""Deterministic shared machinery for Theory 204."""
from __future__ import annotations

import hashlib
import json
import numbers
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEORY = 204
FIRST_WORK = 19617
LAST_WORK = 19808


def json_default(value):
    if isinstance(value, numbers.Integral):
        return int(value)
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


COMPANION_ROLES = (
    ("", "", ""),
    ("-verification", " verification",
     " The phase panel records its exact authority and scope."),
    ("-guard", " guard",
     " Carrier, coefficients, hypotheses, and first information loss remain explicit."),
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
    return f"Theory204-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, row in enumerate(rows):
        work, slug, title, statement, detail = row
        claim = start_claim + offset
        document = f"theory204-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 204.{claim}.** {statement}\n\n{detail.rstrip()}\n\n"
            f"The scoped phase record is `{panel_path.name}` (digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n")
        write_json(ROOT / "evidence" / receipt, {
            "schema": "Theory204-claim-evidence-v1", "theory": THEORY,
            "phase": phase, "work": work, "claim": f"204.{claim}",
            "document": document, "panel": panel_path.name,
            "panel_digest": panel["digest"], "phase_checks": panel["checks"],
            "historical_work_replays": 0, "automatic_promotions": 0,
            "commit_policy": "semantic-phase-boundary",
        })
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 204.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: [{receipt}](evidence/{receipt}).\n\n"
            "> **Freeze evidence, not ontology.**\n")


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")

