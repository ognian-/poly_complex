#!/usr/bin/env python3
"""Shared deterministic utilities for the Theory 179 campaign."""
from __future__ import annotations

import hashlib
import json
import re
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 179
FIRST_WORK = 11985
LAST_WORK = 12272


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


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def evidence_name(slug):
    return f"Theory179-{slug}-v1.json"


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    """Emit one theorem note, evidence receipt, and Work note per claim."""
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory179-{slug}.md"
        receipt = evidence_name(slug)
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 179.{claim}.** {statement}\n\n"
            + (f"{detail}\n\n" if detail else "")
            + f"The scoped machine-checkable phase record is `{panel_path.name}` "
              f"(digest `{panel['digest']}`).\n\n"
              "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory179-claim-evidence-v1",
            "theory": THEORY,
            "phase": phase,
            "work": work,
            "claim": f"179.{claim}",
            "document": document,
            "panel": panel_path.name,
            "panel_digest": panel["digest"],
            "phase_checks": panel.get("checks", {}),
            "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0,
            "automatic_promotions": 0,
        }
        write_json(ROOT / "evidence" / receipt, evidence)
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 179.{claim} is established in [{document}]({document}).\n"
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


__all__ = [
    "ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "canonical", "digest",
    "evidence_name", "file_digest", "finalize_panel", "json_default", "load",
    "safe", "valid_digest", "write_claims", "write_json",
]
