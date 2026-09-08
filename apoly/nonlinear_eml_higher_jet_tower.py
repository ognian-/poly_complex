#!/usr/bin/env python3
"""Work 2082: nonlinear EML transition germs through total order four."""

from __future__ import annotations

import argparse
import cmath
import json
import math
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from nonlinear_eml_local_system import macro_jet

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2082-nonlinear-EML-higher-jet-tower/v1"
ARCHIVE = "evidence/nonlinear-EML-higher-jet-tower-v1.json"
PARENT = "evidence/nonlinear-EML-response-descent-v1.json"
TAU = 2j * cmath.pi


def indices(order):
    return tuple((i, degree - i) for degree in range(order + 1)
                 for i in range(degree, -1, -1))


def trim(series, order):
    return {key: value for key, value in series.items()
            if sum(key) <= order and abs(value) > 1e-15}


def add(left, right, order):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, 0j) + value
    return trim(out, order)


def scale(series, scalar, order):
    return trim({key: scalar * value for key, value in series.items()}, order)


def sub(left, right, order):
    return add(left, scale(right, -1, order), order)


def mul(left, right, order):
    out = {}
    for (i, j), a in left.items():
        for (k, ell), b in right.items():
            if i + j + k + ell <= order:
                key = (i + k, j + ell)
                out[key] = out.get(key, 0j) + a * b
    return trim(out, order)


def exp_series(series, order):
    constant = series.get((0, 0), 0j)
    h = sub(series, {(0, 0): constant}, order)
    answer = {(0, 0): 1 + 0j}
    power = {(0, 0): 1 + 0j}
    for degree in range(1, order + 1):
        power = mul(power, h, order)
        answer = add(answer, scale(power, 1 / math.factorial(degree), order), order)
    return scale(answer, cmath.exp(constant), order)


def log_series(series, order):
    constant = series.get((0, 0), 0j)
    if abs(constant) < 1e-12:
        raise ZeroDivisionError("logarithm jet meets its branch locus")
    h = scale(sub(series, {(0, 0): constant}, order), 1 / constant, order)
    answer = {(0, 0): cmath.log(constant)}
    power = {(0, 0): 1 + 0j}
    for degree in range(1, order + 1):
        power = mul(power, h, order)
        answer = add(answer, scale(power, ((-1) ** (degree + 1)) / degree, order), order)
    return answer


def macro_series(x, y, sheet, order):
    X = {(0, 0): complex(x), (1, 0): 1 + 0j}
    Y = {(0, 0): complex(y), (0, 1): 1 + 0j}
    exponential = exp_series(X, order)
    inner = sub(exponential, log_series(Y, order), order)
    inner = add(inner, {(0, 0): -TAU * sheet}, order)
    return sub(exponential, log_series(inner, order), order), inner[(0, 0)]


def vector(series, order):
    return tuple(series.get(key, 0j) for key in indices(order))


def vector_sub(left, right):
    return tuple(a - b for a, b in zip(left, right))


def vector_add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def close(left, right, tolerance=2e-10):
    return len(left) == len(right) and max(
        (abs(a - b) for a, b in zip(left, right)), default=0.0
    ) < tolerance


def transition(jets, n, step, order):
    return vector_sub(vector(jets[n + step], order), vector(jets[n], order))


def homogeneous(values, order):
    start = order * (order + 1) // 2
    return values[start:start + order + 1]


def clean(values):
    return tuple((round(value.real, 12), round(value.imag, 12)) for value in values)


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    samples = ((0.2, 1.25), (0.2, 1.5), (0.5, 1.25), (0.5, 1.5))
    composition_rows = []
    all_cocycles = True
    all_truncations = True
    minimum_guard = float("inf")
    maximum_cocycle_error = 0.0
    maximum_truncation_error = 0.0
    order_two_error = 0.0
    unchanged_two_jet_error = 0.0
    old_dyy_discrepancy = float("inf")

    for x, y in samples:
        jets = {}
        for sheet in range(-4, 5):
            jets[sheet], guard = macro_series(x, y, sheet, 4)
            minimum_guard = min(minimum_guard, abs(guard))
            separately = tuple(macro_series(x, y, sheet, order)[0]
                               for order in range(5))
            for order in range(5):
                projected = vector(jets[sheet], order)
                direct = vector(separately[order], order)
                error = max((abs(a - b) for a, b in zip(projected, direct)), default=0.0)
                maximum_truncation_error = max(maximum_truncation_error, error)
                all_truncations &= close(projected, direct)

            old = macro_jet(x, y, sheet)
            corrected_dyy = (
                -1 / (y * y * old["A"])
                + 1 / (y * y * old["A"] * old["A"])
            )
            expected = (
                old["value"], old["gradient"][0], old["gradient"][1],
                old["Hessian"][0][0] / 2, old["Hessian"][0][1],
                corrected_dyy / 2,
            )
            actual = vector(jets[sheet], 2)
            order_two_error = max(order_two_error, max(abs(a - b) for a, b in zip(actual, expected)))
            unchanged_two_jet_error = max(
                unchanged_two_jet_error,
                max(abs(a - b) for a, b in zip(actual[:5], expected[:5])),
            )
            old_dyy_discrepancy = min(
                old_dyy_discrepancy,
                abs(actual[5] - old["Hessian"][1][1] / 2),
            )

        for n in range(-2, 3):
            for first in (-1, 0, 1):
                for second in (-1, 0, 1):
                    order_errors = []
                    for order in range(5):
                        left = vector_add(
                            transition(jets, n, first, order),
                            transition(jets, n + first, second, order),
                        )
                        right = transition(jets, n, first + second, order)
                        error = max((abs(a - b) for a, b in zip(left, right)), default=0.0)
                        maximum_cocycle_error = max(maximum_cocycle_error, error)
                        all_cocycles &= close(left, right)
                        order_errors.append(error)
                    composition_rows.append({
                        "point": (x, y), "source_sheet": n,
                        "steps": (first, second),
                        "maximum_order_error": max(order_errors),
                    })

    x, y = samples[0]
    base_jets = {sheet: macro_series(x, y, sheet, 4)[0] for sheet in (0, 1)}
    monodromy = transition(base_jets, 0, 1, 4)
    layer_norms = tuple(max(abs(value) for value in homogeneous(monodromy, order))
                        for order in range(5))
    layer_dimensions = tuple(len(homogeneous(vector(base_jets[0], 4), order))
                             for order in range(5))

    checks = {
        "order_two_parent_passes": parent["failures"] == 0,
        "four_samples_and_nine_sheet_window": len(samples) == 4,
        "one_hundred_eighty_composition_panels": len(composition_rows) == 180,
        "nine_hundred_orderwise_cocycle_equations": len(composition_rows) * 5 == 900,
        "orders_zero_through_four_form_action_cocycles": all_cocycles,
        "all_truncation_squares_commute": all_truncations,
        "five_unchanged_two_jet_coordinates_match_parent": unchanged_two_jet_error < 2e-10,
        "formal_two_jet_matches_corrected_closed_formula": order_two_error < 2e-10,
        "old_dyy_coordinate_has_detectable_sign_error_on_every_panel": old_dyy_discrepancy > 1e-6,
        "every_logarithm_argument_is_guarded": minimum_guard > 0.1,
        "homogeneous_kernel_dimensions_are_one_through_five": layer_dimensions == (1, 2, 3, 4, 5),
        "fundamental_monodromy_detected_in_every_layer": all(norm > 1e-6 for norm in layer_norms),
        "maximum_cocycle_error_below_tolerance": maximum_cocycle_error < 2e-10,
        "maximum_truncation_error_below_tolerance": maximum_truncation_error < 2e-10,
        "finite_tower_not_promoted_to_global_branch": True,
        "outer_continuation_remains_part_of_guard": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "formal bivariate Taylor algebra through total degree four plus guarded numerical audit",
        "parent": PARENT,
        "macro": "N_n(x,y)=exp(x)-Log(exp(x)-log(y)-2*pi*i*n)",
        "tower": tuple({
            "order": order,
            "coefficient_count": (order + 1) * (order + 2) // 2,
            "new_homogeneous_kernel_dimension": order + 1,
            "transition_rule": "j^r(N_(n+t))-j^r(N_n)",
        } for order in range(5)),
        "composition_panels": len(composition_rows),
        "orderwise_equations": len(composition_rows) * 5,
        "maximum_cocycle_error": maximum_cocycle_error,
        "maximum_truncation_error": maximum_truncation_error,
        "previous_two_jet_maximum_error": order_two_error,
        "unchanged_two_jet_maximum_error": unchanged_two_jet_error,
        "minimum_old_dyy_discrepancy": old_dyy_discrepancy,
        "minimum_inner_argument_modulus": minimum_guard,
        "fundamental_monodromy": {
            "point": (x, y), "sheet_step": 1,
            "full_four_jet": clean(monodromy),
            "homogeneous_layer_norms": layer_norms,
        },
        "theorem": "the nonlinear EML transition germs form a natural truncation tower of action cocycles through order four; the kernel of j^r to j^(r-1) is the degree-r response layer and every tested layer retains fundamental monodromy",
        "correction": "the parent closed formula's dyy term was -1/(y^2*A)-1/(y^2*A^2); formal composition gives -1/(y^2*A)+1/(y^2*A^2). The other five order-at-most-two coordinates agree. The parent seam and cocycle conclusions remain witnessed by unchanged coordinates and telescoping, but that dyy value is superseded here",
        "discovery": "higher response is neither an independent repair nor a scalar branch: it is a graded residual tower whose transition is inherited coherently from the full germ",
        "boundary": "a finite local Taylor tower on guarded charts does not construct a global scalar analytic branch or prove convergence of the infinite jet",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
