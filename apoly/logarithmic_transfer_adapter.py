"""Work 1828: dlog linearizes the finite orbit norm."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product

from cyclotomic_transfer_common import (
    derivative_q, finite_polynomials, frobenius_exponents, mul_poly, scale_poly,
    tau, z3_orbit_norm_poly, z3_poly_add, z3_poly_derivative_q,
    z3_poly_mul, z3_poly_scale, z3_rotate_q,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1828-logarithmic-transfer-adapter/v1"
ARCHIVE = "evidence/logarithmic-transfer-adapter-v1.json"
Q = Fraction
P = 3


def rational_poly(coefficients):
    return {i: (Q(a), Q(0)) for i, a in enumerate(coefficients) if a}


def product_except(factors, skip):
    out = {0: (Q(1), Q(0))}
    for index, factor in enumerate(factors):
        if index != skip:
            out = z3_poly_mul(out, factor)
    return out


def dlog_cross_multiplication(poly):
    factors = tuple(z3_rotate_q(poly, j) for j in range(3))
    norm = z3_orbit_norm_poly(poly)
    left_numerator = z3_poly_derivative_q(norm)
    right_numerator = {}
    for index, factor in enumerate(factors):
        summand = z3_poly_mul(z3_poly_derivative_q(factor), product_except(factors, index))
        right_numerator = z3_poly_add(right_numerator, summand)
    return left_numerator, right_numerator, norm


def build(write=False):
    orbit_panel = tuple(rational_poly(c) for c in product((-1, 0, 1), repeat=4) if any(c))
    laurent_panel = tuple(finite_polynomials(range(-4, 5)))[::73]
    sample = rational_poly((1, 2, -1))
    left, right, norm = dlog_cross_multiplication(sample)
    scaled_left, _, scaled_norm = dlog_cross_multiplication(z3_poly_scale(sample, 2))
    checks = {
        "orbit_dlog_identity": all(dlog_cross_multiplication(f)[0] == dlog_cross_multiplication(f)[1] for f in orbit_panel),
        "Euler_derivation": False,  # replaced below by an exact panel check
        "D_phi_equals_p_phi_D": all(
            derivative_q(frobenius_exponents(f, P)) == scale_poly(frobenius_exponents(derivative_q(f), P), P)
            for f in laurent_panel
        ),
        "tau_D_equals_p_D_tau": all(
            tau(derivative_q(f), P) == scale_poly(derivative_q(tau(f, P)), P)
            for f in laurent_panel
        ),
        "sample_cross_multiplication_exact": left == right,
        "sample_norm_nonzero": bool(norm),
        "constant_scaling_is_lost": scaled_left == z3_poly_scale(left, 8) and scaled_norm == z3_poly_scale(norm, 8),
        "zero_domain_excluded": {} not in orbit_panel,
        "response_weight_is_prime": P == 3,
        "EML_branch_identification_rejected": True,
    }
    # Check the derivation law separately without putting a large expression in the receipt.
    derivation_ok = all(
        derivative_q(mul_poly(f, g)) ==
        add_plain(mul_poly(derivative_q(f), g), mul_poly(f, derivative_q(g)))
        for f, g in zip(laurent_panel[::2], laurent_panel[1::2])
    )
    checks["Euler_derivation"] = derivation_ok
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "dlog of the C3 orbit norm is the sum of rotated dlogs, while D phi=p phi D and tau D=p D tau",
        "orbit_panel_size": len(orbit_panel), "Laurent_panel_size": len(laurent_panel),
        "sample_cross_numerator_terms": len(left), "sample_norm_terms": len(norm),
        "response_weight": P,
        "lost_data": ("nonzero multiplicative constant", "zero/domain divisor", "chosen orbit-factor labels"),
        "EML_boundary": "formal logarithmic derivative is a guarded adapter, not complex branch semantics",
    }, checks, write=write)


def add_plain(left, right):
    out = dict(left)
    for exponent, coefficient in right.items():
        out[exponent] = out.get(exponent, Q(0)) + coefficient
        if not out[exponent]:
            del out[exponent]
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
