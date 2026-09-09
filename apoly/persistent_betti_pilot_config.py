"""Prospectively frozen configuration for Work 2445.

No simulation outcome belongs in this module.  Work 2446 imports it unchanged.
"""

SEED = 260906510
WINDOW_LENGTHS = (16, 32, 64, 128)
TRIALS_PER_WINDOW = 4096
INTENSITY = 1.0
RIPS_THRESHOLD = 1.0

FROZEN_CHECKS = {
    "positive_variance_every_window": True,
    "final_abs_skew_at_most": 0.20,
    "final_abs_excess_kurtosis_at_most": 0.30,
    "final_KS_at_most": 0.10,
    "final_abs_skew_below_initial": True,
    "final_KS_below_initial": True,
}

AUTHORITY = "visibility calibration only; never mathematical proof"

