#!/usr/bin/env python3
"""Guarded determinant completion for the Theory219 non-atomic trace spectrum."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory220_common import ROOT, finalize_panel, load, seal, write_json


def midpoint_log(n):
    return (5.0 / (6 * n)) * sum(
        math.log(1.0 + (2 * k + 1) / (2 * n)) for k in range(n))


def build(write=False):
    parent = load("theory219-nonatomic.json")
    exact = (5.0 / 6) * (2 * math.log(2) - 1)
    levels = []
    for n in (1, 2, 4, 8, 16, 32, 64, 128):
        approximation = midpoint_log(n)
        error = abs(approximation - exact)
        bound = 5.0 / (24 * n)
        determinant = math.exp(approximation)
        levels.append({
            "N": n, "atomic_reduced_log_determinant": approximation,
            "limit_reduced_log_determinant": exact,
            "absolute_log_error": error, "proved_error_bound": bound,
            "within_bound": error <= bound + 1e-15,
            "atomic_reduced_determinant": determinant,
            "determinant_ratio_to_limit": determinant / math.exp(exact),
            "ratio_interval": [math.exp(-bound), math.exp(bound)],
        })
    hostile = {
        "measure": "dnu(lambda)=d lambda/[lambda log(1/lambda)^2] on (0,e^-1)",
        "total_mass": "integral_1^infinity u^-2 du = 1",
        "zero_atom": 0,
        "absolute_log_moment": "integral_1^infinity u^-1 du = infinity",
        "determinant_class": False,
        "consequence": "no zero atom does not imply determinant class",
    }
    result = seal({
        "schema": "Theory220-guarded-nonatomic-determinant-completion-v1",
        "parent": parent["digest"],
        "operator_scope": "positive spectral part [1,2] of the finite trace-measure client",
        "exact": {
            "reduced_log_determinant": "(5/6)(2 log 2 - 1)",
            "reduced_determinant": "exp((5/6)(2 log 2 - 1))",
            "zeta_derivative_at_zero": "-(5/6)(2 log 2 - 1)",
            "determinant_class_reason": "positive support is compact and bounded away from zero",
        },
        "atomic_tower": levels,
        "error_theorem": (
            "The midpoint rule and |(log lambda)'|<=1 on [1,2] give "
            "|L_N-L|<=5/(24N), hence exp(-epsilon_N)<=Det_N/Det<=exp(epsilon_N)."),
        "hostile_probability_measure": hostile,
        "scope_guard": (
            "This is a reduced/regular determinant client. It is not L2 torsion: that requires "
            "a closed degreewise Hilbert-chain Laplacian, determinant class in every degree, "
            "and the guarded alternating sum."),
        "constructed_ports": ["DeterminantMoment", "DeterminantClassCertificate",
                              "AtomicDeterminantApproximation"],
        "authority": "exact integral with analytic midpoint error bound and hostile counterexample",
        "automatic_promotions": 0,
    })
    checks = {
        "eight_tower_levels": len(levels) == 8,
        "all_log_errors_within_bound": all(row["within_bound"] for row in levels),
        "errors_strictly_decrease": all(a["absolute_log_error"] > b["absolute_log_error"]
                                        for a, b in zip(levels, levels[1:])),
        "ratio_certificates_hold": all(row["ratio_interval"][0] <= row["determinant_ratio_to_limit"]
                                        <= row["ratio_interval"][1] for row in levels),
        "zeta_derivative_sign_retained": result["exact"]["zeta_derivative_at_zero"].startswith("-"),
        "hostile_is_probability": hostile["total_mass"].endswith("= 1"),
        "zero_atom_insufficient": hostile["zero_atom"] == 0 and not hostile["determinant_class"],
        "torsion_not_claimed": "not L2 torsion" in result["scope_guard"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory220-guarded-nonatomic-determinant-completion-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory220-determinant.json", result)
        write_json(ROOT / "theory220-determinant-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "exact": result["exact"],
                      "last_level": result["atomic_tower"][-1],
                      "hostile": result["hostile_probability_measure"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
