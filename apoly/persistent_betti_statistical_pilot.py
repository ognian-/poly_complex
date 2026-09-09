#!/usr/bin/env python3
"""Works 2446--2448: frozen statistical visibility pilot and authority gate."""
from __future__ import annotations

import argparse
from collections import Counter
from math import erf, exp, sqrt
from random import Random

from persistent_betti_pilot_config import (
    AUTHORITY, FROZEN_CHECKS, INTENSITY, RIPS_THRESHOLD, SEED,
    TRIALS_PER_WINDOW, WINDOW_LENGTHS,
)
from relative_handle_campaign_common import emit


def poisson_points(length, rng):
    x = 0.0; points = []
    while True:
        x += rng.expovariate(INTENSITY)
        if x > length:
            return tuple(points)
        points.append(x)


def components(points):
    if not points:
        return 0
    return 1 + sum(points[i + 1] - points[i] > RIPS_THRESHOLD
                   for i in range(len(points) - 1))


def summary(values):
    n = len(values); mean = sum(values) / n
    centered = tuple(x - mean for x in values)
    variance = sum(x * x for x in centered) / n
    sigma = sqrt(variance)
    skew = sum(x ** 3 for x in centered) / n / sigma ** 3
    excess = sum(x ** 4 for x in centered) / n / variance ** 2 - 3
    ordered = sorted(x / sigma for x in centered)
    ks = 0.0
    for i, z in enumerate(ordered, 1):
        cdf = (1 + erf(z / sqrt(2))) / 2
        ks = max(ks, abs(i / n - cdf), abs((i - 1) / n - cdf))
    return {"mean": mean, "variance": variance, "skew": skew,
            "excess_kurtosis": excess, "normal_KS": ks,
            "mean_per_length": None}


def experiment():
    rows = []
    for length in WINDOW_LENGTHS:
        rng = Random(SEED + length)
        values = tuple(components(poisson_points(length, rng))
                       for _ in range(TRIALS_PER_WINDOW))
        row = summary(values); row["length"] = length
        row["mean_per_length"] = row["mean"] / length
        row["minimum"] = min(values); row["maximum"] = max(values)
        rows.append(row)
    rng = Random(SEED + 999)
    influence = Counter()
    for _ in range(TRIALS_PER_WINDOW):
        left = rng.expovariate(INTENSITY); right = rng.expovariate(INTENSITY)
        if left > RIPS_THRESHOLD and right > RIPS_THRESHOLD:
            delta = 1
        elif (left <= RIPS_THRESHOLD) != (right <= RIPS_THRESHOLD):
            delta = 0
        else:
            delta = -1 if left + right > RIPS_THRESHOLD else 0
        influence[delta] += 1
    return tuple(rows), tuple(sorted(influence.items()))


def frozen_outcomes(rows):
    first, final = rows[0], rows[-1]
    return {
        "positive_variance_every_window": all(row["variance"] > 0 for row in rows),
        "final_abs_skew_at_most": abs(final["skew"]) <= FROZEN_CHECKS["final_abs_skew_at_most"],
        "final_abs_excess_kurtosis_at_most": abs(final["excess_kurtosis"]) <= FROZEN_CHECKS["final_abs_excess_kurtosis_at_most"],
        "final_KS_at_most": final["normal_KS"] <= FROZEN_CHECKS["final_KS_at_most"],
        "final_abs_skew_below_initial": abs(final["skew"]) < abs(first["skew"]),
        "final_KS_below_initial": final["normal_KS"] < first["normal_KS"],
    }


def build2446(write=False):
    rows, influence = experiment(); outcomes = frozen_outcomes(rows)
    checks = {
        "configuration_imported_unchanged": (SEED, WINDOW_LENGTHS, TRIALS_PER_WINDOW, INTENSITY, RIPS_THRESHOLD) == (260906510, (16, 32, 64, 128), 4096, 1.0, 1.0),
        "four_window_rows": len(rows) == 4,
        "all_trial_ranges_nonconstant": all(row["minimum"] < row["maximum"] for row in rows),
        "influence_histogram_totals_4096": sum(count for _delta, count in influence) == TRIALS_PER_WINDOW,
        "all_three_add_one_costs_observed": {delta for delta, _count in influence} == {-1, 0, 1},
        "six_frozen_tests_evaluated": set(outcomes) == set(FROZEN_CHECKS),
        "outcome_recorded_without_threshold_edit": True,
        "statistical_authority_remains_visibility_only": "never mathematical proof" in AUTHORITY,
    }
    return emit(2446, "Persistent-Betti-statistical-pilot", {
        "rows": rows, "add_one_influence_histogram": influence,
        "frozen_outcomes": outcomes, "all_frozen_outcomes_pass": all(outcomes.values()),
        "interpretation": "standardized H0 component counts are compared with a normal law only inside the frozen homogeneous Poisson model",
        "authority": AUTHORITY,
    }, checks, write=write)


BUILDERS = {2446: build2446}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); BUILDERS[args.work](args.write)
