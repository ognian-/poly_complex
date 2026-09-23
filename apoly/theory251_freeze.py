#!/usr/bin/env python3
"""Seal the Theory251 prospective questions and equal-access review protocol."""
from __future__ import annotations

from mechanism_evaluation import file_sha256, freeze_inputs
from theory241_common import ROOT, write_json


ATLAS = "atlas-deltas/theory250/atlas/manifest.json"
GRAMMAR = "atlas-deltas/theory250/grammar-manifest.json"
QUESTIONS = "theory251-frozen-questions.json"
INSTRUCTIONS = "theory251-reviewer-instructions.md"
CODE = [
    "apoly/mechanism_discovery.py",
    "apoly/mechanism_role_index.py",
    "apoly/mechanism_runtime.py",
    "apoly/mechanism_services.py",
    "apoly/mechanism_evaluation.py",
    "apoly/mechanism_source_handoff.py",
    "apoly/theory251_library.py",
    "apoly/atlas_search_driver_v3.py",
]
SOURCES = [
    "benchmark-clients/condensed-perfectoid-v28.json",
    "benchmark-clients/discrete-lie-v28.json",
    "theory226-condensed-named-solid-atlas.md",
    "theory227-building-overlap.json",
    "work2-native-obstruction-complex.md",
    "work2-relative-kan-native-filler.md",
    "../poly-assist/sources/arxiv/2609.04023v1/source/cleanedup.tex",
]


def build():
    return freeze_inputs(
        ROOT,
        baseline_commit="b07c83198",
        atlas_manifest=ATLAS,
        grammar_manifest=GRAMMAR,
        question_path=QUESTIONS,
        reviewer_instructions=INSTRUCTIONS,
        code_paths=CODE,
        allowed_sources=[{"path": path, "sha256": file_sha256(ROOT / path)}
                         for path in SOURCES],
    )


if __name__ == "__main__":
    result = build()
    write_json(ROOT / "theory251-freeze.json", result)
    print(result["digest"])
