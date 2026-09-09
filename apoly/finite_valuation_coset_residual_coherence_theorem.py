#!/usr/bin/env python3
"""Work 2251: certify the scoped valuation--coset residual theorem."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2251-finite-valuation-coset-residual-coherence/v1"
ARCHIVE = "evidence/Finite-valuation-coset-residual-coherence-v1.json"
DOCUMENT = "finite-valuation-coset-residual-coherence-theorem.md"
PINS = {
    "evidence/Valuation-coset-native-coherence-synthesis-v1.json": "c7bd970dac4046ba1a9ebe4f882cc45301a510d63ea882a72275296fa8cdfeee",
    "evidence/Object-per-rank-coset-incidence-v1.json": "09962d84e1681d3f48385bc6aa45db7256af3ce3aa78ee21b0c3a8395d80a303",
    "evidence/Valuation-tropical-cancellation-v1.json": "09378e38257fd754ff15939898835de24d80f19a9e022f1fb968583305f73865",
    "evidence/Addressed-apartment-metric-excess-v1.json": "d9bb9621cfbfda86227b8f89fe233c15b559bbac4ad97200dd189fd479b299a9",
    "evidence/Global-apartment-fibre-obstruction-v1.json": "2bb1ba4f9ed16a899c3ef2525f5e6e4b3b0c21025de4a6c520728bf26c65e3c3",
    "evidence/Nested-nonabelian-quotient-residual-v1.json": "22b7a8df8df50ca2616ec121eff4582d245b48633a96b3254c05682118e91d46",
    "evidence/Curvature-stokes-transgression-v1.json": "59b2b0ec72e0ce2ae9a7ecbec55a17c0c65d560594057efeda89826adda56367",
    "evidence/Tame-relation-ETP-proof-cell-v1.json": "df6ccf73bd8a1c170d0d3e66a3dc09d5da9fa1dd40e7e460eb1686e1d468267b",
    "evidence/Valuation-coset-geometric-meta-grammar-v1.json": "4522ed9584b5f49720415941d2a330559472efcd384d4acdeba7df8fdcf66555",
}


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    receipts = {p: json.loads((ROOT / p).read_text()) for p in PINS}
    text = (ROOT / DOCUMENT).read_text()
    theorem_section = text.split("## Theorem", 1)[1].split("## Proof", 1)[0]
    checks = {
        "nine_inputs_content_pinned_and_passing": len(PINS) == 9 and all(sha(p) == d and receipts[p]["failures"] == 0 for p, d in PINS.items()),
        "seven_theorem_clauses": sum(line[:2].rstrip(".").isdigit() for line in theorem_section.splitlines()) == 7,
        "ranked_incidence_clause": "I_{13}=I_{12}\\circ I_{23}" in text,
        "strict_cancellation_residual_clause": "Strict cancellation" in theorem_section,
        "addressed_reconstruction_clause": "fixed \\(f\\) and base coordinate" in theorem_section,
        "global_no_go_has_separator": "values \\(-1\\) and \\(-2\\)" in text,
        "nested_normality_and_nonnormal_control": "S_3\\supset A_3" in text and "nonnormal" in text,
        "relative_Stokes_and_ETP_clause": "128 fan" in text and "multiplicative boundary is identity" in theorem_section,
        "search_explicitly_nonauthoritative": "confer no" in theorem_section and "all 516" in text,
        "scope_excludes_global_upgrades": all(token in text for token in ("homotopy equivalence", "arbitrary dimension", "globally canonical", "every project lineage")),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteAddressedValuationCosetResidualCoherence",
        "clauses": ("ranked incidence", "valuation/cancellation", "addressed reconstruction",
                    "address-free no-go", "groupoid completion", "relative geometric coherence",
                    "search covariance"),
        "strongest_positive": "clip plus excess reconstructs projective weights in an addressed apartment",
        "strongest_negative": "coset face plus clip/excess cannot reconstruct across apartments",
        "global_residual_packet": ("metric excess", "apartment transition", "stabilizer/fibre address", "cancellation"),
        "scope": ("finite", "rational", "chartwise", "relative"),
        "pins": tuple({"path": p, "sha256": d} for p, d in PINS.items()),
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

