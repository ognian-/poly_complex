#!/usr/bin/env python3
"""Shared deterministic utilities for the Theory 190 campaign."""
from __future__ import annotations

import hashlib
import json
import math
import re
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 190
FIRST_WORK = 14889
LAST_WORK = 15208


def json_default(value):
    if isinstance(value, Fraction):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, (set, frozenset, tuple)):
        return list(value)
    raise TypeError(type(value).__name__)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True, default=json_default)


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
    Path(path).write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True, default=json_default) + "\n")


def finalize_panel(panel, checks):
    panel["checks"] = checks
    panel["check_count"] = len(checks)
    panel["passed"] = sum(bool(value) for value in checks.values())
    panel["failures"] = sum(not bool(value) for value in checks.values())
    panel["digest"] = digest(panel)
    return panel


def evidence_name(slug):
    return f"Theory190-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory190-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 190.{claim}.** {statement}\n\n"
            + (f"{detail}\n\n" if detail else "")
            + f"The scoped machine-checkable phase record is `{panel_path.name}` (digest `{panel['digest']}`).\n\n"
            + "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory190-claim-evidence-v1", "theory": THEORY, "phase": phase,
            "work": work, "claim": f"190.{claim}", "document": document,
            "panel": panel_path.name, "panel_digest": panel["digest"],
            "phase_checks": panel.get("checks", {}), "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0, "automatic_promotions": 0,
        }
        write_json(ROOT / "evidence" / receipt, evidence)
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 190.{claim} is established in [{document}]({document}).\n"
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


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            exponent = 0
            while n % d == 0:
                n //= d
                exponent += 1
            factors.append((d, exponent))
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append((n, 1))
    return factors


def least_prime_divisor(n):
    return None if n < 2 else prime_factors(n)[0][0]


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def determinant(matrix):
    if not matrix:
        return 1
    a = [[Fraction(x) for x in row] for row in matrix]
    sign = 1
    det = Fraction(1)
    for col in range(len(a)):
        pivot = next((r for r in range(col, len(a)) if a[r][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            sign *= -1
        pivot_value = a[col][col]
        det *= pivot_value
        for j in range(col, len(a)):
            a[col][j] /= pivot_value
        for r in range(col + 1, len(a)):
            scale = a[r][col]
            for j in range(col, len(a)):
                a[r][j] -= scale * a[col][j]
    return sign * det


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


__all__ = [
    "ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "canonical", "determinant", "digest",
    "file_digest", "finalize_panel", "is_prime", "least_prime_divisor", "load", "matmul",
    "prime_factors", "safe", "seal", "valid_digest", "write_claims", "write_json",
]
