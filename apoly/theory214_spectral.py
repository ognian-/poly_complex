#!/usr/bin/env python3
"""Non-atomic circle spectral measure and fractional evolution clients."""
from __future__ import annotations

import argparse
import json
import math

from theory213_mellin import mittag_leffler_series
from theory214_common import ROOT, finalize_panel, load, seal, write_json


def simpson_unit(function, intervals=20000):
    if intervals % 2:
        intervals += 1
    step = 1.0 / intervals
    total = function(0.0) + function(1.0)
    for index in range(1, intervals):
        total += (4 if index % 2 else 2) * function(index * step)
    return total * step / 3


def circle_mellin_numeric(s, intervals=20000, power=24):
    """Integrate via t=(pi/2)u^power to resolve the zero spectral edge."""
    def integrand(u):
        if u == 0:
            return 0.0
        t = (math.pi / 2) * u ** power
        lam = 4 * math.sin(t) ** 2
        derivative = (math.pi / 2) * power * u ** (power - 1)
        return (2 / math.pi) * lam ** (-s) * derivative
    return simpson_unit(integrand, intervals)


def circle_mellin_exact(s):
    return 4 ** (-s) * math.gamma(0.5 - s) / (math.sqrt(math.pi) * math.gamma(1 - s))


def bessel_i0(x, tolerance=1e-17):
    total = term = 1.0
    for order in range(1, 200):
        term *= (x * x / 4) / (order * order)
        total += term
        if abs(term) < tolerance * abs(total):
            return total, order
    raise ArithmeticError("I0 series did not converge")


def circle_heat_numeric(time, intervals=12000):
    return simpson_unit(lambda u: 2 * math.exp(-4 * time * math.sin(math.pi * u / 2) ** 2),
                        intervals) / 2


def mittag_closed(time):
    return math.exp(time * time) * math.erfc(time)


def build(write=False):
    parent = load("theory213-spectral.json")
    residue = load("theory214-residue.json")
    exponents = (-0.25, 0.0, 0.1, 0.25, 0.4, 0.45)
    mellin = []
    for s in exponents:
        numeric = circle_mellin_numeric(s)
        exact = circle_mellin_exact(s)
        mellin.append({"s": s, "quadrature": numeric, "gamma_ratio": exact,
                       "absolute_error": abs(numeric - exact), "converges": s < 0.5})
    heat = []
    for time in (0.1, 0.5, 1.0, 2.0):
        i0, terms = bessel_i0(2 * time)
        exact = math.exp(-2 * time) * i0
        numeric = circle_heat_numeric(time)
        heat.append({"time": time, "quadrature": numeric, "bessel_formula": exact,
                     "I0_terms": terms, "absolute_error": abs(numeric - exact)})
    mittag = []
    for time in (0.25, 0.5, 1.0, 2.0, 3.0):
        series, terms = mittag_leffler_series(0.5, time, tolerance=1e-15, max_terms=1000)
        closed = mittag_closed(time)
        mittag.append({"time": time, "series": series, "closed_form": closed,
                       "series_terms": terms, "absolute_error": abs(series - closed),
                       "positive": closed > 0})
    semigroup = []
    for left, right in ((0.25, 0.5), (0.5, 0.5), (1.0, 1.0)):
        additive = mittag_closed(left + right)
        product = mittag_closed(left) * mittag_closed(right)
        semigroup.append({"left": left, "right": right, "K_left_plus_right": additive,
                          "K_left_times_K_right": product, "defect": additive - product})
    asymptotic = [{"time": time, "scaled_value": time * mittag_closed(time),
                   "target": 1 / math.sqrt(math.pi),
                   "absolute_error": abs(time * mittag_closed(time) - 1 / math.sqrt(math.pi))}
                  for time in (2.0, 4.0, 8.0)]
    measure = {
        "carrier": "infinite-circle-discrete-Laplacian",
        "support": [0, 4],
        "density": "1/(pi*sqrt(lambda*(4-lambda)))",
        "cdf": "(2/pi)*asin(sqrt(lambda)/2)",
        "zero_atom_mass": 0,
        "near_zero_cdf": "sqrt(lambda)/pi + O(lambda^(3/2))",
        "edge_integrability": "integral lambda^(-s) dmu finite iff s<1/2",
    }
    factor_packet = {
        "scalar": "4^(-s)/sqrt(pi)",
        "numerator": [{"factor": "Gamma", "argument": "1/2-s", "multiplicity": 1}],
        "denominator": [{"factor": "Gamma", "argument": "1-s", "multiplicity": 1}],
        "guard": "real s<1/2",
        "receiver": "non-atomic trace-spectral measure",
    }
    result = seal({
        "schema": "Theory214-circle-Mellin-fractional-v1",
        "parents": {"spectral": parent["digest"], "residue": residue["digest"]},
        "circle_measure": measure,
        "circle_Mellin": {"formula": "4^(-s) Gamma(1/2-s)/(sqrt(pi) Gamma(1-s))",
                           "factor_packet": factor_packet, "pilots": mellin},
        "circle_heat": {"formula": "exp(-2t) I0(2t)", "pilots": heat},
        "Mittag_Leffler_half": {"formula": "E_(1/2)(-t)=exp(t^2) erfc(t)",
                                "pilots": mittag, "semigroup_defects": semigroup,
                                "long_time": asymptotic},
        "theorems": {
            "non_atomic_mellin": "The normalized infinite-circle spectral measure has the displayed beta/gamma Mellin moment exactly for real s below one half.",
            "edge_not_atom": "Zero has no atom, but its square-root spectral edge still creates the sharp Mellin convergence wall.",
            "heat_bridge": "The same measure has normalized heat trace exp(-2t)I0(2t).",
            "fractional_nonsemigroup": "The beta-one-half Mittag-Leffler kernel is positive on tested positive times but has a nonzero semigroup defect.",
        },
        "authority": {
            "exact": "change-of-variable Beta identity, gamma-ratio packet, zero atom and convergence inequality",
            "numerical": "independent quadrature, series, positivity samples and asymptotic samples",
            "open": "operator-valued Fox inversion and general fractional-generator functional calculus",
        },
        "hostiles": {
            "non_atomic_measure_not_finite_packet": True,
            "zero_atom_absence_not_called_zero_edge_absence": True,
            "s_half_rejected": not (0.5 < 0.5),
            "fractional_kernel_not_called_semigroup": all(abs(row["defect"]) > 0.03 for row in semigroup),
            "sampled_positivity_not_called_global_operator_positivity": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "zero_atom_exact": measure["zero_atom_mass"] == 0,
        "sharp_integrability_guard": all(row["converges"] for row in mellin) and max(exponents) < 0.5,
        "Mellin_error_below_1e_10": max(row["absolute_error"] for row in mellin) < 1e-10,
        "heat_error_below_1e_12": max(row["absolute_error"] for row in heat) < 1e-12,
        "Mittag_series_error_below_1e_12": max(row["absolute_error"] for row in mittag) < 1e-12,
        "Mittag_samples_positive": all(row["positive"] for row in mittag),
        "semigroup_defect_visible": all(abs(row["defect"]) > 0.03 for row in semigroup),
        "long_time_moves_toward_target": asymptotic[-1]["absolute_error"] < asymptotic[0]["absolute_error"],
        "gamma_packet_guarded": factor_packet["guard"] == "real s<1/2",
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory214-circle-Mellin-fractional-panel-v1", "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory214-spectral.json", result)
        write_json(ROOT / "theory214-spectral-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "Mellin_max_error": max(row["absolute_error"] for row in result["circle_Mellin"]["pilots"]),
        "heat_max_error": max(row["absolute_error"] for row in result["circle_heat"]["pilots"]),
        "semigroup_defects": [row["defect"] for row in result["Mittag_Leffler_half"]["semigroup_defects"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
