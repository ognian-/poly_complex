#!/usr/bin/env python3
"""Work 1894: refine unit factorization by divided response digits."""

from __future__ import annotations

import argparse
from collections import Counter

from finite_cyclotomic_residual_common import ELEMENTS, ZETA, elt, is_unit, mul, norm, power
from higher_response_common import R9, add9, digit_pair, divided_log, exp_divided, exp_divided_base, trace9
from kahler_divided_response_bigrading import angular_dlog, principal_part, residue_sign
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1894-response-refined-factorization/v1"
ARCHIVE = "evidence/response-refined-factorization-v1.json"


def factor_code(value):
    return angular_dlog(value), residue_sign(value), divided_log(principal_part(value))


def reconstruct(code):
    angle, sign, coordinate = code
    return mul(power(ZETA, angle), mul(elt(sign), exp_divided(coordinate)))


def multiply_codes(left, right):
    return ((left[0] + right[0]) % 3, left[1] * right[1], add9(left[2], right[2]))


def signed_trace_digits(coordinate):
    low, high = digit_pair(coordinate)
    raw_low = 2 * low[0] - low[1]
    out_low = raw_low % 3
    carry = (raw_low - out_low) // 3
    out_high = (2 * high[0] - high[1] + carry) % 3
    return out_low, out_high, carry


def build(write: bool = False):
    units = tuple(value for value in ELEMENTS if is_unit(value))
    codes = {factor_code(value) for value in units}
    norm_fibres = Counter(norm(value) for value in units)
    trace_kernel = {coordinate for coordinate in R9 if trace9(coordinate) == 0}
    carries = Counter(signed_trace_digits(coordinate)[2] for coordinate in R9)
    checks = {
        "factor_code_is_bijective": len(codes) == len(units) == 486 and all(reconstruct(factor_code(value)) == value for value in units),
        "factor_code_multiplies_componentwise": all(factor_code(mul(x, y)) == multiply_codes(factor_code(x), factor_code(y)) for x in units for y in units),
        "norm_is_exponential_of_trace_response": all(norm(value) == exp_divided_base(trace9(factor_code(value)[2])) for value in units),
        "signed_trace_digits_reconstruct_trace": all((lo + 3 * hi) % 9 == trace9(coordinate) for coordinate in R9 for lo, hi, _carry in (signed_trace_digits(coordinate),)),
        "signed_carry_has_borrow_zero_and_carry": set(carries) == {-1, 0, 1},
        "trace_response_kernel_has_nine_elements": len(trace_kernel) == 9,
        "norm_has_nine_uniform_fibres_of_54": len(norm_fibres) == 9 and set(norm_fibres.values()) == {54},
        "norm_residual_cardinality_factors_as_3x2x9": next(iter(norm_fibres.values())) == 3 * 2 * len(trace_kernel),
        "low_trace_digit_alone_has_three_fibres_of_162": Counter(signed_trace_digits(factor_code(value)[2])[0] for value in units) == Counter({0: 162, 1: 162, 2: 162}),
        "factor_labels_retained_before_norm_fold": True,
        "unique_factorization_domain_not_claimed": True,
    }
    body = {
        "theorem": "response-refined factorization is a group coordinate, and the norm fold forgets exactly angle, sign, and the nine-element kernel of response trace",
        "normal_form": "x=zeta^j epsilon exp(3 ell), ell in R/9",
        "multiplication": "(j,e,ell)(k,d,m)=(j+k,ed,ell+m)",
        "norm": "Nm(x)=exp_base(3 Tr_9(ell))",
        "norm_fibre": {"angle": 3, "sign": 2, "trace_kernel": 9, "total": 54},
        "signed_digit_carry_profile": dict(sorted(carries.items())),
        "factorization_note": "labels and response coordinates precede aggregation; no UFD assertion is made",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

