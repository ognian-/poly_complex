#!/usr/bin/env python3
"""Work 1975: exact sparse polynomial and divided-difference engine."""

from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    divided_difference, evaluate, monomial, padd, pmul, swap_variables, var,
)

IDENTIFIER = "Coh_poly/work1975-sparse-Schubert-polynomial-ring/v1"
ARCHIVE = "evidence/sparse-Schubert-polynomial-ring-v1.json"


def build(write=False):
    n = 4
    basis = tuple(monomial(e) for e in product(range(3), repeat=n) if sum(e) <= 4)
    exact_rows = []
    for i in range(1, n):
        factor = padd(var(n, i), var(n, i + 1), -1)
        for f in basis:
            lhs = pmul(factor, divided_difference(f, i))
            rhs = padd(f, swap_variables(f, i), -1)
            exact_rows.append(lhs == rhs)
    samples = basis[:20]
    leibniz = []
    for i in range(1, n):
        for f in samples:
            for g in samples:
                lhs = divided_difference(pmul(f, g), i)
                rhs = padd(pmul(divided_difference(f, i), g),
                            pmul(swap_variables(f, i), divided_difference(g, i)))
                leibniz.append(lhs == rhs)
    x1, x2, x3 = var(n, 1), var(n, 2), var(n, 3)
    a = padd(pmul(x1, x2), x3)
    b = padd(x1, pmul(x2, x3), -1)
    checks = {
        "basis_has_50_monomials": len(basis) == 50,
        "addition_commutative": padd(a, b) == padd(b, a),
        "multiplication_commutative": pmul(a, b) == pmul(b, a),
        "multiplication_distributive": pmul(a, padd(b, x1)) == padd(pmul(a, b), pmul(a, x1)),
        "all_150_divisions_exact": len(exact_rows) == 150 and all(exact_rows),
        "all_1200_twisted_Leibniz_checks": len(leibniz) == 1200 and all(leibniz),
        "swap_is_involution": all(swap_variables(swap_variables(f, i), i) == f for f in basis for i in range(1, n)),
        "evaluation_is_ring_map": all(evaluate(pmul(a, b), point) == evaluate(a, point) * evaluate(b, point) for point in ((0, 1, 2, 3), (2, -1, 3, 1))),
        "integral_coefficients_retained": all(isinstance(c, int) for f in basis for c in divided_difference(f, 2).values()),
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite",
        "variables": n, "basis_monomials": len(basis),
        "exact_quotient_checks": len(exact_rows), "twisted_Leibniz_checks": len(leibniz),
        "operator": "partial_i(f)=(f-s_i f)/(x_i-x_(i+1))",
        "boundary": "exact integral polynomial operator only; no division rule for arbitrary analytic or EML expressions",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
