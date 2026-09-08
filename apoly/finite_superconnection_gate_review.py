#!/usr/bin/env python3
"""Work 1934: read-only review of the finite superconnection gate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1934-finite-superconnection-gate-review/v1"
ARCHIVE = "evidence/finite-superconnection-gate-review-v1.json"
RECEIPTS = (
    "finite-nilpotent-matrix-DGA-v1.json",
    "Maurer-Cartan-component-equations-v1.json",
    "multiplicative-Poincare-homotopy-v1.json",
    "linear-contraction-hostile-control-v1.json",
    "finite-Dolbeault-gauge-reduction-v1.json",
    "finite-local-Maurer-Cartan-reduction-v1.json",
    "superconnection-multioperation-ETP-v1.json",
)


def read(name): return json.loads((ROOT / "evidence" / name).read_text())


def build(write=False):
    a = tuple(read(name) for name in RECEIPTS)
    checks = {
        "all_seven_receipts_pass": all(x["failures"] == 0 for x in a),
        "all_seven_are_native_finite_authority": all(str(x["authority"]).startswith("native") for x in a),
        "nilpotence_flatness_separation_retained": a[0]["checks"]["MC_and_nilpotence_are_distinct"],
        "factorization_response_strata_retained": a[1]["checks"]["zero_order_flatness_does_not_fix_response_rank"],
        "multiplicative_homotopy_passes": a[2]["checks"]["homotopy_is_multiplicative_on_finite_test_basis"],
        "linear_hostile_fails_MC": a[3]["checks"]["linear_average_breaks_MC"],
        "transverse_gauge_has_hostile_guard": a[4]["checks"]["hostile_nonnilpotent_linear_gauge_fails"],
        "two_step_reduction_has_curvature_control": a[5]["checks"]["hostile_noncommuting_pair_has_curvature"],
        "ETP_supports_four_arities": a[6]["checks"]["operation_arities_are_0_1_2_3"],
        "analytic_local_reduction_not_promoted": a[5]["checks"]["finite_two_step_model_not_local_analytic_theorem"],
        "historical_work_replays_zero": all(x["historical_work_replays"] == 0 for x in a),
    }
    body = {
        "gate": "finite-superconnection-laboratory", "status": "closed",
        "reviewed_receipts": RECEIPTS,
        "earned_results": (
            "finite MC locus and factorization strata", "multiplicative fold criterion",
            "linear-contraction obstruction", "nilpotent transverse gauge",
            "guarded two-step reduction", "typed multi-operation ETP",
        ),
        "retained_open_interfaces": (
            "analytic local MC reduction", "general gauge existence",
            "completed topological tensor products", "global cohesive category",
        ),
        "review_method": "sealed current-campaign receipts only",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
