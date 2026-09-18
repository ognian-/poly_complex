#!/usr/bin/env python3
"""Shared deterministic utilities for Theory 195."""
from __future__ import annotations

import hashlib
import json
import numbers
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 195
FIRST_WORK = 16489
LAST_WORK = 16768


def json_default(value):
    if isinstance(value, numbers.Integral):
        return int(value)
    if isinstance(value, numbers.Rational):
        numerator = value.numerator() if callable(value.numerator) else value.numerator
        denominator = value.denominator() if callable(value.denominator) else value.denominator
        numerator, denominator = int(numerator), int(denominator)
        return numerator if denominator == 1 else f"{numerator}/{denominator}"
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
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path, value):
    Path(path).write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True,
                                     default=json_default) + "\n")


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
    return f"Theory195-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory195-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 195.{claim}.** {statement}\n\n"
            + (f"{detail}\n\n" if detail else "")
            + f"The scoped machine-checkable phase record is `{panel_path.name}` "
              f"(digest `{panel['digest']}`).\n\n"
            + "> **Freeze evidence, not ontology.**\n"
        )
        write_json(ROOT / "evidence" / receipt, {
            "schema": "Theory195-claim-evidence-v1", "theory": THEORY, "phase": phase,
            "work": work, "claim": f"195.{claim}", "document": document,
            "panel": panel_path.name, "panel_digest": panel["digest"],
            "phase_checks": panel.get("checks", {}), "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0, "automatic_promotions": 0,
        })
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 195.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: [{receipt}](evidence/{receipt}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


def rank_mod(matrix, prime):
    a = [[int(value) % prime for value in row] for row in matrix]
    if not a:
        return 0
    rows, columns = len(a), len(a[0])
    rank = 0
    for column in range(columns):
        pivot = next((i for i in range(rank, rows) if a[i][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][column], -1, prime)
        a[rank] = [(value * inverse) % prime for value in a[rank]]
        for i in range(rows):
            if i != rank and a[i][column]:
                scale = a[i][column]
                a[i] = [(x - scale * y) % prime for x, y in zip(a[i], a[rank], strict=True)]
        rank += 1
    return rank


__all__ = ["ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "canonical", "digest",
           "evidence_name", "file_digest", "finalize_panel", "load", "rank_mod", "safe",
           "seal", "valid_digest", "write_claims", "write_json"]
