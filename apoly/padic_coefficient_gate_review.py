#!/usr/bin/env python3
"""Work 1856: discover and audit the finite cyclotomic unit normal form."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from finite_cyclotomic_residual_common import (
    ELEMENTS, ONE, PRINCIPAL_EXTENSION_UNITS, SOURCE_SHADOWS, THREE_IDEAL,
    ZETA, elt, is_unit, mu3_orbit, mul, norm, p_adic_exp, p_adic_exp_base,
    p_adic_log, power, trace,
)
from finite_de_rham_relative_fold import dlog, residue
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1856-padic-coefficient-gate-review/v1"
ARCHIVE = "evidence/padic-coefficient-gate-review-v1.json"
ROOT = Path(__file__).resolve().parents[1]
INPUTS = tuple(f"evidence/{name}" for name in (
    "finite-cyclotomic-coefficient-lab-v1.json",
    "valued-cyclotomic-hyperring-shadow-v1.json",
    "cyclotomic-trace-monodromy-fibration-v1.json",
    "padic-eml-logarithmic-transfer-v1.json",
    "finite-iwasawa-dual-tree-v1.json",
    "cyclotomic-perfectoid-source-port-v1.json",
    "ramification-relative-dimension-v1.json",
    "finite-syntomic-style-fibre-v1.json",
    "finite-de-rham-relative-fold-v1.json",
))


def digest(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def coordinates(x):
    if not is_unit(x):
        raise ValueError("normal coordinates require a unit")
    angular = dlog(x)
    sign = ONE if residue(x) == 1 else elt(-1, 0)
    principal = mul(sign, mul(power(ZETA, (-angular) % 3), x))
    if principal not in PRINCIPAL_EXTENSION_UNITS:
        raise AssertionError("normalization did not land in principal units")
    return angular, sign, p_adic_log(principal)


def reconstruct(code):
    angular, sign, logarithm = code
    return mul(power(ZETA, angular), mul(sign, p_adic_exp(logarithm)))


def add_log(left, right):
    return elt(left[0] + right[0], left[1] + right[1])


def build(write: bool = False):
    units = tuple(x for x in ELEMENTS if is_unit(x))
    code_by_value = {x: coordinates(x) for x in units}
    codes = {code: x for x, code in code_by_value.items()}
    quotient_codes = {}
    for orbit in SOURCE_SHADOWS:
        if is_unit(orbit[0]):
            code = code_by_value[orbit[0]]
            quotient_codes[(code[1], code[2])] = orbit

    multiplication_compatible = True
    for left in units:
        jl, sl, ll = code_by_value[left]
        for right in units:
            jr, sr, lr = code_by_value[right]
            jp, sp, lp = code_by_value[mul(left, right)]
            multiplication_compatible &= (
                jp == (jl + jr) % 3 and sp == mul(sl, sr) and lp == add_log(ll, lr)
            )

    norm_formula = all(
        norm(x) == p_adic_exp_base(trace(code_by_value[x][2]))
        for x in units
    )
    receipts = []
    for path in INPUTS:
        payload = json.loads((ROOT / path).read_text())
        failures = payload.get("failures", payload.get("summary", {}).get("failures", -1))
        receipts.append({"path": path, "sha256": digest(path), "passes": failures == 0})

    checks = {
        "nine_gate_inputs_pass": len(receipts) == 9 and all(row["passes"] for row in receipts),
        "unit_count_is_486": len(units) == 486,
        "coordinate_space_has_486_points": 3 * 2 * len(THREE_IDEAL) == 486,
        "normalization_is_total": len(codes) == 486,
        "reconstruction_is_exact": all(reconstruct(code_by_value[x]) == x for x in units),
        "coordinates_are_unique": len(set(code_by_value.values())) == 486,
        "multiplication_is_componentwise_exhaustively": multiplication_compatible,
        "mu3_quotient_has_162_reconstructive_codes": len(quotient_codes) == 162,
        "quotient_code_is_constant_on_orbits": all(len({(code_by_value[x][1], code_by_value[x][2]) for x in orbit}) == 1 for orbit in SOURCE_SHADOWS if is_unit(orbit[0])),
        "norm_is_exp_of_trace_log_coordinate": norm_formula,
        "nonunit_trace_chart_remains_separate": sum(not is_unit(orbit[0]) for orbit in SOURCE_SHADOWS) == 83,
        "infinite_Coleman_classification_not_claimed": True,
        "completion_and_condensed_descent_remain_open": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "every unit has a unique multiplicative normal form zeta^j epsilon exp(ell), yielding R^x ~= C3 x C2 x (3R,+) and a reconstructive mu3-quotient chart",
        "receipts": tuple(receipts),
        "normal_form": "x=zeta^j*epsilon*exp(ell)",
        "factor_sizes": {"C3": 3, "C2": 2, "3R": 81, "unit_group": len(units)},
        "quotient_coordinates": "R^x/mu3 ~= C2 x 3R",
        "norm_formula": "Nm(x)=exp_A(Tr(ell))",
        "strata": {"units": 486, "nonunits": 243, "unit_mu3_orbits": 162, "nonunit_mu3_orbits": 83},
        "boundary": "finite modulus-27 unit theorem; no infinite Coleman, A_inf, or completed descent theorem",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
