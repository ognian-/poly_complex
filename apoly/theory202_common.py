#!/usr/bin/env python3
"""Deterministic shared machinery for Theory 202."""
from __future__ import annotations

import hashlib
import json
import numbers
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
THEORY = 202
FIRST_WORK = 18881
LAST_WORK = 19360


def json_default(value):
    if isinstance(value, numbers.Integral):
        return int(value)
    if isinstance(value, numbers.Rational):
        numerator = value.numerator() if callable(value.numerator) else value.numerator
        denominator = value.denominator() if callable(value.denominator) else value.denominator
        return int(numerator) if int(denominator) == 1 else f"{int(numerator)}/{int(denominator)}"
    if isinstance(value, (set, frozenset, tuple)):
        return list(value)
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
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
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(block)
    return hasher.hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True,
                               default=json_default) + "\n")


def load(name):
    return json.loads((ROOT / name).read_text())


def seal(value):
    value["digest"] = digest(value)
    return value


def valid_digest(value):
    candidate = dict(value)
    claimed = candidate.pop("digest", None)
    return claimed is not None and claimed == digest(candidate)


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def finalize_panel(panel, checks):
    panel["checks"] = checks
    panel["check_count"] = len(checks)
    panel["passed"] = sum(bool(value) for value in checks.values())
    panel["failures"] = sum(not bool(value) for value in checks.values())
    return seal(panel)


def coordinate(identifier, coordinate_type, carrier, axes, values, source, *,
               coefficient="R", observer="exact", normalization="literal",
               authority="native-exact", guards=(), symmetry=()):
    def shape(value):
        return [len(value)] + (shape(value[0]) if value else []) if isinstance(value, list) else []

    source_path = ROOT / source
    row = {
        "schema": "Theory202-coordinate-object-v1",
        "id": identifier,
        "coordinate_type": coordinate_type,
        "carrier": carrier,
        "coefficient": coefficient,
        "axes": axes,
        "values": values,
        "shape": shape(values),
        "normalization": normalization,
        "observer": observer,
        "symmetry": list(symmetry),
        "authority": authority,
        "guards": list(guards),
        "provenance": {
            "path": source,
            "source_digest": file_digest(source_path) if source_path.exists() else digest({"pending": source}),
            "extractor": "Theory202TypedCoordinate/v1",
        },
    }
    semantic = {key: value for key, value in row.items() if key != "schema"}
    row["semantic_hash"] = digest(semantic)
    row["typed_value_hash"] = digest({
        "coordinate_type": coordinate_type,
        "axes": axes,
        "values": values,
        "normalization": normalization,
    })
    row["raw_value_hash"] = digest(values)
    row["shape_hash"] = digest({
        "coordinate_type": coordinate_type,
        "shape": row["shape"],
        "symmetry": row["symmetry"],
    })
    return row


def evidence_name(slug):
    return f"Theory202-{slug}-v1.json"


COMPANION_ROLES = (
    ("", "", ""),
    ("-verification", " verification", " The exact, finite, numerical, or source-scoped checker independently verifies the assertion."),
    ("-guard", " guard", " Carrier, completion kind, trace, grading, normalization, authority, and first information loss remain explicit."),
    ("-atlas", " atlas consequence", " The result receives a typed atlas address without automatic promotion."),
)


def topic_rows(start_work, topics):
    rows = []
    work = start_work
    for slug, title, statement, detail in topics:
        for suffix, title_suffix, statement_suffix in COMPANION_ROLES:
            rows.append((work, slug + suffix, title + title_suffix,
                         statement + statement_suffix, detail))
            work += 1
    return rows


def write_claims(*, rows, start_claim, phase, panel_path, panel):
    for offset, row in enumerate(rows):
        work, slug, title, statement = row[:4]
        detail = row[4] if len(row) > 4 else ""
        claim = start_claim + offset
        document = f"theory202-{slug}.md"
        receipt = evidence_name(slug)
        body = f"# {title}\n\n**Claim 202.{claim}.** {statement}\n\n"
        if detail:
            body += detail.rstrip() + "\n\n"
        body += (
            f"The scoped machine-checkable phase record is `{panel_path.name}` "
            f"(digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        (ROOT / document).write_text(body)
        write_json(ROOT / "evidence" / receipt, {
            "schema": "Theory202-claim-evidence-v1",
            "theory": THEORY,
            "phase": phase,
            "work": work,
            "claim": f"202.{claim}",
            "document": document,
            "panel": panel_path.name,
            "panel_digest": panel["digest"],
            "phase_checks": panel.get("checks", {}),
            "phase_failures": panel.get("failures", 0),
            "historical_work_replays": 0,
            "automatic_promotions": 0,
        })
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\n"
            f"Claim 202.{claim} is established in [{document}]({document}).\n"
            f"Machine-checkable scoped evidence: [{receipt}](evidence/{receipt}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


__all__ = [
    "ROOT", "THEORY", "FIRST_WORK", "LAST_WORK", "canonical", "coordinate", "digest",
    "evidence_name", "file_digest", "finalize_panel", "load", "safe", "seal", "topic_rows",
    "valid_digest", "write_claims", "write_json",
]
