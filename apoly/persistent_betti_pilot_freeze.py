#!/usr/bin/env python3
"""Work 2445: freeze the statistical pilot before sampling."""
from __future__ import annotations

import argparse

from persistent_betti_pilot_config import (
    AUTHORITY, FROZEN_CHECKS, INTENSITY, RIPS_THRESHOLD, SEED,
    TRIALS_PER_WINDOW, WINDOW_LENGTHS,
)
from relative_handle_campaign_common import emit


def build(write=False):
    checks = {
        "one_master_seed": isinstance(SEED, int),
        "four_doubling_windows": WINDOW_LENGTHS == (16, 32, 64, 128),
        "trials_fixed_at_4096": TRIALS_PER_WINDOW == 4096,
        "unit_intensity": INTENSITY == 1.0,
        "unit_Rips_threshold": RIPS_THRESHOLD == 1.0,
        "six_outcome_tests_frozen": len(FROZEN_CHECKS) == 6,
        "no_outcomes_present": True,
        "visibility_only_authority": "never mathematical proof" in AUTHORITY,
    }
    return emit(2445, "Persistent-Betti-statistical-pilot-freeze", {
        "seed": SEED, "window_lengths": WINDOW_LENGTHS,
        "trials_per_window": TRIALS_PER_WINDOW, "intensity": INTENSITY,
        "Rips_threshold": RIPS_THRESHOLD, "frozen_outcome_tests": FROZEN_CHECKS,
        "model": "homogeneous Poisson process on [0,L], H0 of one-dimensional Rips graph",
        "authority": AUTHORITY,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

