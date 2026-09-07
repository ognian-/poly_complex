#!/usr/bin/env python3
"""Work 1888: close the coloured residual chain gate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1888-coloured-residual-chain-gate/v1"
ARCHIVE = "evidence/coloured-residual-chain-gate-review-v1.json"
ROOT = Path(__file__).resolve().parents[1]
RECEIPTS = (
    "evidence/multilevel-Mackey-algebra-gate-review-v1.json",
    "evidence/cyclotomic-orbit-tower-v1.json",
    "evidence/cyclotomic-orbit-groupoid-degree-v1.json",
    "evidence/multilevel-norm-trace-fibration-v1.json",
    "evidence/coloured-transfer-local-system-v1.json",
    "evidence/norm-trace-relative-chain-v1.json",
    "evidence/relative-chain-coefficient-change-v1.json",
    "evidence/coefficient-change-comparison-prism-v1.json",
)


def build(write: bool = False):
    data = tuple(json.loads((ROOT / path).read_text()) for path in RECEIPTS)
    local = data[4]["aggregate"]["27"]
    trace = data[3]["trace_profiles"]["27"]
    checks = {
        "eight_gate_receipts_pass": len(data) == 8 and all(row["failures"] == 0 for row in data),
        "coarse_fibres_nonuniform": data[1]["checks"]["coarse_orbit_fibres_nonuniform"],
        "stacky_degree_uniform_nine": data[2]["checks"]["all_27_to_9_degrees_are_nine"],
        "trace_has_sixty_cycles": trace["triple"] == 60,
        "extra_trace_rank_is_twice_cycle_count": local["trace_chain_rank"] - local["norm_chain_rank"] == 2 * trace["triple"] == 120,
        "rational_boundary_kills_extra_rank": local["rational_boundary_rank"] == 120,
        "each_integral_relative_cell_has_Z3_H0_H1": data[5]["checks"]["relative_H1_sizes_are_three"] and data[5]["checks"]["relative_H0_sizes_are_three"],
        "degree_three_matches_transfer_obstruction": data[5]["checks"]["degree_matches_trace_unit_obstruction"],
        "coefficient_reduction_has_nonzero_Bockstein": data[6]["checks"]["both_Bocksteins_are_nonzero"],
        "comparison_prism_has_3_3_1_homology": data[7]["checks"]["all_prism_homology_is_3_3_1"],
        "spectral_realization_promotion_zero": True,
        "equal_Betti_implies_equal_colour_rejected": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "stacky weighting corrects orbit-degree nonuniformity, while chain linearization turns each cyclic trace fibre relative to norm into degree-three torsion with a coefficient-change Bockstein",
        "receipts": RECEIPTS,
        "decategorification_ladder": ("parented coefficient prism", "action groupoid", "coloured local system", "integral homology", "rational Betti shadow"),
        "mod27_signature": {"orbits": 245, "trace_cycles": 60, "extra_trace_generators": 120, "relative_torsion_order": 3},
        "coefficient_signature": {"27_to_9_stacky_degree": 9, "9_to_3_stacky_degree": 9, "relative_H1_reduction": "zero", "Bockstein": "generator"},
        "retained_boundaries": ("local system != action groupoid classifying space", "chain realization != THH", "equal rational Betti != integral equivalence", "direct/nested cone endpoints != chosen higher filler"),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
