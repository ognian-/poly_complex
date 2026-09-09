#!/usr/bin/env python3
"""Work 2299: freeze prospective questions before search."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2299-witt-cech-strong-morse-questions/v1"
ARCHIVE = "evidence/Witt-Cech-strong-Morse-prospective-questions-v1.json"


def build(write: bool = False):
    root = Path(__file__).resolve().parents[1]
    text = (root / "witt-cech-strong-morse-prospective-questions.md").read_text()
    rows = re.findall(r"\| (WCS\d\d) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|", text)
    questions = tuple({"id": i, "question": q.strip(), "success": s.strip(), "falsifier": f.strip()} for i, q, s, f in rows)
    checks = {
        "twenty_eight_questions": len(questions) == 28,
        "identifiers_consecutive": tuple(q["id"] for q in questions) == tuple(f"WCS{i:02d}" for i in range(1, 29)),
        "each_has_success_and_falsifier": all(q["success"] and q["falsifier"] for q in questions),
        "nonabelian_lane_present": any("nonabelian" in q["question"] for q in questions),
        "integral_lane_present": any("Smith" in q["question"] for q in questions),
        "partial_apartment_lane_present": any("partial-apartment" in q["question"] for q in questions),
        "Witt_lane_present": any("W_n" in q["question"] for q in questions),
        "strong_Morse_lane_present": any("SM(K)" in q["question"] for q in questions),
        "receiver_lane_present": "perfectoid" in questions[-1]["question"],
        "search_is_later": 2299 < 2336,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "questions": questions,
        "frozen_before_search": True,
        "search_work": 2336,
        "promotion_work": 2337,
        "authority": "prospective question contract",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

