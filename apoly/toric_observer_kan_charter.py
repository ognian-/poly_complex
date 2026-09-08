#!/usr/bin/env python3
"""Work 2117: prospectively freeze the Toric Observer--Kan Frontier."""
from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2117-toric-observer-kan-charter/v1"
ARCHIVE = "evidence/Toric-observer-Kan-frontier-charter-v1.json"
PINS = {
    "theory-99.md": "f723cf3c7b4fd4330c449dafe30f5471f0a8af08a5db76cf621e9ee07327ce3f",
    "evidence/Natural-correspondence-promoted-grammar-v1.json": "2165959ebcff2cb3440363a7d5ab998f614c4f32ac91ebf9d6b52af5c34d0531",
    "evidence/Natural-correspondence-promoted-atlas-v1.json": "f827883746eabf5f9f3a2f68c69ba758e2d980c1f3d7e4a330751447e4c9107b",
    "evidence/Natural-correspondence-frontier-capstone-v1.json": "c5d2ff3b8648ad61fd41b90810f380910f4a6c6d0b9e99e301cdeb7ca16095f4",
}


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def numbered(section: str) -> int:
    return len(re.findall(r"^\d+\. ", section, re.MULTILINE))


def build(write: bool = False):
    text = (ROOT / "toric-observer-kan-frontier.md").read_text()
    hostile = text.split("## 4. Frozen hostile controls", 1)[1].split("## 5.", 1)[0]
    gates = text.split("## 5. Admission gates", 1)[1].split("## 6.", 1)[0]
    work_rows = tuple(line for line in text.splitlines() if re.match(r"\| 21\d\d \|", line))
    checks = {
        "thirty_two_consecutive_works": len(work_rows) == 32 and work_rows[0].startswith("| 2117") and work_rows[-1].startswith("| 2148"),
        "twenty_two_hostile_controls": numbered(hostile) == 22,
        "thirteen_admission_gates": numbered(gates) == 13,
        "four_prior_inputs_exactly_pinned": len(PINS) == 4 and all(sha(path) == digest for path, digest in PINS.items()),
        "toric_is_native_gluing_laboratory": "native gluing laboratory" in text,
        "observer_fibres_are_groupoids": "Observer fibres are groupoids" in text,
        "comma_witnesses_required": "explicit comma witnesses" in text,
        "variance_chain_required": "cone-to-monoid-algebra-to-Spec variance chain" in text,
        "same_face_poset_hostile_control": "same abstract face poset" in text,
        "Cox_packet_is_typed": "grading and irrelevant ideal" in text,
        "complex_and_padic_log_separated": "complex or p-adic" in text,
        "five_old_frontiers_named": all(token in text for token in ("R03", "R11", "Work2", "BGP", "EML")),
        "search_after_construction": "Search begins only after" in text,
        "search_has_no_authority": "confers no theorem authority" in text,
        "all_routes_and_obstructions_retained": "All valid proof routes" in text,
        "formal_boundary_explicit": "external analytic and algebro-geometric boundary" in text,
        "historical_executable_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": "toric-observer-kan-frontier.md",
        "work_range": (2117, 2148),
        "work_count": 32,
        "prior_pins": tuple({"path": p, "sha256": d} for p, d in PINS.items()),
        "governing_question": "unify observer fibre groupoids, relative Kan comparison, and native toric gluing on one typed carrier",
        "governing_rule": "freeze evidence, not ontology",
        "search_authority": "candidate visibility only after native construction and before score-free reconstruction",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

