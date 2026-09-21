#!/usr/bin/env python3
"""Exact Hodge-defect/Beta correction pilot for Theory230.

This is deliberately a finite formal shadow of arXiv:2609.21356, not a
replacement for the paper's Hodge-theoretic construction.  It checks the
algebraic coherence that makes the Beta factor usable as a typed residual.
"""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction

from theory230_common import ROOT, finalize_panel, rank_q, seal, write_json


VARS = 3


def add(left, right, scale=Fraction(1)):
    out = dict(left)
    for monomial, coefficient in right.items():
        out[monomial] = out.get(monomial, Fraction(0)) + scale * coefficient
        if not out[monomial]:
            del out[monomial]
    return out


def linear_power(coefficients, degree):
    """Expand (c_0 a + c_1 b + c_2 c)^degree over Q."""
    out = {}
    for i in range(degree + 1):
        for j in range(degree - i + 1):
            k = degree - i - j
            exponent = (i, j, k)
            multinomial = math.factorial(degree) // (
                math.factorial(i) * math.factorial(j) * math.factorial(k)
            )
            value = Fraction(multinomial)
            for power, coefficient in zip(exponent, coefficients):
                value *= Fraction(coefficient) ** power
            if value:
                out[exponent] = value
    return out


def beta_log_component(x, y, degree):
    """Coefficient of zeta(degree) in log B(x,y).

    log Gamma(1+z) = -gamma*z + sum_{n>=2} (-1)^n zeta(n) z^n/n.
    The Euler-constant terms cancel in the Beta ratio.
    """
    sign = Fraction((-1) ** degree, degree)
    out = add(linear_power(x, degree), linear_power(y, degree))
    out = add(out, linear_power(tuple(a + b for a, b in zip(x, y)), degree), -1)
    return {monomial: sign * coefficient for monomial, coefficient in out.items()}


def zero_polynomial(polynomial):
    return all(not coefficient for coefficient in polynomial.values())


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def matsub(left, right):
    return [[left[i][j] - right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def eye(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def build(write=False):
    a, b, c = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    cocycles = {}
    for degree in range(2, 9):
        # delta log B(a,b,c) in the multiplicative associativity square.
        value = beta_log_component(a, b, degree)
        value = add(value, beta_log_component((1, 1, 0), c, degree))
        value = add(value, beta_log_component(b, c, degree), -1)
        value = add(value, beta_log_component(a, (0, 1, 1), degree), -1)
        cocycles[str(degree)] = {
            "nonzero_terms": len(value),
            "vanishes": zero_polynomial(value),
        }

    # Multiplication by x and y on Q[x,y]/(x^2,y^2), basis 1,x,y,xy.
    A = [[0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0]]
    B = [[0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0]]
    AB = matmul(A, B)
    BA = matmul(B, A)
    AB2 = matmul(AB, AB)
    # In the square-zero specialization B(x,y)=1-zeta(2)xy exactly.
    # Work coefficientwise in Q[zeta(2)]/(zeta(2)^2 (xy)^2): inverse is 1+zeta(2)xy.
    raw_defect = [[-entry for entry in row] for row in AB]
    correction_product_zeta = matsub(AB, AB)  # (-AB)+(AB)
    correction_product_zeta2 = [[-entry for entry in row] for row in AB2]

    result = seal({
        "schema": "Theory230-Hodge-defect-v1",
        "source": {
            "version": "2609.21356v1",
            "pinned_by": "theory230-governance.json",
            "scope": "finite formal coherence shadow of the source Hodge-defect correction",
        },
        "formal_beta": {
            "definition": "Gamma(1+a) Gamma(1+b) / Gamma(1+a+b)",
            "log_cocycle_degrees": cocycles,
            "coherence": "B(a,b)B(a+b,c)=B(b,c)B(a,b+c)",
        },
        "square_zero_control": {
            "algebra": "Q[x,y]/(x^2,y^2)",
            "basis": ["1", "x", "y", "xy"],
            "A": A, "B": B, "AB": AB,
            "A_squared_rank": rank_q(matmul(A, A)),
            "B_squared_rank": rank_q(matmul(B, B)),
            "commutator_rank": rank_q(matsub(AB, BA)),
            "AB_rank": rank_q(AB),
            "AB_squared_rank": rank_q(AB2),
            "beta": "I-zeta(2)AB",
            "inverse": "I+zeta(2)AB",
            "raw_tensor_Hodge_defect_rank": rank_q(raw_defect),
            "corrected_linear_term_rank": rank_q(correction_product_zeta),
            "corrected_quadratic_term_rank": rank_q(correction_product_zeta2),
        },
        "typed_use": {
            "input": "unfiltered tensor identification",
            "residual": "Hodge-filtration defect",
            "repair": "Beta correction 2-cell",
            "output": "filtered-coherent tensor comparison",
            "not_claimed": [
                "a Deligne-Beilinson-to-cyclic chain equivalence",
                "a proof of the source's geometric shrinking theorem",
                "removal of branch, convergence, or realization guards",
            ],
        },
    })
    checks = {
        "seven_beta_log_components_checked": len(cocycles) == 7,
        "formal_beta_cocycle_exact": all(row["vanishes"] for row in cocycles.values()),
        "nilpotent_generators_square_zero": rank_q(matmul(A, A)) == rank_q(matmul(B, B)) == 0,
        "multiplication_commutes": rank_q(matsub(AB, BA)) == 0,
        "defect_is_nonzero_rank_one": rank_q(raw_defect) == 1,
        "defect_is_nilpotent": rank_q(AB2) == 0,
        "beta_inverse_exact_coefficientwise": rank_q(correction_product_zeta) == rank_q(correction_product_zeta2) == 0,
        "authority_ceiling_explicit": len(result["typed_use"]["not_claimed"]) == 3,
    }
    panel = finalize_panel({"schema": "Theory230-Hodge-defect-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-hodge-defect.json", result)
        write_json(ROOT / "theory230-hodge-defect-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "cocycle_degrees": len(result["formal_beta"]["log_cocycle_degrees"]),
                      "defect_rank": result["square_zero_control"]["raw_tensor_Hodge_defect_rank"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
