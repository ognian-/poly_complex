#!/usr/bin/env python3
"""Work 2257: publish Theory 103 and its successor frontier."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2257-valuation-coset-theory103/v1"
ARCHIVE = "evidence/Valuation-coset-theory103-v1.json"
THEORY = "theory-103.md"
SUCCESSOR = "valued-apartment-cocycle-relative-fibre-frontier.md"
PINS = {
 "evidence/Finite-valuation-coset-residual-coherence-v1.json": "94ab4d65ae0ef65da07176bd30348c22e7c82c8282ca36569c432ec1711dea8c",
 "evidence/Valuation-coset-independent-reconstruction-v1.json": "9c50d58cfc8f032a6b181e991407001d2e53d9d606f09412ee36d8682f34b954",
 "evidence/Valuation-coset-formal-gate-v1.json": "cf84561c3b9e4423256c85de4b809c52a1dd401bf4437ff86b28a9c0b7379fff",
 "evidence/Valuation-coset-promoted-grammar-v1.json": "247c831a442bc988eaf3622513543a83afe65fcf8d14c1e22c66b0bc67d0339f",
 "evidence/Valuation-coset-promoted-atlas-v1.json": "a199f6e0e81fa5986c4242e4b0b5a8b7e3b433e36b8f254ef6b7308a7e9eab41",
}
PROMOTIONS = (
 "AddressStabilizerResidualNecessity","NormalIntermediateTransportComposition","SplitMetricCrossTermFormula",
 "CurvatureStokesRelativeClass","TameRelationETPFiller","DegreeReductionNoncanonicalFlow","HenonTropicalStability",
 "TameWildAdmissionBoundary","NewtonValuationCancellationPacket","SlopeFlagParabolicChart",
 "CoxeterRadialComparisonNerve","BGPRestrictionComponentSpan","EMLComplementaryWallJet","PartialCoordinateRankSkip",
)


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    receipts = {p: json.loads((ROOT / p).read_text()) for p in PINS}
    theory = (ROOT / THEORY).read_text(); successor = (ROOT / SUCCESSOR).read_text()
    review = receipts["evidence/Valuation-coset-independent-reconstruction-v1.json"]
    formal = receipts["evidence/Valuation-coset-formal-gate-v1.json"]
    grammar = receipts["evidence/Valuation-coset-promoted-grammar-v1.json"]
    atlas = receipts["evidence/Valuation-coset-promoted-atlas-v1.json"]
    checks = {
        "five_inputs_content_pinned_and_passing": all(sha(p) == d and receipts[p]["failures"] == 0 for p, d in PINS.items()),
        "twelve_numbered_theory_sections": all(f"## {i}." in theory for i in range(1, 13)),
        "eight_coordinate_carrier_published": "(K,\\tau,\\mathcal A,\\nu,d,q,R,\\mathcal P)" in theory,
        "local_reconstruction_and_global_obstruction_paired": "affirmative locally and negative globally" in theory,
        "all_fourteen_score_free_advances_published": tuple(p["name"] for p in review["promotions"]) == PROMOTIONS and all(name in theory for name in ("BGP", "Work2", "Hénon", "Coxeter")),
        "thirty_eight_warning_free_formal_theorems": len(formal["theorem_names"]) == 38 and formal["checks"]["Lean_compiles_warning_free"],
        "grammar_count_1175_exact": len(grammar["productions"]) == 1175,
        "atlas_counts_exact": atlas["global_counts"] == {"edges": 2914, "higher_cells": 2882, "nodes": 1741, "proof_routes": 37384, "residual_signatures": 1505},
        "ten_nonclaims_and_governing_rule": sum(line[:2].rstrip(".").isdigit() for line in theory.split("## 11.", 1)[1].split("## 12.", 1)[0].splitlines()) == 10 and "freeze evidence, not ontology" in theory,
        "successor_has_four_coupled_lanes": all(f"## {x}." in successor for x in "ABCD"),
        "successor_targets_triple_cocycle_and_valued_coefficients": "Triple-apartment descent" in successor and "Nontrivially valued coefficients" in successor,
        "paper_global_claims_not_upgraded": all(token in theory for token in ("homotopy equivalence", "global CAT(0)", "is a building")),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theory": THEORY, "theory_sha256": sha(THEORY),
        "works_synthesized": (2217, 2256),
        "main_theorem": "FiniteAddressedValuationCosetResidualCoherence",
        "promoted_bridges": PROMOTIONS,
        "formal_theorem_count": len(formal["theorem_names"]),
        "grammar_production_count": len(grammar["productions"]),
        "global_counts": atlas["global_counts"],
        "successor": {"name": "Valued Apartment Cocycle and Relative Fibre Frontier",
                      "document": SUCCESSOR, "governing_rule": "freeze evidence, not ontology"},
        "authority": "published finite addressed valuation--coset residual theorem with exact nonclaims",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

