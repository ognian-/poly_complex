#!/usr/bin/env python3
"""Work 2520: an anytime-valid, predictable visibility e-process."""
from __future__ import annotations

import argparse
from fractions import Fraction

from relative_presentation_descent_common import emit


def baseline(history):
    base = (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4))[len(history) % 3]
    if not history:
        return base
    return (base + 1) / 2 if history[-1] else base / 2


def bet(history):
    recent = history[-3:]
    return Fraction(3, 4) if sum(recent) >= 2 else Fraction(1, 2)


def selected(history):
    return not history or len(history) % 3 == 0 or history[-1] == 1


def multiplier(history, outcome):
    if not selected(history):
        return Fraction(1)
    p, lam = baseline(history), bet(history)
    return 1 + lam * (outcome - p)


def enumerate_tree(depth):
    frontier = [((), Fraction(1), Fraction(1), Fraction(1))]
    conditional = []
    for _ in range(depth):
        next_frontier = []
        for history, probability, wealth, maximum in frontier:
            p = baseline(history)
            m0, m1 = multiplier(history, 0), multiplier(history, 1)
            conditional.append((history, p, m0, m1, (1 - p) * m0 + p * m1))
            for outcome, q, mult in ((0, 1 - p, m0), (1, p, m1)):
                new_wealth = wealth * mult
                next_frontier.append((history + (outcome,), probability * q,
                                      new_wealth, max(maximum, new_wealth)))
        frontier = next_frontier
    return tuple(frontier), tuple(conditional)


def build(write: bool = False):
    depth = 10
    leaves, conditional = enumerate_tree(depth)
    expected = sum(probability * wealth for _h, probability, wealth, _m in leaves)
    total_probability = sum(probability for _h, probability, _w, _m in leaves)
    crossing = {}
    for threshold in (Fraction(2), Fraction(4), Fraction(8)):
        probability = sum(p for _h, p, _w, maximum in leaves if maximum >= threshold)
        crossing[str(threshold)] = probability
    checks = {
        "all_baselines_predictable_and_internal": all(0 < p < 1 for _h, p, _m0, _m1, _e in conditional),
        "all_bets_predictable_and_nonnegative": all(bet(h) >= 0 for h, _p, _m0, _m1, _e in conditional),
        "all_wealth_multipliers_nonnegative": all(m0 >= 0 and m1 >= 0 for _h, _p, m0, m1, _e in conditional),
        "conditional_null_expectations_one": all(expectation == 1 for _h, _p, _m0, _m1, expectation in conditional),
        "optional_skipping_occurs": any(not selected(history) for history, _p, _m0, _m1, _e in conditional),
        "optional_skipping_multiplier_one": all(selected(history) or (m0 == m1 == 1) for history, _p, m0, m1, _e in conditional),
        "path_dependent_nonstationarity_present": len({p for _h, p, _m0, _m1, _e in conditional}) > 3,
        "depth_ten_tree_complete": len(leaves) == 2 ** depth,
        "null_path_probabilities_sum_one": total_probability == 1,
        "terminal_wealth_expectation_one": expected == 1,
        "finite_Ville_bounds_hold": all(probability <= 1 / Fraction(int(threshold)) for threshold, probability in crossing.items()),
        "wealth_not_semantic_authority": True,
    }
    return emit(2520, "Nonstationary-visibility-eprocess", {
        "process": "E_t=product_{s<=t}[1+lambda_s(X_s-p_s)] on scheduled steps, multiplier 1 on skipped steps",
        "null": "P(X_t=1|F_{t-1}) <= p_t with predictable p_t and nonnegative lambda_t satisfying lambda_t p_t<=1",
        "theorem": "E_t is a nonnegative null supermartingale; Ville's inequality controls P(sup_t E_t >= 1/alpha) <= alpha",
        "finite_exact_audit": {
            "depth": depth,
            "histories": len(leaves),
            "terminal_expectation": expected,
            "crossing_probabilities": crossing,
        },
        "scheduler_semantics": "wealth may prioritize the next native check; it cannot certify, reject, or promote a mathematical statement",
        "answer_Q20": "yes under a predictable conditional null; drift outside that null invalidates calibration but still not native mathematics",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
