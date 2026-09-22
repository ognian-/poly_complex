#!/usr/bin/env python3
"""Deterministic shared machinery for Theory234."""
from __future__ import annotations

import hashlib
import json
import numbers
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 234
FIRST_WORK = 31777
LAST_WORK = 32416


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
    rows = [(str(item.relative_to(path)), hashlib.sha256(item.read_bytes()).hexdigest())
            for item in sorted(p for p in path.rglob("*") if p.is_file())]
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
    from fractions import Fraction
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    m, n, pivot = len(rows), len(rows[0]), 0
    for column in range(n):
        found = next((r for r in range(pivot, m) if rows[r][column]), None)
        if found is None:
            continue
        rows[pivot], rows[found] = rows[found], rows[pivot]
        value = rows[pivot][column]
        rows[pivot] = [entry / value for entry in rows[pivot]]
        for r in range(m):
            if r != pivot and rows[r][column]:
                value = rows[r][column]
                rows[r] = [left - value * right for left, right in zip(rows[r], rows[pivot])]
        pivot += 1
        if pivot == m:
            break
    return pivot


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", str(value).lower()).strip("-")


COMPANION_ROLES = (
    ("", "", ""),
    ("-verification", " verification", " Exact computation, formal proof, source reconstruction, or an independent checker tests the assertion."),
    ("-guard", " guard", " Types, coefficients, order direction, stochastic data, choices, residuals, receiver, provenance, and authority remain explicit."),
    ("-atlas", " atlas consequence", " The result receives an append-only typed address; search and literature readers cannot promote its authority."),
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
    return f"Theory234-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, (work, slug, title, statement, detail) in enumerate(rows):
        claim = start_claim + offset
        document = f"theory234-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 234.{claim}.** {statement}\n\n{detail.rstrip()}\n\n"
            f"Authority: see [{receipt}](evidence/{receipt}) and "
            f"[{Path(panel_path).name}]({Path(panel_path).name}).\n")
        evidence = seal({"schema": "Theory234-claim-receipt-v1", "theory": 234,
                         "claim": claim, "work": work, "phase": phase, "slug": slug,
                         "document": document, "panel": Path(panel_path).name,
                         "panel_digest": panel["digest"], "phase_checks": panel["checks"]})
        write_json(ROOT / "evidence" / receipt, evidence)
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work}\n\n- Theory: 234\n- Claim: 234.{claim}\n- Phase: {phase}\n"
            f"- Result: [{title}]({document})\n- Evidence: [{receipt}](evidence/{receipt})\n")
