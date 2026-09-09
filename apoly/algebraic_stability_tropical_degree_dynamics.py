#!/usr/bin/env python3
"""Work 2240: Hénon stability and triangular hostile degree dynamics."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import add, compose, degree, leading_support, power, scale, variables

IDENTIFIER = "Coh_poly/work2240-algebraic-stability-tropical-degree/v1"
ARCHIVE = "evidence/Algebraic-stability-tropical-degree-v1.json"


def iterates(mapping, count):
    current = variables(len(mapping)); out = []
    for _ in range(count):
        current = compose(mapping, current); out.append(current)
    return tuple(out)


def build(write: bool = False):
    x, y = variables(2)
    H = (y, add(power(y, 2), scale(-1, x)))
    Hi = (add(power(x, 2), scale(-1, y)), x)
    T = (add(x, power(y, 2)), y)
    hs, ts = iterates(H, 6), iterates(T, 6)
    hdegrees = tuple(tuple(degree(p) for p in f) for f in hs)
    tdegrees = tuple(tuple(degree(p) for p in f) for f in ts)
    predicted = tuple((2 ** (n - 1), 2 ** n) for n in range(1, 7))
    checks = {
        "Henon_inverse_exact": compose(H, Hi) == (x, y) and compose(Hi, H) == (x, y),
        "six_Henon_degree_pairs_follow_recurrence": hdegrees == predicted,
        "degree_of_Hn_is_two_power_n": tuple(max(d) for d in hdegrees) == tuple(2 ** n for n in range(1, 7)),
        "strict_recurrence_condition_persists": all(2 * a >= b for a, b in hdegrees),
        "leading_support_at_sixth_iterate_nonempty": all(leading_support(p, (1, 1)) for p in hs[-1]),
        "triangular_iterates_remain_degree_two": all(max(d) == 2 for d in tdegrees),
        "first_degree_does_not_certify_stability": max(hdegrees[0]) == max(tdegrees[0]) == 2 and hdegrees[1] != tdegrees[1],
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "HenonTropicalDegreeStability",
        "map": "(x,y)->(y,y^2-x)", "degree_recurrence": "(a,b)->(b,2b)",
        "Henon_degree_pairs": hdegrees, "triangular_degree_pairs": tdegrees,
        "dynamic_degrees": {"Henon": 2, "triangular": 1},
        "authority": "general induction for displayed maps plus six exact expansions",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

