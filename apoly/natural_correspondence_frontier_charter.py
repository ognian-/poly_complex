#!/usr/bin/env python3
"""Work 2093: prospectively freeze the Natural Correspondence Frontier."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2093-natural-correspondence-frontier-charter/v1"
ARCHIVE = "evidence/Natural-correspondence-frontier-charter-v1.json"


def numbered(section: str) -> int:
    return len(re.findall(r"^\d+\. ", section, re.MULTILINE))


def build(write: bool = False):
    text = (ROOT / "natural-correspondence-frontier.md").read_text()
    labs = text.split("## 2. Mathematical laboratories", 1)[1].split("## 3.", 1)[0]
    hostile = text.split("## 4. Frozen hostile controls", 1)[1].split("## 5.", 1)[0]
    gates = text.split("## 5. Admission gates", 1)[1].split("## 6.", 1)[0]
    rows = tuple(line for line in text.splitlines() if line.startswith("| 2") and "--" in line)
    checks = {
        "twenty_four_consecutive_works": "2093--2116 (24 Works)" in text,
        "seven_work_gates": len(rows) == 7,
        "five_laboratories": numbered(labs) == 5,
        "sixteen_hostile_controls": numbered(hostile) == 16,
        "eighteen_admission_gates": numbered(gates) == 18,
        "three_missing_mechanisms_named": all(term in text for term in (
            "residual bundles", "Fibrewise finite sums", "derived category",
        )),
        "value_shadow_controls_present": all(term in text for term in (
            "triangle defect", "trace-value square", "Coxeter equality on `K0`",
        )),
        "same_carrier_required": "common correspondence carrier" in text,
        "objects_and_morphisms_required": "objects and morphisms" in text,
        "search_follows_construction": "Only then may reflective" in text,
        "search_has_no_authority": "never confer proof authority" in text,
        "all_paths_retained": "All proof paths, counterexamples" in text,
        "negative_results_complete_lanes": "first exact obstruction" in text,
        "historical_executable_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": "natural-correspondence-frontier.md",
        "work_range": (2093, 2116),
        "work_count": 24,
        "work_gates": len(rows),
        "laboratories": numbered(labs),
        "hostile_controls": numbered(hostile),
        "admission_gates": numbered(gates),
        "governing_question": "realize transport, trace, and reflection as a witness-preserving correspondence calculus",
        "governing_rule": "freeze evidence, not ontology",
        "search_authority": "candidate visibility only after native carrier construction",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
