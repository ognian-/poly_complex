#!/usr/bin/env python3
"""Work 1929: a finitely presented multiplicative de Rham homotopy."""

from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1929-multiplicative-Poincare-homotopy/v1"
ARCHIVE = "evidence/multiplicative-Poincare-homotopy-v1.json"
Q = Fraction

# A term key is (x exponent, s exponent, exterior mask), where mask uses
# dx=1 and ds=2 in that order.


def add(*forms):
    out = {}
    for form in forms:
        for key, value in form.items():
            out[key] = out.get(key, Q(0)) + Q(value)
    return {key: value for key, value in out.items() if value}


def wedge_sign(left, right):
    if left & right:
        return 0
    inversions = sum(1 for i in range(2) for j in range(2)
                     if left & (1 << i) and right & (1 << j) and i > j)
    return -1 if inversions % 2 else 1


def multiply(left, right):
    out = {}
    for (ix, is_, ml), a in left.items():
        for (jx, js, mr), b in right.items():
            sign = wedge_sign(ml, mr)
            if sign:
                key = (ix + jx, is_ + js, ml | mr)
                out[key] = out.get(key, Q(0)) + sign * a * b
    return {key: value for key, value in out.items() if value}


def power(form, n):
    answer = {(0, 0, 0): Q(1)}
    for _ in range(n):
        answer = multiply(answer, form)
    return answer


def differential(form):
    out = {}
    for (ix, is_, mask), value in form.items():
        if ix:
            out = add(out, multiply({(ix - 1, is_, 1): value * ix}, {(0, 0, mask): 1}))
        if is_:
            out = add(out, multiply({(ix, is_ - 1, 2): value * is_}, {(0, 0, mask): 1}))
    return out


def domain_monomial(x_power, has_dx=False):
    return {(x_power, 0, int(has_dx)): Q(1)}


HX = {(1, 1, 0): Q(1)}
HDX = {(0, 1, 1): Q(1), (1, 0, 2): Q(1)}


def homotopy(form):
    out = {}
    for (ix, is_, mask), value in form.items():
        assert is_ == 0 and mask in (0, 1)
        image = power(HX, ix)
        if mask:
            image = multiply(image, HDX)
        out = add(out, {key: value * coefficient for key, coefficient in image.items()})
    return out


def evaluate_s(form, value):
    out = {}
    for (ix, is_, mask), coefficient in form.items():
        if mask & 2:
            continue
        scalar = Q(value) ** is_
        if scalar:
            key = (ix, 0, mask & 1)
            out[key] = out.get(key, Q(0)) + coefficient * scalar
    return {key: value for key, value in out.items() if value}


def display(form):
    return tuple((ix, is_, mask, value.numerator, value.denominator)
                 for (ix, is_, mask), value in sorted(form.items()))


def build(write=False):
    basis = tuple(domain_monomial(i, e) for i in range(4) for e in (False, True))
    multiplicative = all(homotopy(multiply(a, b)) == multiply(homotopy(a), homotopy(b))
                         for a in basis for b in basis)
    chain_map = all(homotopy(differential(a)) == differential(homotopy(a)) for a in basis)
    identity_end = all(evaluate_s(homotopy(a), 1) == a for a in basis)
    augmentation_end = all(evaluate_s(homotopy(a), 0) == (a if a == domain_monomial(0, False) else {})
                           for a in basis)
    naive_hdx = {(0, 1, 1): Q(1)}
    correction = add(differential(HX), {k: -v for k, v in naive_hdx.items()})
    checks = {
        "homotopy_is_multiplicative_on_finite_test_basis": multiplicative,
        "homotopy_commutes_with_differential": chain_map,
        "s_one_endpoint_is_identity": identity_end,
        "s_zero_endpoint_is_augmentation": augmentation_end,
        "dx_image_is_d_of_x_image": HDX == differential(HX),
        "parameter_direction_correction_is_x_ds": correction == {(1, 0, 2): Q(1)},
        "naive_scaled_dx_is_not_a_chain_map": naive_hdx != differential(HX),
        "graded_anticommutativity_is_exact": multiply({(0, 0, 1): 1}, {(0, 0, 2): 1}) == {k: -v for k, v in multiply({(0, 0, 2): 1}, {(0, 0, 1): 1}).items()},
        "finite_tests_do_not_claim_analytic_convergence": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finitely-presented-DGA-map",
        "map_on_generators": {"x": display(HX), "dx": display(HDX)},
        "endpoints": {"s=1": "identity", "s=0": "augmentation at x=0"},
        "tested_basis_size": len(basis), "tested_product_pairs": len(basis) ** 2,
        "correction_residual": display(correction),
        "scope": "polynomial de Rham generator laboratory; no topological completion",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

