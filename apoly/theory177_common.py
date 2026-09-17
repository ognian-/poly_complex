#!/usr/bin/env python3
"""Shared deterministic utilities for the Theory 177 campaign."""
from __future__ import annotations

import hashlib
import json
import re
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def json_default(value):
    if isinstance(value, Fraction):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, (set, frozenset, tuple)):
        return list(value)
    raise TypeError(type(value).__name__)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                      default=json_default)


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
                               default=json_default) + "\n")


def seal(value):
    value = json.loads(json.dumps(value, sort_keys=True, default=json_default))
    value["digest"] = digest(value)
    return value


def finalize_panel(panel, checks):
    panel["checks"] = checks
    panel["check_count"] = len(checks)
    panel["passed"] = sum(bool(value) for value in checks.values())
    panel["failures"] = sum(not bool(value) for value in checks.values())
    panel["digest"] = digest(panel)
    return panel


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    """Emit one scoped theorem note, evidence receipt, and Work note per row."""
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory177-{slug}.md"
        evidence_name = f"Theory177-{slug}-v1.json"
        (ROOT / document).write_text(
            f"# {title}\n\n**Claim 177.{claim}.** {statement}\n\n"
            + (f"{detail}\n\n" if detail else "")
            + f"The scoped machine-checkable phase record is `{panel_path.name}` "
              f"(digest `{panel['digest']}`).\n\n"
              "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory177-claim-evidence-v1", "theory": 177,
            "phase": phase, "work": work, "claim": f"177.{claim}",
            "document": document, "panel": panel_path.name,
            "panel_digest": panel["digest"], "phase_checks": panel.get("checks", {}),
            "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0, "automatic_promotions": 0,
        }
        write_json(ROOT / "evidence" / evidence_name, evidence)
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 177.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: "
            f"[{evidence_name}](evidence/{evidence_name}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


__all__ = [
    "ROOT", "canonical", "digest", "file_digest", "finalize_panel", "json_default",
    "safe", "seal", "write_claims", "write_json",
]
