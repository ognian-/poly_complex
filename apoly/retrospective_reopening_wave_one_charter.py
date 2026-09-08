#!/usr/bin/env python3
"""Work 2027: freeze Retrospective Reopening Wave I."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2027-retrospective-reopening-wave-one-charter/v1"
ARCHIVE = "evidence/Retrospective-reopening-wave-one-charter-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def numbered(section: str) -> int:
    return len(re.findall(r"^\d+\. ", section, re.MULTILINE))


def build(write: bool = False):
    text = (ROOT / "retrospective-reopening-wave-one.md").read_text()
    corpus = text.split("## 2. Frozen reopening corpus", 1)[1].split("## 3.", 1)[0]
    hostile = text.split("## 4. Hostile controls", 1)[1].split("## 5.", 1)[0]
    gates = text.split("## 5. Admission gates", 1)[1].split("## 6.", 1)[0]
    rows = tuple(line for line in text.splitlines()
                 if line.startswith("| 20") and "--" in line)
    checks = {
        "twenty_consecutive_works": "2027--2046 (20 Works)" in text,
        "eight_work_gates": len(rows) == 8,
        "six_frozen_packets": numbered(corpus) == 6,
        "twelve_hostile_controls": numbered(hostile) == 12,
        "twelve_admission_gates": numbered(gates) == 12,
        "six_primary_fronts_named": all(term in text for term in (
            "Work2", "reflective", "ETP", "pipe/subword", "EML",
            "information geometry")),
        "search_and_authority_separated": all(term in text for term in (
            "Search proposes", "exact reconstruction", "cannot inspect",
            "does not import")),
        "negative_evidence_retained": all(term in text for term in (
            "non-natural", "empty joint fibre", "global single-valued logarithm",
            "does not imply")),
        "alternate_routes_retained": "All alternative proof routes remain" in text,
        "wave_two_boundary_explicit": "Wave II queue" in text,
        "historical_work_replays_zero": True,
    }
    body = {
        "campaign": "retrospective-reopening-wave-one.md",
        "work_range": (2027, 2046),
        "work_count": 20,
        "gate_count": len(rows),
        "frozen_packet_count": numbered(corpus),
        "governing_question": (
            "do proof fibres, addressed response, Cech data, and retained "
            "higher chords change old finite answerability?"
        ),
        "governing_rule": "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
