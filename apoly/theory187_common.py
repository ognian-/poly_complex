#!/usr/bin/env python3
"""Shared deterministic utilities for the Theory 187 campaign."""
from __future__ import annotations

import hashlib
import json
import re
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 187
FIRST_WORK = 14065
LAST_WORK = 14320


def json_default(value):
    if isinstance(value, Fraction):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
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
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path, value):
    Path(path).write_text(json.dumps(value, sort_keys=True, indent=2,
                                    ensure_ascii=True, default=json_default) + "\n")


def finalize_panel(panel, checks):
    panel["checks"] = checks
    panel["check_count"] = len(checks)
    panel["passed"] = sum(bool(value) for value in checks.values())
    panel["failures"] = sum(not bool(value) for value in checks.values())
    panel["digest"] = digest(panel)
    return panel


def evidence_name(slug):
    return f"Theory187-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory187-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 187.{claim}.** {statement}\n\n"
            + (f"{detail}\n\n" if detail else "")
            + f"The scoped machine-checkable phase record is `{panel_path.name}` "
              f"(digest `{panel['digest']}`).\n\n"
            + "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory187-claim-evidence-v1", "theory": THEORY,
            "phase": phase, "work": work, "claim": f"187.{claim}",
            "document": document, "panel": panel_path.name,
            "panel_digest": panel["digest"], "phase_checks": panel.get("checks", {}),
            "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0, "automatic_promotions": 0,
        }
        write_json(ROOT / "evidence" / receipt, evidence)
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 187.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: [{receipt}](evidence/{receipt}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


def seal(value):
    value["digest"] = digest(value)
    return value


def load(name):
    return json.loads((ROOT / name).read_text())


def valid_digest(value):
    copy = dict(value)
    claimed = copy.pop("digest", None)
    return claimed is not None and claimed == digest(copy)


def rank(matrix):
    if not matrix:
        return 0
    a = [[Fraction(value) for value in row] for row in matrix]
    pivot_row = 0
    for column in range(len(a[0])):
        pivot = next((row for row in range(pivot_row, len(a)) if a[row][column]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][column]
        a[pivot_row] = [value / scale for value in a[pivot_row]]
        for row in range(len(a)):
            if row != pivot_row and a[row][column]:
                scale = a[row][column]
                a[row] = [x - scale * y for x, y in zip(a[row], a[pivot_row], strict=True)]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def nullity(matrix):
    return (len(matrix[0]) if matrix else 0) - rank(matrix)


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


__all__ = ["ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "canonical", "digest",
           "evidence_name", "file_digest", "finalize_panel", "load", "matmul",
           "nullity", "rank", "safe", "seal", "transpose", "valid_digest",
           "write_claims", "write_json"]
