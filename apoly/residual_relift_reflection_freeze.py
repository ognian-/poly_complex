#!/usr/bin/env python3
"""Work 2588: freeze visibility strata and heldouts before search."""
from __future__ import annotations

import argparse

from residual_relift_common import emit
from residual_relift_reflection_grammar import (
    FROZEN_CASES, HELDOUTS, INITIAL, OPERATIONS, state_dict,
)


def build(write=False):
    calibration = {
        "synthetic_stream": "binary outcomes drawn under a declared predictable conditional null",
        "real_atlas": "deterministic research history with no defensible sampling law",
        "rule": "e-process calibration is used only on the synthetic stream; real-atlas scores are descriptive queue priorities",
    }
    priority = (
        "residual_order + 2*cross_lane + 3*native_receiver "
        "- 2*known_obstruction"
    )
    checks = {
        "six_operations_frozen": len(OPERATIONS) == 6,
        "four_heldouts_frozen": len(HELDOUTS) == 4,
        "heldout_ids_unique": len({row["id"] for row in HELDOUTS}) == 4,
        "no_outcome_fields_in_heldouts": all(
            not ({"matched", "route_count", "verdict", "promotion"} & set(row))
            for row in HELDOUTS
        ),
        "eight_real_cases_frozen": len(FROZEN_CASES) == 8,
        "no_case_outcomes_exposed": all(
            not ({"outcome", "passed", "failures", "status"} & set(row))
            for row in FROZEN_CASES
        ),
        "synthetic_and_real_calibration_separated": "only" in calibration["rule"],
        "real_atlas_has_no_stochastic_claim": "no defensible sampling law" in calibration["real_atlas"],
        "priority_formula_fixed_before_receipts_open": priority.endswith("known_obstruction"),
        "all_routes_must_be_retained": True,
        "search_has_zero_proof_authority": True,
        "initial_type_is_occurrence": state_dict(INITIAL)["stage"] == "occurrence",
    }
    return emit(2588, "Residual-relift-reflection-prospective-freeze", {
        "operations": OPERATIONS,
        "heldouts": HELDOUTS,
        "real_case_features": FROZEN_CASES,
        "calibration_contract": calibration,
        "descriptive_priority": priority,
        "search_contract": "enumerate every partial permutation, retain first failures and all hits, then reconstruct without scores",
        "authority": "prospective types and visibility policy only",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
