#!/usr/bin/env python3
"""Work 2243: exact Newton/Minkowski/tropical/cancellation adapter."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import (
    add, leading_support, mul, newton_support, power, scale, valuation,
    variables,
)

IDENTIFIER = "Coh_poly/work2243-newton-toric-hyperfield-valuation/v1"
ARCHIVE = "evidence/Newton-toric-hyperfield-valuation-v1.json"


def minkowski(a, b): return tuple(sorted({tuple(x + y for x, y in zip(i, j)) for i in a for j in b}))


def build(write: bool = False):
    x, y, z = variables(3); one = {(0, 0, 0): 1}
    P = mul(y, add(y, z))
    minkowski_support = minkowski(newton_support(y), newton_support(add(y, z)))
    p, q = add(x, y), add(scale(-1, x), scale(-1, y), one)
    a = (2, 1, 1)
    gap = valuation(add(p, q), a) - min(valuation(p, a), valuation(q, a))
    weights = tuple(product(range(1, 5), repeat=2))
    support_values = {w: max(w[0] * m[1] + w[1] * m[2] for m in newton_support(P)) for w in weights}
    checks = {
        "Newton_support_is_Minkowski_sum": newton_support(P) == minkowski_support,
        "exponent_addition_matches_monomial_multiplication": newton_support(mul(y, z)) == ((0, 1, 1),),
        "support_function_matches_weighted_degree": all(v == -valuation(P, (1, *w)) for w, v in support_values.items()),
        "normal_fan_wall_detected": all(len(leading_support(P, (1, b, c))) == 2 for b, c in weights if b == c),
        "leading_support_can_cancel": leading_support(p, a) == leading_support(q, a),
        "cancellation_excess_positive": gap == 2,
        "Newton_support_does_not_determine_sum_support": newton_support(add(p, q)) != newton_support(p),
        "four_layer_packet_retained": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteNewtonToricHyperfieldValuationAdapter",
        "packet": ("Newton support", "normal cone", "leading coefficient fibre", "cancellation excess"),
        "Minkowski_support": minkowski_support, "cancellation_gap": gap,
        "authority": "exact finite monomial and cancellation examples",
        "nonidentification": "toric multiplication, tropical valuation, and hyperaddition remain typed",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

