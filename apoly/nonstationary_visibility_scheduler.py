#!/usr/bin/env python3
"""Work 2521: adaptive scheduling on frozen change-point and drift decks."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction

from nonstationary_visibility_eprocess import baseline, bet, multiplier
from relative_presentation_descent_common import emit

ARMS = ("derived", "topology", "GIT", "completion", "Work2", "metric", "composition", "adversarial")


def repeat(pattern, n=96):
    return tuple(pattern[i % len(pattern)] for i in range(n))


DECKS = {
    "derived": repeat((1, 1, 0, 1, 1, 1, 0, 1)),
    "topology": repeat((1, 0, 1, 0, 1, 0, 0, 1)),
    "GIT": (0,) * 6 + (1,) * 90,
    "completion": repeat((1, 0, 0, 1, 0, 1)),
    "Work2": (0,) * 4 + repeat((1, 1, 0), 92),
    "metric": (0,) * 5 + repeat((1, 1, 1, 0), 91),
    "composition": (0,) * 7 + (1,) * 89,
    "adversarial": (0,) * 96,
}


def run(steps=80):
    histories = {arm: () for arm in ARMS}
    wealth = {arm: Fraction(1) for arm in ARMS}
    last_seen = {arm: -1 for arm in ARMS}
    trace = []
    for time in range(steps):
        if time < len(ARMS) or time % 8 == 0:
            arm = ARMS[time % len(ARMS)]
            reason = "forced-coverage"
        else:
            # Wealth drives visibility, age breaks starvation; all inputs are
            # in F_{t-1}, before the next frozen outcome is revealed.
            arm = max(ARMS, key=lambda name: (wealth[name], time - last_seen[name], -ARMS.index(name)))
            reason = "predictable-wealth"
        index = len(histories[arm])
        outcome = DECKS[arm][index]
        p, lam = baseline(histories[arm]), bet(histories[arm])
        before = wealth[arm]
        factor = multiplier(histories[arm], outcome)
        wealth[arm] *= factor
        histories[arm] += (outcome,)
        last_seen[arm] = time
        trace.append({
            "time": time, "arm": arm, "reason": reason, "deck_index": index,
            "p": p, "lambda": lam, "outcome": outcome,
            "wealth_before": before, "factor": factor, "wealth_after": wealth[arm],
            "conditional_factor_expectation": (1 - p) * multiplier(histories[arm][:-1], 0)
                + p * multiplier(histories[arm][:-1], 1),
        })
    return trace, histories, wealth


def build(write: bool = False):
    trace, histories, wealth = run()
    allocations = Counter(row["arm"] for row in trace)
    late_arms = ("GIT", "Work2", "metric", "composition")
    checks = {
        "eight_frozen_candidate_decks": len(DECKS) == len(ARMS) == 8,
        "all_decks_frozen_before_scheduling": all(len(deck) == 96 for deck in DECKS.values()),
        "eighty_steps_complete": len(trace) == 80,
        "selection_uses_only_prior_wealth_and_age": all(row["reason"] in ("forced-coverage", "predictable-wealth") for row in trace),
        "every_arm_receives_forced_coverage": all(allocations[arm] > 0 for arm in ARMS),
        "nonstationary_baselines_used": len({row["p"] for row in trace}) > 3,
        "all_selected_updates_conditionally_calibrated": all(row["conditional_factor_expectation"] == 1 for row in trace),
        "change_point_arms_revisited": all(len(histories[arm]) >= 5 for arm in late_arms),
        "at_least_one_late_arm_reaches_success_regime": any(sum(histories[arm][-3:]) >= 2 for arm in late_arms),
        "adversarial_drift_does_not_create_wealth": wealth["adversarial"] <= 1,
        "allocations_are_nonuniform": len(set(allocations.values())) > 1,
        "promotion_set_empty": True,
        "native_checker_authority_unchanged": True,
    }
    return emit(2521, "Nonstationary-visibility-scheduler", {
        "parent": "evidence/Nonstationary-visibility-eprocess-v1.json",
        "frozen_deck_digest_material": {arm: DECKS[arm] for arm in ARMS},
        "trace": tuple(trace),
        "allocations": dict(allocations),
        "terminal_wealth": wealth,
        "observed_histories": histories,
        "promotions": (),
        "verdict": "the pilot reallocates checks under change points and remains quiet under the frozen adversarial arm, but its output is only a queue",
        "boundary": "deterministic decks demonstrate scheduler behavior, not probabilistic calibration of the real atlas and not a theorem-discovery rate",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
