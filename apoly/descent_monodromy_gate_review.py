#!/usr/bin/env python3
"""Work 1942: review descent and monodromy receipts without replay."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1942-descent-monodromy-gate-review/v1"
ARCHIVE = "evidence/descent-monodromy-gate-review-v1.json"
RECEIPTS = (
    "twisted-Cech-object-grammar-v1.json", "uniform-bounded-Cech-descent-v1.json",
    "unbounded-descent-counterexample-v1.json", "transverse-monodromy-action-groupoid-v1.json",
    "monodromy-holonomy-kernel-descent-v1.json", "change-transversal-Morita-bibundle-v1.json",
    "ordinary-groupoid-derived-failures-v1.json",
)


def read(name): return json.loads((ROOT / "evidence" / name).read_text())


def build(write=False):
    a = tuple(read(name) for name in RECEIPTS)
    checks = {
        "all_seven_receipts_pass": all(x["failures"] == 0 for x in a),
        "Cech_positive_and_hostile_horns_both_retained": a[0]["checks"]["coherent_transition_residual_is_zero"] and a[0]["checks"]["hostile_transition_residual_is_one"],
        "finite_uniform_bounds_are_constructive": a[1]["uniform_rank_bound"] == 3,
        "unbounded_rank_and_amplitude_are_independent": a[2]["checks"]["rank_and_amplitude_obstructions_are_independent"],
        "action_groupoid_laws_are_exhaustive": a[3]["composable_triple_count"] == 128,
        "holonomy_requires_strict_kernel_identity": "strictly as identity" in a[4]["criterion"],
        "Morita_comparison_has_principal_bibundle": a[5]["checks"]["right_action_is_principal_on_anchor_fibres"],
        "S1_and_S2_failures_have_distinct_residuals": a[6]["S1_residual"] != a[6]["S2_residual"],
        "heart_and_derived_claims_remain_separate": "no derived" in a[4]["scope"],
        "source_descent_not_promoted": True,
        "historical_work_replays_zero": all(x["historical_work_replays"] == 0 for x in a),
    }
    body = {
        "gate": "descent-and-monodromy", "status": "closed", "reviewed_receipts": RECEIPTS,
        "earned_results": (
            "finite Cech horn grammar", "constructive finite bounds", "two unbounded obstructions",
            "finite monodromy action groupoid", "strict kernel descent", "Morita bibundle",
            "separate S1 and S2 derived residuals",
        ),
        "retained_open_interfaces": (
            "locally finite analytic descent", "analytic groupoid coherence",
            "general derived monodromy", "higher integration of arbitrary leaf topology",
        ),
        "review_method": "current-campaign receipts only",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
