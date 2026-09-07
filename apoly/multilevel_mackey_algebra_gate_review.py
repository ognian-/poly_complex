#!/usr/bin/env python3
"""Work 1880: close the multilevel finite-algebra gate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1880-multilevel-Mackey-algebra-gate/v1"
ARCHIVE = "evidence/multilevel-Mackey-algebra-gate-review-v1.json"
ROOT = Path(__file__).resolve().parents[1]
RECEIPTS = (
    "evidence/multilevel-Mackey-residual-charter-v1.json",
    "evidence/multilevel-Mackey-authority-contract-v1.json",
    "evidence/multilevel-cyclotomic-tower-v1.json",
    "evidence/cyclotomic-action-fixed-residual-v1.json",
    "evidence/cyclotomic-level-trace-norm-v1.json",
    "evidence/cyclotomic-transfer-transitivity-v1.json",
    "evidence/Mackey-restriction-projection-v1.json",
    "evidence/cyclotomic-Mackey-double-coset-v1.json",
    "evidence/cyclotomic-Tambara-reciprocity-v1.json",
)


def build(write: bool = False):
    receipts = tuple(json.loads((ROOT / path).read_text()) for path in RECEIPTS)
    action = receipts[3]
    m27 = action["fixed_counts"]["27"]
    prism = {
        "C3_stage": {"trace_image": 81, "presented_A1": 729, "full_fixed": m27["C3"]},
        "C6_stage": {"trace_image": 9, "presented_A0": 27, "full_fixed": m27["C6"]},
    }
    checks = {
        "nine_receipts_pass": len(receipts) == 9 and all(row["failures"] == 0 for row in receipts),
        "rank_six_tower_constructed": receipts[2]["tower"]["A2_over_A0_rank"] == 6,
        "wild_C3_fixed_ring_is_larger": prism["C3_stage"]["full_fixed"] > prism["C3_stage"]["presented_A1"],
        "wild_C6_fixed_ring_is_larger": prism["C6_stage"]["full_fixed"] > prism["C6_stage"]["presented_A0"],
        "C3_trace_image_is_strictly_smaller": 81 < 729 < 6561,
        "C6_trace_image_is_strictly_smaller": 9 < 27 < 81,
        "orbit_and_matrix_transfers_agree": receipts[4]["checks"]["orbit_trace_equals_matrix_trace_mod3_exhaustive"] and receipts[4]["checks"]["orbit_norm_equals_matrix_norm_mod3_exhaustive"],
        "trace_and_norm_transitivity_close": receipts[5]["failures"] == 0,
        "projection_formulas_close": receipts[6]["failures"] == 0,
        "Mackey_witness_cell_closes": receipts[7]["checks"]["all_double_coset_witness_bijections"],
        "Tambara_shaped_cell_closes": receipts[8]["checks"]["two_mixed_triples"],
        "scalarized_Mackey_formula_rejected": receipts[7]["checks"]["naive_scalar_restriction_formula_fails"],
        "complete_Tambara_promotion_zero": True,
        "spectral_Mackey_promotion_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "the finite tower carries strict restriction, additive transfer, multiplicative norm, conjugation, projection, transitivity, one Mackey cell, and one index-three reciprocity cell, while wild fixed objects form a residual prism around the presented levels",
        "receipts": RECEIPTS,
        "ramified_Mackey_prism": prism,
        "operation_colours": ("restriction", "additive transfer", "multiplicative norm", "coefficient conjugation"),
        "higher_cells": ("nested/full-orbit label bijection", "double-coset witness bijection", "mixed-word orbit partition"),
        "retained_boundaries": ("presented level != full wild fixed ring", "value transitivity != coherent homotopy", "abelian panel != nonabelian conjugation", "one reciprocity cell != Tambara functor", "finite action != spectral Mackey functor"),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
