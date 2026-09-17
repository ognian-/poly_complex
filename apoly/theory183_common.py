#!/usr/bin/env python3
"""Shared deterministic utilities for the Theory 183 campaign."""
from __future__ import annotations

import hashlib
import json
import re
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 183
FIRST_WORK = 13041
LAST_WORK = 13296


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
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, sort_keys=True, indent=2,
                               ensure_ascii=True, default=json_default) + "\n")


def finalize_panel(panel, checks):
    panel["checks"] = checks
    panel["check_count"] = len(checks)
    panel["passed"] = sum(bool(value) for value in checks.values())
    panel["failures"] = sum(not bool(value) for value in checks.values())
    panel["digest"] = digest(panel)
    return panel


def evidence_name(slug):
    return f"Theory183-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory183-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 183.{claim}.** {statement}\n\n"
            + (f"{detail}\n\n" if detail else "")
            + f"The scoped machine-checkable phase record is `{panel_path.name}` "
              f"(digest `{panel['digest']}`).\n\n"
            + "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory183-claim-evidence-v1", "theory": THEORY,
            "phase": phase, "work": work, "claim": f"183.{claim}",
            "document": document, "panel": panel_path.name,
            "panel_digest": panel["digest"],
            "phase_checks": panel.get("checks", {}),
            "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0, "automatic_promotions": 0,
        }
        write_json(ROOT / "evidence" / receipt, evidence)
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 183.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: "
            f"[{receipt}](evidence/{receipt}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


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
        pivot = next((row for row in range(pivot_row, len(a))
                      if a[row][column]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][column]
        a[pivot_row] = [value / scale for value in a[pivot_row]]
        for row in range(len(a)):
            if row != pivot_row and a[row][column]:
                scale = a[row][column]
                a[row] = [x - scale * y
                          for x, y in zip(a[row], a[pivot_row], strict=True)]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def madd(*matrices):
    return [[sum(matrix[i][j] for matrix in matrices)
             for j in range(len(matrices[0][0]))]
            for i in range(len(matrices[0]))]


def mscale(matrix, scalar):
    return [[scalar * value for value in row] for row in matrix]


def transpose(matrix):
    return [list(row) for row in zip(*matrix, strict=True)]


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def block_matrix(top_left, top_right, bottom_left, bottom_right):
    top = [list(a) + list(b) for a, b in zip(top_left, top_right, strict=True)]
    bottom = [list(a) + list(b) for a, b in zip(bottom_left, bottom_right, strict=True)]
    return top + bottom


def zero(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


__all__ = [
    "ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "block_matrix", "canonical",
    "digest", "evidence_name", "file_digest", "finalize_panel", "identity",
    "json_default", "load", "madd", "matmul", "mscale", "rank", "safe",
    "transpose", "valid_digest", "write_claims", "write_json", "zero",
]
