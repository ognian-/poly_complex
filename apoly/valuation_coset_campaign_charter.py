#!/usr/bin/env python3
"""Work 2217: freeze the valuation--coset residual campaign."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2217-valuation-coset-campaign-charter/v1"
ARCHIVE = "evidence/Valuation-coset-campaign-charter-v1.json"
CHARTER = "valuation-coset-residual-geometry-frontier.md"
PINS = {
    "theory-102.md": "9eaf3e673651c7bb197cc350ed8865cf3e614975afed7dbef83fcb77aae8c519",
    "nonlinear-coefficiented-descent-capstone.md": "b97a13834c5ea926a29b710ceb5a92f54d6df98b002c2ee445658c386bf9412a",
    "nonabelian-residual-composition-native-coherence-frontier.md": "10115a7598ea9498d4271b8315edcac6ae8ab2ce3a9130fda908714ac0c9a660",
    "evidence/Nonlinear-coefficiented-descent-promoted-grammar-v1.json": "ba7c623893626f7e6dfb5a0fcb7d37767bd478e59dc8f2f53071615ba28cd1c4",
    "evidence/Nonlinear-coefficiented-descent-promoted-atlas-v1.json": "c849b093b430e0a539e8a228ab71ca5ae72a66b0ccfd53f96b9d178af74200e1",
}


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    text = (ROOT / CHARTER).read_text()
    rows = [line for line in text.splitlines() if line.startswith("| 22")]
    controls = text.split("## 3.", 1)[1].split("## 4.", 1)[0]
    gates = text.split("## 4.", 1)[1].split("## 5.", 1)[0]
    checks = {
        "five_parent_inputs_content_pinned": all(sha(p) == d for p, d in PINS.items()),
        "forty_two_consecutive_works": len(rows) == 42
        and rows[0].startswith("| 2217 ") and rows[-1].startswith("| 2258 "),
        "twenty_two_hostile_controls": sum(
            line.split(".", 1)[0].isdigit() for line in controls.splitlines()
        ) == 22,
        "eighteen_admission_gates": sum(
            line.split(".", 1)[0].isdigit() for line in gates.splitlines()
        ) == 18,
        "primary_source_and_version_named": "arXiv:2609.05655v1" in text,
        "freeze_evidence_not_ontology": "freeze evidence, not ontology" in text,
        "local_and_global_reconstruction_separated": all(
            token in text for token in (
                "Local metric-excess residual", "Global fibre obstruction"
            )
        ),
        "curvature_and_relation_disk_lanes_named": all(
            token in text for token in ("Curvature--Stokes", "Native relation disks")
        ),
        "historic_native_frontiers_named": all(
            token in text for token in ("Work2", "BGP", "Coxeter")
        ),
        "search_has_no_authority": "Search scores confer candidate visibility only" in text,
        "all_routes_retained": "positive, negative, alternate, and heuristic" in text,
        "historical_replay_forbidden": "are not replayed" in text,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": CHARTER,
        "work_range": (2217, 2258),
        "work_count": 42,
        "governing_rule": "freeze evidence, not ontology",
        "primary_source": "arXiv:2609.05655v1",
        "parent_pins": tuple({"path": p, "sha256": d} for p, d in PINS.items()),
        "search_authority": "candidate visibility only; independent reconstruction required",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

