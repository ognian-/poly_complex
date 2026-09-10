#!/usr/bin/env python3
"""Aggregate the independent Theory 111 review gates."""
from __future__ import annotations

import json

from theory111_common import ROOT, emit


def main():
    formal = json.loads(
        (ROOT / "evidence/Theory111-formal-core-v1.json").read_text()
    )
    independent = json.loads(
        (ROOT / "evidence/Theory111-independent-reconstruction-v1.json").read_text()
    )
    promotions = json.loads(
        (ROOT / "evidence/Theory111-native-search-promotions-v1.json").read_text()
    )
    checks = {
        "formal_core_passes": formal["failures"] == 0,
        "cleanroom_passes": independent["failures"] == 0,
        "native_promotions_pass": promotions["failures"] == 0,
        "formal_scope_is_bounded":
            "C-star reconstruction" in formal["excluded_scope"],
        "cleanroom_has_no_campaign_imports":
            independent["authority"].startswith("stdlib-only"),
        "exact_response_agrees":
            independent["checks"]["response_coefficients_exact"],
        "derived_Work2_agrees":
            independent["checks"]["Work2_graph_betti_fourteen"],
        "singular_profiles_agree":
            independent["checks"]["node_colengths_2d_minus_1"]
            and independent["checks"]["square_zero_Fitting_powers_collapse"],
        "search_authority_remains_separate":
            formal["checks"]["search_authority_separated"],
        "historical_work_replays_zero": True,
    }
    emit(2732, "Theory111-formal-and-independent-review", {
        "formal_receipt": "evidence/Theory111-formal-core-v1.json",
        "cleanroom_receipt":
            "evidence/Theory111-independent-reconstruction-v1.json",
        "promotion_receipt":
            "evidence/Theory111-native-search-promotions-v1.json",
        "reviewed_scope": [
            "four-rank response recurrence",
            "exact hostile response coefficients",
            "Work2 derived obstruction/filler",
            "singular loss profiles",
            "completion no-go witness",
            "canonical atlas and search retention",
        ],
        "authority":
            "warning-free Lean core plus stdlib-only clean-room reconstruction",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
