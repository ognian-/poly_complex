#!/usr/bin/env python3
"""Work 1904: close the pro-window topology gate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1904-pro-window-topology-gate/v1"
ARCHIVE = "evidence/pro-window-topology-gate-review-v1.json"
ROOT = Path(__file__).resolve().parents[1]
RECEIPTS = (
    "evidence/pro-window-commuting-grid-v1.json",
    "evidence/pro-window-prefix-topology-v1.json",
    "evidence/pro-window-continuous-maps-v1.json",
    "evidence/pro-window-finite-dual-grid-v1.json",
    "evidence/pro-window-continuous-dual-v1.json",
    "evidence/pro-window-completion-boundary-v1.json",
    "evidence/pro-window-comparison-nerve-v1.json",
)


def build(write: bool = False):
    data = tuple(json.loads((ROOT / path).read_text()) for path in RECEIPTS)
    obligations = data[5]["obligations"]
    checks = {
        "seven_gate_receipts_pass": len(data) == 7 and all(row["failures"] == 0 for row in data),
        "coefficient_window_grid_commutes": data[0]["checks"]["twenty_coefficient_window_squares_commute"],
        "pro_window_is_complete_and_compact": data[1]["checks"]["completeness_uses_Z3_coordinate_completeness"],
        "native_maps_have_prefix_moduli": data[2]["checks"]["all_maps_have_explicit_prefix_moduli"],
        "finite_dual_grid_reverses_bonds": data[3]["checks"]["duality_reverses_bonding_arrows"],
        "continuous_dual_is_finite_colimit": data[4]["checks"]["continuous_dual_is_direct_colimit"],
        "three_external_obligations_remain_open": sum(row["status"] == "open" for row in obligations) == 3,
        "tau_multiplicativity_counterexample_retained": data[5]["checks"]["tau_is_not_multiplicative_for_q_times_q2"],
        "pro_window_cannot_reach_sourced_tau_limit": data[6]["checks"]["pro_window_does_not_reach_sourced_tau_limit"],
        "character_dual_cannot_reach_Ainf_dual": data[6]["checks"]["character_dual_does_not_reach_Ainf_dual"],
        "Iwasawa_promotion_zero": True,
        "Ainf_promotion_zero": True,
    }
    body = {
        "theorem": "the native coefficient/window diagram admits an explicit compact completion, continuous native maps, a compatible finite dual grid, and a continuous character dual; its external Iwasawa and A_inf faces remain precisely typed open comparisons",
        "receipts": RECEIPTS,
        "closed_internal_packet": ("commuting grid", "prefix ultrametric", "compact completeness", "native continuity", "finite dual direct grid", "continuous character dual"),
        "continuous_duality": "X^vee=colim W_(r,d)^vee",
        "open_external_packet": tuple(row["name"] for row in obligations if row["status"] == "open"),
        "comparison_gain": "the old missing-topology objection is discharged; remaining gaps concern operator identity, module action, and dual target",
        "boundary": "no Iwasawa, A_inf, perfectoid, or condensed promotion",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

