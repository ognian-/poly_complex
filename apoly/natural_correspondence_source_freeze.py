#!/usr/bin/env python3
"""Work 2094: freeze exact source receipts and new interface questions."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2094-natural-correspondence-source-freeze/v1"
ARCHIVE = "evidence/Natural-correspondence-source-freeze-v1.json"

SOURCES = (
    "evidence/Residual-tower-composition-v1.json",
    "evidence/Residual-tower-coherence-v1.json",
    "evidence/finite-trace-base-change-v1.json",
    "evidence/finite-trace-composition-v1.json",
    "evidence/finite-trace-projection-formula-v1.json",
    "evidence/relational-quotient-trace-v1.json",
    "evidence/finite-action-groupoid-residual-v1.json",
    "evidence/Beck-Chevalley-trace-witness-cell-v1.json",
    "evidence/BGP-rank-stratified-braid-boundary-v1.json",
    "evidence/EML-BGP-tangent-complex-bridge-v1.json",
    "evidence/cyclotomic-recursive-prospective-grammar-v1.json",
    "evidence/wave-three-independent-reconstruction-v1.json",
)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(write: bool = False):
    text = (ROOT / "natural-correspondence-source-freeze.md").read_text()
    prose = " ".join(text.split())
    sources = tuple({"path": path, "sha256": digest(ROOT / path)} for path in SOURCES)
    questions = tuple(
        line.split(". ", 1)[1]
        for line in text.split("## 3. Frozen questions", 1)[1].split("## 4.", 1)[0].splitlines()
        if line[:1].isdigit() and ". " in line
    )
    controls = tuple(
        line[2:] for line in text.split("## 4. Frozen failure witnesses", 1)[1].splitlines()
        if line.startswith("- ")
    )
    checks = {
        "twelve_source_receipts_exist": len(sources) == 12 and all((ROOT / row["path"]).is_file() for row in sources),
        "all_digests_are_sha256": all(len(row["sha256"]) == 64 for row in sources),
        "six_questions_frozen": len(questions) == 6,
        "five_failure_witnesses_frozen": len(controls) == 5,
        "residual_interface_is_natural": "residual functor or pseudofunctor" in text,
        "trace_interface_keeps_addresses": "bijection of summand addresses" in text,
        "BGP_interface_requires_morphisms": "generating morphisms" in prose,
        "R07_and_R09_receivers_distinct": all(term in text for term in ("receiver for the guarded `R07`", "receiver for guarded `R09`")),
        "same_jet_control_retained": "same first derivative but a different second" in text,
        "no_historical_executable_replay": "does not replay" in text,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "prospective source/interface freeze",
        "source_receipts": sources,
        "frozen_questions": questions,
        "failure_witnesses": controls,
        "interfaces": {
            "residual": "functor/pseudofunctor with fibre transports, triangle defect, and gauge",
            "trace": "finite pull-push correspondence with summand-address bijections",
            "BGP": "derived A2 change-of-heart comparison on generating objects and morphisms",
            "synthesis": "typed correspondence totalization",
        },
        "historical_executable_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
