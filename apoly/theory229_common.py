#!/usr/bin/env python3
"""Deterministic shared machinery for Theory229."""
from __future__ import annotations

import hashlib
import json
import numbers
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 229
FIRST_WORK = 28577
LAST_WORK = 29216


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


def tree_digest(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    rows = []
    for item in sorted(p for p in path.rglob("*") if p.is_file()):
        rows.append((str(item.relative_to(path)), hashlib.sha256(item.read_bytes()).hexdigest()))
    return digest(rows), len(rows)


def load(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    return json.loads(path.read_text())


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


def rank_q(matrix):
    """Exact row rank of a small rational matrix."""
    from fractions import Fraction
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    row_count, column_count = len(rows), len(rows[0])
    pivot_row = 0
    for column in range(column_count):
        pivot = next((row for row in range(pivot_row, row_count)
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        value = rows[pivot_row][column]
        rows[pivot_row] = [entry / value for entry in rows[pivot_row]]
        for row in range(row_count):
            if row != pivot_row and rows[row][column]:
                value = rows[row][column]
                rows[row] = [left - value * right
                             for left, right in zip(rows[row], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == row_count:
            break
    return pivot_row


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", str(value).lower()).strip("-")


COMPANION_ROLES = (
    ("", "", ""),
    ("-verification", " verification",
     " Exact computation, formal proof, source reconstruction, or an independent checker tests the assertion."),
    ("-guard", " guard",
     " Types, coefficients, parity, choices, hypotheses, residuals, receiver, provenance, and authority remain explicit."),
    ("-atlas", " atlas consequence",
     " The result receives an append-only typed address; search and literature readers cannot promote its authority."),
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
    return f"Theory229-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, (work, slug, title, statement, detail) in enumerate(rows):
        claim = start_claim + offset
        document = f"theory229-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 229.{claim}.** {statement}\n\n{detail.rstrip()}\n\n"
            f"Authority: see [{receipt}](evidence/{receipt}) and "
            f"[{Path(panel_path).name}]({Path(panel_path).name}).\n")
        evidence = seal({
            "schema": "Theory229-claim-receipt-v1", "theory": 229,
            "claim": claim, "work": work, "phase": phase, "slug": slug,
            "document": document, "panel": Path(panel_path).name,
            "panel_digest": panel["digest"], "phase_checks": panel["checks"],
        })
        write_json(ROOT / "evidence" / receipt, evidence)
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work}\n\n- Theory: 229\n- Claim: 229.{claim}\n- Phase: {phase}\n"
            f"- Result: [{title}]({document})\n- Evidence: [{receipt}](evidence/{receipt})\n")
