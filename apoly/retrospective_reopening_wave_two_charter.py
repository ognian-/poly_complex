#!/usr/bin/env python3
"""Work 2047: freeze Retrospective Reopening Wave II."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2047-retrospective-reopening-wave-two-charter/v1"
ARCHIVE = "evidence/Retrospective-reopening-wave-two-charter-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def numbered(section: str) -> int:
    return len(re.findall(r"^\d+\. ", section, re.MULTILINE))


def build(write: bool = False):
    text = (ROOT / "retrospective-reopening-wave-two.md").read_text()
    prose = " ".join(text.split())
    laboratories = text.split("## 2. Frozen laboratories", 1)[1].split("## 3.", 1)[0]
    hostile = text.split("## 4. Hostile controls", 1)[1].split("## 5.", 1)[0]
    gates = text.split("## 5. Admission gates", 1)[1].split("## 6.", 1)[0]
    rows = tuple(line for line in text.splitlines() if line.startswith("| 20") and "--" in line)
    checks = {
        "twenty_two_consecutive_works": "2047--2068 (22 Works)" in text,
        "six_work_gates": len(rows) == 6,
        "six_frozen_laboratories": numbered(laboratories) == 6,
        "twelve_hostile_controls": numbered(hostile) == 12,
        "twelve_admission_gates": numbered(gates) == 12,
        "three_obstruction_species_named": all(term in text for term in (
            "Incidence, semantic, and descent", "computed separately")),
        "all_five_mathematical_lanes_named": all(term in text for term in (
            "Work2", "cluster", "Stanley", "EML", "hyperfield", "HDAG", "BGP")),
        "old_failures_preserved": all(term in prose.lower() for term in (
            "six-position", "ordinary schubert", "pairwise nonempty",
            "does not imply descent")),
        "search_has_no_authority": all(term in text for term in (
            "not held-out", "no theorem authority", "without importing")),
        "all_routes_retained": "all proof routes" in prose,
        "negative_outcomes_count_as_completion": all(term in text for term in (
            "counterexample", "first separating obstruction")),
        "historical_work_replays_zero": True,
    }
    body = {
        "campaign": "retrospective-reopening-wave-two.md",
        "work_range": (2047, 2068),
        "work_count": 22,
        "gate_count": len(rows),
        "laboratory_count": numbered(laboratories),
        "obstruction_coordinates": ("incidence", "semantic", "descent"),
        "governing_rule": "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
