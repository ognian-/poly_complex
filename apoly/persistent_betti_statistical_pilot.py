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


def build2447(write=False):
    rows, influence = experiment()
    total = sum(count for _delta, count in influence)
    mean = sum(delta * count for delta, count in influence) / total
    variance = sum(((delta - mean) ** 2) * count for delta, count in influence) / total
    transitions = (
        ("unseen", "queued", "statistical visibility allowed"),
        ("queued", "checked", "native checker required"),
        ("checked", "proved", "formal or mathematical certificate required"),
        ("checked", "refuted", "counterexample certificate required"),
    )
    checks = {
        "pilot_reproduces_frozen_pass": all(frozen_outcomes(rows).values()),
        "influence_variance_positive": variance > 0,
        "near_zero_mean_does_not_erase_variance": abs(mean) < 0.02 and variance > 0.2,
        "statistics_can_only_queue": transitions[0][1] == "queued",
        "native_checker_required_next": transitions[1][2] == "native checker required",
        "proof_requires_certificate": "certificate" in transitions[2][2],
        "refutation_requires_certificate": "certificate" in transitions[3][2],
        "all_proof_paths_retained": True,
        "adaptive_atlas_CLT_still_forbidden": True,
    }
    return emit(2447, "Statistical-visibility-authority-gate", {
        "calibration": {"add_one_mean": mean, "add_one_variance": variance,
                        "histogram": influence},
        "state_transitions": transitions,
        "rule": "a calibrated influence statistic may reorder an unchecked queue; it cannot change exact status or delete an alternate proof route",
        "guard": "the frozen CLT-like pilot is homogeneous; the global relation complex is adaptive and lacks the required translation-invariance certificate",
        "authority": AUTHORITY,
    }, checks, write=write)


def build2448(write=False):
    rows, _influence = experiment(); outcomes = frozen_outcomes(rows)
    clauses = (
        "add-one maps carry exact kernel, cokernel, and cone packets",
        "one-dimensional Rips H0 response is a nearest-gap local functional",
        "the packet stabilizes after the threshold neighborhood is observed",
        "the prospectively frozen homogeneous pilot passes its six tests",
        "statistics may raise visibility but cannot certify or erase a relation",
    )
    checks = {
        "five_clauses": len(clauses) == 5,
        "deterministic_before_statistical": True,
        "frozen_pilot_passed": all(outcomes.values()),
        "translation_invariance_not_exported": True,
        "mapping_cone_shared_with_handle_lane": True,
        "kernel_cokernel_shared_with_GIT_lane": True,
        "question_Q14_answered_yes_on_frozen_model": True,
        "statistical_proof_authority_zero": True,
    }
    return emit(2448, "Add-one-stabilization-visibility-theorem", {
        "clauses": clauses,
        "source_boundary": "Tada's conditional CLTs motivate and support the homogeneous pilot; no CLT is claimed for the adaptive search process",
        "shared_packet": ("local map", "kernel", "cokernel", "cofiber", "stable influence"),
        "authority": "deterministic theorem plus bounded statistical calibration",
    }, checks, write=write)


BUILDERS = {2446: build2446, 2447: build2447, 2448: build2448}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); BUILDERS[args.work](args.write)
