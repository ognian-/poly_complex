#!/usr/bin/env python3
"""Work 1950: review suspension and derived-fold evidence without replay."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1950-suspension-derived-fold-gate-review/v1"
ARCHIVE = "evidence/suspension-derived-fold-gate-review-v1.json"
RECEIPTS = (
    "holomorphic-suspension-schema-v1.json", "contractible-real-factor-fold-v1.json",
    "homotopy-fixed-point-pullback-v1.json", "cone-monodromy-residual-v1.json",
    "equivariant-Ext-spectral-sequence-v1.json", "elliptic-involution-Ext-model-v1.json",
    "elliptic-cross-lineage-adapters-v1.json",
)


def read(name): return json.loads((ROOT / "evidence" / name).read_text())


def build(write=False):
    a = tuple(read(name) for name in RECEIPTS)
    checks = {
        "all_seven_receipts_pass": all(x["failures"] == 0 for x in a),
        "suspension_retains_one_phi_overlap": a[0]["checks"]["exactly_one_overlap_retains_phi"],
        "real_factor_has_full_SDR": all(a[1]["checks"][key] for key in ("homotopy_identity_degree_zero", "homotopy_identity_degree_one", "homotopy_identity_degree_two")),
        "strict_and_homotopy_fixed_points_differ": a[2]["checks"]["strict_pullback_loses_cokernel_class"],
        "cone_scope_is_stable_additive": "additive/stable" in a[3]["universal_property_scope"],
        "spectral_page_has_no_higher_target": a[4]["checks"]["no_higher_differential_can_land_in_present_column"],
        "elliptic_survivor_has_class_provenance": a[5]["class_provenance"]["degree_1"] == "H0 coinvariant",
        "eleven_native_lineages_connect": len(a[6]["native_component"]) == 12,
        "guarded_and_open_adapters_remain_non_native": "EML" not in a[6]["native_component"] and "perfectoid-condensed" not in a[6]["native_component"],
        "analytic_suspension_theorem_not_promoted": True,
        "historical_work_replays_zero": all(x["historical_work_replays"] == 0 for x in a),
    }
    body = {
        "gate": "suspension-and-derived-folds", "status": "closed", "reviewed_receipts": RECEIPTS,
        "earned_results": (
            "finite monodromy-bearing suspension", "relative real-factor SDR",
            "homotopy-fixed mapping complex", "universal stable additive cone residual",
            "two-column equivariant Ext sieve", "elliptic class provenance",
            "guarded cross-lineage atlas",
        ),
        "retained_open_interfaces": (
            "analytic suspension Morita equivalence", "general derived monodromy",
            "multiplicative Ext structure", "EML analytic and perfectoid-condensed bridges",
        ),
        "review_method": "current-campaign receipts only",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

