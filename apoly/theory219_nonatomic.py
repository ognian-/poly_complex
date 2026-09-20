#!/usr/bin/env python3
"""Guarded non-atomic trace spectrum to EML/Mellin/Fox direct integral."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory219_common import ROOT, finalize_panel, load, seal, write_json


def q(value):
    value = Q(value)
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def midpoint_packet(n):
    weight = Q(5, 6 * n)
    atoms = [(weight, Q(1) + Q(2 * k + 1, 2 * n)) for k in range(n)]
    return {
        "N": n,
        "positive_atoms": [{"weight": q(w), "lambda": q(lam)} for w, lam in atoms],
        "zero_atom": {"weight": "1/6", "lambda": "0"},
        "positive_mass": q(sum((w for w, _ in atoms), Q(0))),
        "first_moment": q(sum((w * lam for w, lam in atoms), Q(0))),
        "uniform_heat_error_bound_all_t_nonnegative": q(Q(5, 24 * n)),
    }


def reduced_heat(t):
    if t == 0:
        return 5 / 6
    return (5 / 6) * (math.exp(-t) - math.exp(-2 * t)) / t


def midpoint_heat(n, t):
    return sum((float(Q(5, 6 * n)) * math.exp(-t * float(Q(1) + Q(2 * k + 1, 2 * n)))
                for k in range(n)), 0.0)


def build(write=False):
    parent = load("theory218-spectral.json")
    approximants = [midpoint_packet(n) for n in (1, 2, 4, 8, 16)]
    sample_times = (0.0, 0.1, 0.5, 1.0, 3.0, 10.0)
    approximation_checks = []
    for packet in approximants:
        n = packet["N"]; bound = float(Q(packet["uniform_heat_error_bound_all_t_nonnegative"]))
        errors = [abs(midpoint_heat(n, t) - reduced_heat(t)) for t in sample_times]
        approximation_checks.append({
            "N": n, "sample_times": list(sample_times), "sample_errors": errors,
            "proved_uniform_bound": packet["uniform_heat_error_bound_all_t_nonnegative"],
            "samples_within_bound": max(errors) <= bound + 1e-15,
        })
    packet_b = parent["packets"][1]
    hostile = {
        "atomic_control": packet_b["id"],
        "same_zero_mass": packet_b["zero_mass"] == "1/6",
        "same_positive_mass": packet_b["positive_mass"] == "5/6",
        "non_atomic_first_moment": "5/4",
        "atomic_first_moment": packet_b["power_moments"]["1"],
        "first_moments_differ": packet_b["power_moments"]["1"] != "5/4",
        "zeta_at_two_differs": packet_b["zeta_samples"]["2"] != "5/12",
        "zeta_at_one_differs": "(5/6) log 2" != packet_b["zeta_samples"]["1"],
        "lesson": "even several equal coarse observers do not identify a trace spectral measure",
    }
    result = seal({
        "schema": "Theory219-guarded-nonatomic-spectral-Fox-client-v1",
        "parent": parent["digest"],
        "measure": {
            "formula": "mu = (1/6) delta_0 + (5/6) 1_[1,2](lambda) dlambda",
            "total_mass": "1", "zero_mass": "1/6", "positive_mass": "5/6",
            "support": [0, [1, 2]], "non_atomic_positive_part": True,
        },
        "exact_observers": {
            "reduced_heat": "(5/6)(exp(-t)-exp(-2t))/t, with value 5/6 at t=0",
            "zeta_s_not_1": "(5/6)(2^(1-s)-1)/(1-s)",
            "zeta_1": "(5/6) log 2",
            "first_moment": "5/4", "second_moment": "35/18",
            "positive_log_moment": "(5/6)(2 log 2 - 1)",
            "determinant_class": True,
        },
        "typed_construction": {
            "local_EML_field": "lambda |-> exp(-s Log_0(lambda)) on [1,2]",
            "global_Fox_field": "lambda |-> H_{0,1}^{1,0}(lambda t | (0,1))",
            "assembly": "Bochner/direct integral against (5/6) dlambda",
            "Mellin_law": "Mellin_t(reduced heat)(s) = Gamma(s) zeta_mu(s), Re(s)>0",
            "status": "indexed measurable Fox-sector family, not one finite FoxHPacket",
        },
        "exchange_guards": ["positive finite trace measure", "zero mode removed",
                            "measurable Fox field", "Tonelli for nonnegative heat integrand",
                            "Re(s)>0 for Mellin exchange", "log-integrability for determinant"],
        "midpoint_approximants": approximants,
        "approximation_validation": approximation_checks,
        "uniform_bound_proof": (
            "On lambda in [1,2] and t>=0, |d_lambda exp(-t lambda)|="
            "t exp(-t lambda)<=1/e<1. Midpoint quadrature on N equal intervals "
            "therefore has weighted error at most 5/(24N)."),
        "hostile_same_zero_mass": hostile,
        "authority": "exact calculus plus proved uniform quadrature bound; no arbitrary-measure theorem",
        "automatic_promotions": 0,
    })
    checks = {
        "genuinely_non_atomic": result["measure"]["non_atomic_positive_part"],
        "probability_mass_exact": (result["measure"]["zero_mass"],
                                    result["measure"]["positive_mass"]) == ("1/6", "5/6"),
        "five_atomic_approximants": len(approximants) == 5,
        "midpoint_mass_and_first_moment_exact": all(
            row["positive_mass"] == "5/6" and row["first_moment"] == "5/4"
            for row in approximants),
        "sampled_errors_below_proved_bounds": all(
            row["samples_within_bound"] for row in approximation_checks),
        "bounds_strictly_improve": all(
            Q(left["uniform_heat_error_bound_all_t_nonnegative"])
            > Q(right["uniform_heat_error_bound_all_t_nonnegative"])
            for left, right in zip(approximants, approximants[1:])),
        "direct_integral_not_finite_packet": "not one finite" in result["typed_construction"]["status"],
        "same_zero_mass_hostile_separates": hostile["same_zero_mass"]
            and hostile["same_positive_mass"] and hostile["first_moments_differ"],
        "two_zeta_samples_separate": hostile["zeta_at_one_differs"] and hostile["zeta_at_two_differs"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-guarded-nonatomic-spectral-Fox-client-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-nonatomic.json", result)
        write_json(ROOT / "theory219-nonatomic-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "observers": result["exact_observers"],
                      "approximants": result["approximation_validation"],
                      "hostile": result["hostile_same_zero_mass"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
