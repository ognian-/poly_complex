#!/usr/bin/env python3
"""Shared canonical-output utilities for Theory 175."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def json_default(value):
    if isinstance(value, Fraction):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, (set, frozenset, tuple)):
        return list(value)
    raise TypeError(type(value).__name__)


def canonical(value) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True, default=json_default)


def digest(value) -> str:
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def file_digest(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path: Path, value) -> None:
    path.write_text(json.dumps(value, sort_keys=True, indent=2, default=json_default) + "\n")


def finalize_panel(panel: dict, checks: dict) -> dict:
    panel["checks"] = checks
    panel["check_count"] = len(checks)
    panel["passed"] = sum(bool(value) for value in checks.values())
    panel["failures"] = sum(not bool(value) for value in checks.values())
    panel["digest"] = digest(panel)
    return panel


def write_claims(*, rows, start_claim: int, phase: str, panel_path: Path, panel: dict) -> None:
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory175-{slug}.md"
        evidence_name = f"Theory175-{slug}-v1.json"
        body = (
            f"# {title}\n\n"
            f"**Claim 175.{claim}.** {statement}\n\n"
            + (f"{detail}\n\n" if detail else "")
            + f"The scoped machine-checkable phase record is `{panel_path.name}` "
              f"(digest `{panel['digest']}`).\n\n"
              "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / document).write_text(body)
        evidence = {
            "schema": "Theory175-claim-evidence-v1",
            "theory": 175,
            "phase": phase,
            "work": work,
            "claim": f"175.{claim}",
            "document": document,
            "panel": panel_path.name,
            "panel_digest": panel["digest"],
            "phase_checks": panel.get("checks", {}),
            "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0,
            "automatic_promotions": 0,
        }
        write_json(ROOT / "evidence" / evidence_name, evidence)
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 175.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: [{evidence_name}](evidence/{evidence_name}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


__all__ = [
    "ROOT", "canonical", "digest", "file_digest", "finalize_panel",
    "json_default", "write_claims", "write_json",
]
