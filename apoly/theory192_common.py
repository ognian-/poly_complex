#!/usr/bin/env python3
"""Shared deterministic utilities for Theory 192."""
from __future__ import annotations

import hashlib
import json
import math
import re
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 192
FIRST_WORK = 15529
LAST_WORK = 15848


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


def seal(value):
    value["digest"] = digest(value)
    return value


def finalize_panel(panel, checks):
    panel["checks"] = checks
    panel["check_count"] = len(checks)
    panel["passed"] = sum(bool(value) for value in checks.values())
    panel["failures"] = sum(not bool(value) for value in checks.values())
    panel["digest"] = digest(panel)
    return panel


def load(name):
    return json.loads((ROOT / name).read_text())


def valid_digest(value):
    copy = dict(value)
    claimed = copy.pop("digest", None)
    return claimed is not None and claimed == digest(copy)


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def evidence_name(slug):
    return f"Theory192-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    """Emit one address-stable theorem document, receipt, and Work document per row."""
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory192-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 192.{claim}.** {statement}\n\n"
            + (f"{detail}\n\n" if detail else "")
            + f"The scoped machine-checkable phase record is `{panel_path.name}` (digest `{panel['digest']}`).\n\n"
            + "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory192-claim-evidence-v1", "theory": THEORY, "phase": phase,
            "work": work, "claim": f"192.{claim}", "document": document,
            "panel": panel_path.name, "panel_digest": panel["digest"],
            "phase_checks": panel.get("checks", {}), "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0, "automatic_promotions": 0,
        }
        write_json(ROOT / "evidence" / receipt, evidence)
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 192.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: [{receipt}](evidence/{receipt}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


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
    rows = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            rows.append((d, e))
        d += 1 if d == 2 else 2
    if n > 1:
        rows.append((n, 1))
    return rows


def rank_mod(matrix, p):
    """Exact row rank over F_p."""
    a = [[int(x) % p for x in row] for row in matrix]
    if not a:
        return 0
    rows, cols = len(a), len(a[0])
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for i in range(rows):
            if i != rank and a[i][col]:
                scale = a[i][col]
                a[i] = [(x - scale * y) % p for x, y in zip(a[i], a[rank], strict=True)]
        rank += 1
        if rank == rows:
            break
    return rank


def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    rows, cols = len(a), len(a[0])
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        value = a[rank][col]
        a[rank] = [x / value for x in a[rank]]
        for i in range(rows):
            if i != rank and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[rank], strict=True)]
        rank += 1
    return rank


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


__all__ = [
    "ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "canonical", "digest", "evidence_name",
    "file_digest", "finalize_panel", "is_prime", "load", "matmul", "prime_factors", "rank_mod",
    "rank_q", "safe", "seal", "valid_digest", "write_claims", "write_json",
]
