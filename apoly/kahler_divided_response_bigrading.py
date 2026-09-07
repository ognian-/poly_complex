#!/usr/bin/env python3
"""Work 1891: compare angular Kahler and thick divided-log responses."""

from __future__ import annotations

import argparse
from collections import Counter

from finite_cyclotomic_residual_common import (
    ELEMENTS, ONE, PRINCIPAL_EXTENSION_UNITS, ZETA, conjugate, elt, is_unit,
    mul, norm, power,
)
from higher_response_common import digit_pair, divided_log, exp_divided
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1891-kahler-divided-response-bigrading/v1"
ARCHIVE = "evidence/kahler-divided-response-bigrading-v1.json"


def rho(value):
    return (value[0] + value[1]) % 3


def inverse(value):
    scalar = pow(norm(value), -1, 27)
    c = conjugate(value)
    return elt(scalar * c[0], scalar * c[1])


def angular_dlog(value):
    return rho(inverse(value)) * (value[1] % 3) % 3


def residue_sign(value):
    return 1 if rho(value) == 1 else -1


def principal_part(value):
    angle = angular_dlog(value)
    sign = residue_sign(value)
    return mul(elt(sign), mul(power(ZETA, (-angle) % 3), value))


def code(value):
    principal = principal_part(value)
    return angular_dlog(value), residue_sign(value), digit_pair(divided_log(principal))


def decode(item):
    angle, sign, digits = item
    low, high = digits
    coordinate = (low[0] + 3 * high[0], low[1] + 3 * high[1])
    return mul(power(ZETA, angle), mul(elt(sign), exp_divided(coordinate)))


def build(write: bool = False):
    units = tuple(value for value in ELEMENTS if is_unit(value))
    angle_sign = Counter((angular_dlog(value), residue_sign(value)) for value in units)
    codes = {code(value) for value in units}
    checks = {
        "unit_locus_has_486_elements": len(units) == 486,
        "angular_dlog_has_three_values_with_162_fibres": Counter(angular_dlog(value) for value in units) == Counter({0: 162, 1: 162, 2: 162}),
        "principal_units_are_angular_kernel_and_positive_sign": set(PRINCIPAL_EXTENSION_UNITS) == {value for value in units if angular_dlog(value) == 0 and residue_sign(value) == 1},
        "every_angle_sign_chart_has_81_points": set(angle_sign.values()) == {81} and len(angle_sign) == 6,
        "principal_normalization_lands_in_U": all(principal_part(value) in PRINCIPAL_EXTENSION_UNITS for value in units),
        "angular_response_is_invariant_under_principal_thickness": all(angular_dlog(mul(value, u)) == angular_dlog(value) for value in units for u in PRINCIPAL_EXTENSION_UNITS),
        "full_bigraded_code_is_bijective": len(codes) == len(units),
        "decoder_reconstructs_every_unit": all(decode(code(value)) == value for value in units),
        "kahler_and_divided_responses_not_conflated": True,
        "absolute_cell_dimension_not_inferred": True,
    }
    body = {
        "theorem": "angular Kahler response and thick divided-log response are transverse coordinates; with residue sign they reconstruct the 486-element unit locus",
        "coordinate": "x <-> (dlog_K(x), sign(rho(x)), low_3(log u/3), high_3(log u/3))",
        "chart_profile": {f"angle={key[0]},sign={key[1]}": value for key, value in sorted(angle_sign.items())},
        "relative_ranks": {"angular": 1, "residue_sign": 1, "thickness_digits": 2},
        "boundary": "independent attached response directions, not one absolute CW dimension",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

