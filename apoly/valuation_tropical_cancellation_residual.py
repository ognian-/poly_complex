#!/usr/bin/env python3
"""Work 2224: exact valuation laws and a strict cancellation residual."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import (
    add, constant, leading_support, mul, newton_support, power, scale,
    valuation, variables,
)

IDENTIFIER = "Coh_poly/work2224-valuation-tropical-cancellation/v1"
ARCHIVE = "evidence/Valuation-tropical-cancellation-v1.json"


def build(write: bool = False):
    x, y = variables(2); one = constant(2, 1)
    family = (
        one, x, y, add(x, y), add(power(x, 2), y),
        add(mul(x, y), scale(2, one)), add(scale(-1, x), y, one),
    )
    weights = ((1, 1), (2, 1), (1, 3), (Fraction(3, 2), Fraction(2, 3)))
    product_law = all(
        valuation(mul(p, q), a) == valuation(p, a) + valuation(q, a)
        for a in weights for p in family for q in family
    )
    sum_law = all(
        not add(p, q) or valuation(add(p, q), a) >= min(valuation(p, a), valuation(q, a))
        for a in weights for p in family for q in family
    )
    p, q, a = add(x, y), add(scale(-1, x), scale(-1, y), one), (2, 1)
    gap = valuation(add(p, q), a) - min(valuation(p, a), valuation(q, a))
    checks = {
        "nonzero_constants_have_valuation_zero": all(valuation(constant(2, c), a) == 0 for c in (-3, -1, 1, 7) for a in weights),
        "multiplication_law_on_full_finite_family": product_law,
        "ultrametric_sum_inequality_on_full_family": sum_law,
        "strict_cancellation_witness": gap == 2,
        "cancelled_sum_is_constant_one": add(p, q) == one,
        "leading_faces_of_inputs_match": leading_support(p, a) == leading_support(q, a) == ((1, 0),),
        "Newton_support_retains_lower_terms": len(newton_support(q)) == 3,
        "tropical_minimum_alone_is_not_exact": valuation(add(p, q), a) != min(valuation(p, a), valuation(q, a)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteMonomialValuationWithCancellationResidual",
        "tested_products": len(weights) * len(family) ** 2,
        "tested_sums": len(weights) * len(family) ** 2,
        "strict_witness": {"nu_P": str(valuation(p, a)), "nu_Q": str(valuation(q, a)),
                           "nu_sum": str(valuation(add(p, q), a)), "kappa": str(gap)},
        "semantic_layers": ("Newton support", "leading face", "valuation", "cancellation residual"),
        "authority": "exact bounded rational polynomial family",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

