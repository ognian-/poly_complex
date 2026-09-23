#!/usr/bin/env python3
"""Seal the concrete arm schedule after the answer-blind question freeze."""
from __future__ import annotations

from mechanism_discovery import digest
from mechanism_evaluation import file_sha256, verify_freeze
from theory241_common import ROOT, load, write_json


PATHS = ["theory251-search-plan.json", "apoly/theory251_baseline.py",
         "theory251-techniques.json", "theory251-freeze.json"]


def build():
    frozen = load("theory251-freeze.json")
    verify_freeze(ROOT, frozen)
    row = {"schema": "Theory251-execution-freeze-v1",
           "answer_blind_freeze_digest": frozen["digest"],
           "inputs": {path: file_sha256(ROOT / path) for path in PATHS},
           "chronology": "must be committed before theory251_baseline.py preprobe",
           "automatic_promotions": 0}
    row["digest"] = digest(row)
    return row


if __name__ == "__main__":
    result = build()
    write_json(ROOT / "theory251-execution-freeze.json", result)
    print(result["digest"])
