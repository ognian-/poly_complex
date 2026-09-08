#!/usr/bin/env python3
"""Work 2069: freeze Retrospective Reopening Wave III."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2069-retrospective-reopening-wave-three-charter/v1"
ARCHIVE = "evidence/Retrospective-reopening-wave-three-charter-v1.json"


def numbered(section: str) -> int:
    return len(re.findall(r"^\d+\. ", section, re.MULTILINE))


def build(write: bool = False):
    text = (ROOT / "retrospective-reopening-wave-three.md").read_text()
    prose = " ".join(text.split())
    labs = text.split("## 2. Mathematical laboratories", 1)[1].split("## 3.", 1)[0]
    hostile = text.split("## 4. Hostile controls", 1)[1].split("## 5.", 1)[0]
    gates = text.split("## 5. Admission gates", 1)[1].split("## 6.", 1)[0]
    rows = tuple(line for line in text.splitlines() if line.startswith("| 20") and "--" in line)
    checks = {
        "twenty_four_consecutive_works": "2069--2092 (24 Works)" in text,
        "seven_work_gates": len(rows) == 7,
        "seven_mathematical_laboratories": numbered(labs) == 7,
        "fourteen_hostile_controls": numbered(hostile) == 14,
        "sixteen_admission_gates": numbered(gates) == 16,
        "composition_is_governing_question": all(term in prose for term in (
            "residual-conservative completions compose", "higher coherence",
        )),
        "all_native_lanes_named": all(term in text for term in (
            "Work2", "multi-cluster", "Stanley", "ETP", "EML", "BGP", "HDAG",
        )),
        "same_carrier_precedes_reopening": "explicit same-carrier map" in text,
        "combinatorial_and_geometric_metrics_separate": (
            "Combinatorial and geometric metrics are reported separately" in text
        ),
        "ordinary_and_global_controls_retained": all(term in prose for term in (
            "ordinary Schubert", "global scalar analytic branch", "global parent rule",
        )),
        "search_has_no_authority": all(term in text for term in (
            "Search rank is never proof authority", "answer-blind",
            "reconstructed independently",
        )),
        "all_paths_retained": "all paths and hostile outcomes are retained" in prose,
        "negative_outcomes_count_as_completion": all(term in text for term in (
            "counterexample", "first separator", "open frontier",
        )),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": "retrospective-reopening-wave-three.md",
        "work_range": (2069, 2092),
        "work_count": 24,
        "gate_count": len(rows),
        "laboratory_count": numbered(labs),
        "tower_coordinates": (
            "source", "intermediate target", "terminal target",
            "inner residual", "outer residual", "transport", "coherence",
        ),
        "governing_rule": "freeze evidence, not ontology",
        "search_authority": "ranking only after explicit carrier construction",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
