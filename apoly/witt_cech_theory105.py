#!/usr/bin/env python3
"""Work 2340: publish Theory 105 and its roadmap integration."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2340-theory105/v1"
ARCHIVE = "evidence/Witt-Cech-theory105-v1.json"


def build(write=False):
    theory = (ROOT / "theory-105.md").read_text()
    flat = " ".join(theory.split())
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    theorem = json.loads((ROOT / "evidence/Finite-Witt-Cech-effectivity-theorem-v1.json").read_text())
    review = json.loads((ROOT / "evidence/Witt-Cech-independent-reconstruction-v1.json").read_text())
    atlas = json.loads((ROOT / "evidence/Witt-Cech-promoted-atlas-v1.json").read_text())
    grammar = json.loads((ROOT / "evidence/Witt-Cech-promoted-grammar-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/Witt-Cech-strong-Morse-formal-gate-v1.json").read_text())
    checks = {
        "finite_theorem_passes": theorem["failures"] == 0,
        "eight_theory_sections": all(f"## {i}." in theory for i in range(1, 9)),
        "fifteen_coordinate_carrier": "SM(\\Gamma)" in theory and "c_H" in theory,
        "effectivity_trichotomy_present": all(x in theory for x in ("coherence", "invertibility/Kan", "global realization")),
        "nonzero_spectral_d2_present": "d_2" in theory and "\\xrightarrow{2}" in theory,
        "Witt_additive_fold_present": "relative fold over the angular precision tower" in flat,
        "strategy_carrier_rank_present": "carrier-level rank" in theory,
        "maximal_not_maximum_law_present": "retain maximal discovery routes" in theory,
        "C4_near_miss_retained": "C4" in theory and "excluded from" in theory,
        "typed_complex_updated": "## Theory 105" in typed,
        "roadmap_updated": "## Theory 105 milestone" in roadmap,
        "review_counts_exact": len(review["routes"]) == 1960 and len(review["promotions"]) == 18 and len(review["rejected_upgrades"]) == 10,
        "grammar_count_exact": len(grammar["productions"]) == 1284,
        "atlas_counts_exact": atlas["global_counts"] == {"edges": 3075, "higher_cells": 3043, "nodes": 1902, "proof_routes": 43743, "residual_signatures": 1532},
        "formal_count_exact": formal["theorem_count"] == 51,
        "global_receivers_remain_open": all(x in theory for x in ("Additive tilting", "infinite `Rlim`", "solidification", "hypercompletion")),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theory": 105,
        "title": "Integral effectivity, Witt carries, and strategy topology",
        "theorem": theorem["theorem"],
        "promotions": review["promotions"],
        "global_counts": atlas["global_counts"],
        "formal_theorems": formal["theorem_count"],
        "authority": "scoped unified theory",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
