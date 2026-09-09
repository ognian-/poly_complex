#!/usr/bin/env python3
"""Work 2517: EML jet gain composes, but condition needs transversality."""
from __future__ import annotations

import argparse
import math

from relative_presentation_descent_common import emit


def eml(x, y):
    if y <= 0:
        raise ValueError("real logarithm guard y>0 failed")
    return math.exp(x) - math.log(y)


def eml_jet(x, dx, y, dy):
    return eml(x, y), math.exp(x) * dx - dy / y


def nested(t):
    inner, dinner = eml_jet(t, 1.0, 1.0, 0.0)
    value, derivative = eml_jet(t, 1.0, inner, dinner)
    outer_row = (math.exp(t), -1.0 / inner)
    inner_column = (1.0, dinner)
    outer_norm = math.hypot(*outer_row)
    inner_norm = math.hypot(*inner_column)
    cosine = derivative / (outer_norm * inner_norm)
    return {
        "t": t, "inner": inner, "value": value, "derivative": derivative,
        "outer_row": outer_row, "inner_column": inner_column,
        "outer_gain": outer_norm, "inner_gain": inner_norm,
        "alignment_cosine": cosine,
        "gain_product": outer_norm * inner_norm,
    }


def build(write: bool = False):
    zero = nested(0.0)
    samples = tuple(nested(t) for t in (-1.0, -0.5, 0.0, 0.5, 1.0))
    checks = {
        "real_log_guards_hold": all(row["inner"] > 0 for row in samples),
        "nested_tree_simplifies_to_exp_t_minus_t": all(abs(row["value"] - (math.exp(row["t"]) - row["t"])) < 1e-12 for row in samples),
        "chain_derivative_is_exp_t_minus_one": all(abs(row["derivative"] - (math.exp(row["t"]) - 1)) < 1e-12 for row in samples),
        "zero_point_inner_jet_is_one_one": abs(zero["inner"] - 1) < 1e-12 and zero["inner_column"] == (1.0, 1.0),
        "zero_point_outer_Jacobian_is_one_minus_one": zero["outer_row"] == (1.0, -1.0),
        "local_factors_have_nonzero_gain": zero["outer_gain"] > 0 and zero["inner_gain"] > 0,
        "composite_derivative_vanishes": abs(zero["derivative"]) < 1e-12,
        "alignment_angle_detects_cancellation": abs(zero["alignment_cosine"]) < 1e-12,
        "operator_gain_submultiplicative": all(abs(row["derivative"]) <= row["gain_product"] + 1e-12 for row in samples),
        "exact_line_factorization_by_angle": all(abs(row["derivative"] - row["gain_product"] * row["alignment_cosine"]) < 1e-12 for row in samples),
        "nonzero_spectrum_condition_not_submultiplicative_at_rank_drop": zero["outer_gain"] > 0 and zero["inner_gain"] > 0 and zero["derivative"] == 0,
        "first_jet_formula_checked": eml_jet(0, 2, 1, 3) == (1.0, -1.0),
    }
    return emit(2517, "EML-jet-transversality", {
        "operation": "E(x,y)=exp(x)-log(y), y>0",
        "first_jet": "E^(1)((x,dx),(y,dy))=(E(x,y), exp(x)dx-dy/y)",
        "hostile_tree": "F(t)=E(t,E(t,1))=exp(t)-t",
        "samples": samples,
        "rank_drop": {
            "point": 0,
            "inner_Jacobian": (1, 1),
            "outer_Jacobian": (1, -1),
            "composite_Jacobian": 0,
        },
        "answer_Q19": "no for nonzero-spectrum condition numbers under domain guards alone; yes for operator gain, and for conditioning after a quantitative transversality guard",
        "corrected_law": "||BA|| <= ||B||||A|| always; a lower singular-value bound also needs im(A) uniformly transverse to ker(B)",
        "new_sidecar": "the alignment angle between an incoming jet image and the next EML kernel",
        "theorem": "EML value domains prevent undefined logarithms but do not prevent differential cancellation; jet composition must retain transversality",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
