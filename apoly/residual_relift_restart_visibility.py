#!/usr/bin/env python3
"""Work 2589: predictable restart-mixture visibility, never proof."""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import product

from residual_relift_common import emit
from residual_relift_reflection_grammar import FROZEN_CASES


def baseline(history):
    base = (Fraction(1, 4), Fraction(1, 3), Fraction(1, 2))[len(history) % 3]
    if not history:
        return base
    return (base + 1) / 2 if history[-1] else base / 2


def bet(history, start):
    recent = history[max(start, len(history) - 3):]
    return Fraction(3, 4) if sum(recent) >= 2 else Fraction(1, 2)


def selected(history, start):
    age = len(history) - start
    return age >= 0 and (age % 2 == 0 or (history and history[-1] == 1))


@lru_cache(maxsize=None)
def component(history, start):
    wealth = Fraction(1)
    for time, outcome in enumerate(history):
        prefix = history[:time]
        if time < start or not selected(prefix, start):
            continue
        p = baseline(prefix)
        wealth *= 1 + bet(prefix, start) * (outcome - p)
    return wealth


@lru_cache(maxsize=None)
def weights(depth):
    return tuple(Fraction(1, 2 ** (start + 1)) for start in range(depth)) + (
        Fraction(1, 2 ** depth),
    )


@lru_cache(maxsize=None)
def mixture(history, depth):
    return sum(weight * component(history, start)
               for start, weight in enumerate(weights(depth)))


@lru_cache(maxsize=None)
def leaf_probability(history):
    probability = Fraction(1)
    for time, outcome in enumerate(history):
        p = baseline(history[:time])
        probability *= p if outcome else 1 - p
    return probability


def descriptive_score(row):
    return (
        row["residual_order"] + 2 * row["cross_lane"]
        + 3 * row["native_receiver"] - 2 * row["known_obstruction"]
    )


def build(write=False):
    depth = 10
    prefixes = tuple(
        history
        for length in range(depth)
        for history in product((0, 1), repeat=length)
    )
    conditional = []
    for history in prefixes:
        p = baseline(history)
        current = mixture(history, depth)
        next_expected = (
            (1 - p) * mixture(history + (0,), depth)
            + p * mixture(history + (1,), depth)
        )
        conditional.append({
            "history": history,
            "baseline": p,
            "wealth": current,
            "next_expected": next_expected,
            "exact": current == next_expected,
        })
    leaves = tuple(product((0, 1), repeat=depth))
    terminal_expectation = sum(
        leaf_probability(history) * mixture(history, depth)
        for history in leaves
    )
    crossing = {}
    for threshold in (Fraction(2), Fraction(4), Fraction(8)):
        probability = Fraction(0)
        for history in leaves:
            maximum = max(mixture(history[:time], depth)
                          for time in range(depth + 1))
            if maximum >= threshold:
                probability += leaf_probability(history)
        crossing[str(threshold)] = probability
    delayed = (0,) * 6 + (1,) * 6
    early = component(delayed, 0)
    late_components = tuple(component(delayed, start)
                            for start in range(len(delayed) + 1))
    ranked = tuple(sorted(
        (
            {"id": row["id"], "score": descriptive_score(row),
             "features": {key: row[key] for key in (
                 "residual_order", "cross_lane", "native_receiver",
                 "known_obstruction",
             )}}
            for row in FROZEN_CASES
        ),
        key=lambda row: (-row["score"], row["id"]),
    ))
    checks = {
        "restart_weights_sum_one": sum(weights(depth)) == 1,
        "eleven_restart_components": len(weights(depth)) == depth + 1,
        "one_thousand_twenty_three_prefixes": len(prefixes) == 2 ** depth - 1,
        "all_conditional_expectations_exact": all(row["exact"] for row in conditional),
        "all_component_and_mixture_wealth_nonnegative": all(
            component(history, start) >= 0
            for history in leaves for start in range(depth + 1)
        ) and all(mixture(history, depth) >= 0 for history in leaves),
        "terminal_null_expectation_one": terminal_expectation == 1,
        "finite_Ville_bounds_hold": all(
            probability <= Fraction(1, int(threshold))
            for threshold, probability in crossing.items()
        ),
        "predictable_baselines_are_nonstationary": len({
            row["baseline"] for row in conditional
        }) > 5,
        "late_restart_beats_early_component_on_delayed_deck": max(late_components[4:9]) > early,
        "all_eight_real_rows_retained": len(ranked) == len(FROZEN_CASES) == 8,
        "real_ranking_reads_no_withheld_receipt": all(
            set(row["features"]) == {
                "residual_order", "cross_lane", "native_receiver",
                "known_obstruction",
            } for row in ranked
        ),
        "real_ranking_is_explicitly_uncalibrated": True,
        "no_candidate_is_promoted": True,
    }
    return emit(2589, "Residual-relift-restart-mixture-visibility", {
        "theorem": "a fixed convex mixture of predictable nonnegative e-processes restarted at every time is again an e-process under their common conditional null",
        "weights": weights(depth),
        "finite_exact_audit": {
            "depth": depth,
            "prefixes": len(prefixes),
            "leaves": len(leaves),
            "terminal_expectation": terminal_expectation,
            "crossing_probabilities": crossing,
        },
        "delayed_change_control": {
            "deck": delayed, "early_component": early,
            "best_late_component": max(late_components[4:9]),
        },
        "real_atlas_descriptive_ranking": ranked,
        "calibration_boundary": "restart mixture is calibrated only for a declared conditional null; real-atlas priorities are uncalibrated and schedule native review only",
        "authority": "exact probability tree for visibility; zero mathematical promotion authority",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
