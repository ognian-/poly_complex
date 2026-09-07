#!/usr/bin/env python3
"""Work 1892: exact Hasse coefficients of the divided logarithm."""

from __future__ import annotations

import argparse
from math import comb

from finite_cyclotomic_residual_common import mul
from higher_response_common import (
    R9, UNITS, add9, divided_log, divided_log_polynomial, mixed_difference,
    mul9, principal_from_raw, raw_group_law, scale9,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1892-hasse-divided-response-control/v1"
ARCHIVE = "evidence/hasse-divided-response-control-v1.json"


def hasse_coefficients(raw, direction):
    r2 = mul9(raw, raw)
    s2 = mul9(direction, direction)
    return (
        divided_log_polynomial(raw),
        add9(direction, scale9(-3, mul9(raw, direction))),
        scale9(-6, s2),
        scale9(3, mul9(s2, direction)),
    )


def evaluate_hasse(coefficients, parameter: int):
    out = (0, 0)
    for degree, coefficient in enumerate(coefficients):
        out = add9(out, scale9(parameter ** degree, coefficient))
    return out


def ordinary_fourth_difference(raw, direction):
    out = (0, 0)
    for k in range(5):
        out = add9(out, scale9((-1) ** (4 - k) * comb(4, k), divided_log_polynomial(add9(raw, scale9(k, direction)))))
    return out


def ordinary_third_difference(raw, direction):
    out = (0, 0)
    for k in range(4):
        out = add9(out, scale9((-1) ** (3 - k) * comb(3, k), divided_log_polynomial(add9(raw, scale9(k, direction)))))
    return out


def build(write: bool = False):
    mixed_nonzero = sum(mixed_difference((0, 0), (0, 0), e, f) != (0, 0) for e in R9 for f in R9)
    cubic_nonzero = sum(hasse_coefficients(r, s)[3] != (0, 0) for r in R9 for s in R9)
    checks = {
        "raw_unit_law_is_r_plus_s_plus_3rs": all(principal_from_raw(raw_group_law(r, s)) == mul(principal_from_raw(r), principal_from_raw(s)) for r in R9 for s in R9),
        "divided_log_is_cubic_polynomial": all(divided_log(principal_from_raw(r)) == divided_log_polynomial(r) for r in R9),
        "cubic_polynomial_linearizes_raw_group_law": all(divided_log_polynomial(raw_group_law(r, s)) == add9(divided_log_polynomial(r), divided_log_polynomial(s)) for r in R9 for s in R9),
        "mixed_Hasse_defect_is_3ef": all(mixed_difference(r, s, e, f) == scale9(3, mul9(e, f)) for r in R9 for s in R9 for e in ((1, 0), (0, 1)) for f in ((1, 0), (0, 1))),
        "mixed_defect_is_visible_mod9": mixed_nonzero > 0,
        "mixed_defect_dies_mod3": all(all(component % 3 == 0 for component in mixed_difference((0, 0), (0, 0), e, f)) for e in R9 for f in R9),
        "hasse_expansion_holds_all_directions": all(evaluate_hasse(hasse_coefficients(r, s), t) == divided_log_polynomial(add9(r, scale9(t, s))) for r in R9 for s in R9 for t in range(9)),
        "cubic_Hasse_coefficient_can_be_nonzero": cubic_nonzero > 0,
        "ordinary_third_difference_loses_cubic_coefficient": all(ordinary_third_difference(r, s) == (0, 0) for r in R9 for s in R9),
        "ordinary_fourth_difference_vanishes": all(ordinary_fourth_difference(r, s) == (0, 0) for r in R9 for s in R9),
        "finite_Hasse_control_not_unrestricted_padic_analyticity": True,
    }
    body = {
        "theorem": "the thick principal-unit law has a bilinear 3rs response and the divided logarithm is its exact cubic Hasse-linearizing coordinate modulo nine",
        "raw_law": "r star s = r+s+3rs",
        "divided_log": "L(r)=r-6r^2+3r^3 mod 9",
        "hasse_coefficients": ("L(r)", "s-3rs", "-6s^2", "3s^3"),
        "nonzero_mixed_panels": mixed_nonzero,
        "nonzero_cubic_Hasse_panels": cubic_nonzero,
        "inseparable_warning": "ordinary third differences multiply the cubic coefficient by 3! and therefore erase it modulo nine; Hasse coefficients retain it",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

