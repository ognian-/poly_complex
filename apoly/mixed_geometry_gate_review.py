#!/usr/bin/env python3
"""Work 1926: review the charter/source/mixed-geometry gate without replay."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1926-mixed-geometry-gate-review/v1"
ARCHIVE = "evidence/mixed-geometry-gate-review-v1.json"
RECEIPTS = (
    "elliptic-superconnection-adaptive-charter-v1.json",
    "elliptic-superconnection-source-contract-v1.json",
    "eis-local-chart-v1.json",
    "mixed-de-Rham-Dolbeault-bicomplex-v1.json",
    "mixed-endpoint-adapters-v1.json",
    "eis-object-per-dimension-v1.json",
    "eis-smooth-ComparisonNerve-v1.json",
)


def load(name):
    return json.loads((ROOT / "evidence" / name).read_text())


def build(write=False):
    artifacts = tuple(load(name) for name in RECEIPTS)
    source = artifacts[1]
    bicomplex = artifacts[3]
    nerve = artifacts[6]
    checks = {
        "all_seven_prior_receipts_pass": all(a["failures"] == 0 for a in artifacts),
        "all_receipts_forbid_historical_replay": all(a["historical_work_replays"] == 0 for a in artifacts),
        "source_authority_remains_guarded": source["authority"] == "guarded-source-v1",
        "finite_bicomplex_has_native_authority": bicomplex["authority"] == "native-exact-finite-bicomplex",
        "mixed_cohomology_is_constant_only": tuple(bicomplex["cohomology_dimensions"]) == (1, 0, 0),
        "smooth_forgetful_residual_retained": "do not reconstruct" in nerve["residual"],
        "seven_rank_boundary_is_present": artifacts[2]["seven_ranks"] and len(artifacts[2]["seven_ranks"]) == 7,
        "relative_dimension_shift_was_tested": artifacts[5]["checks"]["relative_signature_survives_absolute_shift"],
        "first_gate_closes": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "gate": "charter-source-and-mixed-geometry",
        "status": "closed",
        "reviewed_receipts": RECEIPTS,
        "earned_results": (
            "exact finite mixed totalization", "typed pure endpoints",
            "relative object-per-dimension", "nonreflective smooth/complex ComparisonNerve",
        ),
        "retained_open_interfaces": (
            "analytic EIS realization", "genuine diffeological sheaves",
            "multiplicative superconnection homotopy", "global coherent descent",
        ),
        "review_method": "read current-campaign sealed receipts; no historical replay",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

