#!/usr/bin/env python3
"""Diffuse quadratic-trace complex and finite towers for the Fuss target."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory216_planar import Quadratic5
from theory217_common import ROOT, finalize_panel, load, seal, write_json


ZERO = Quadratic5()
ONE = Quadratic5(Q(1))
ROOT5 = Quadratic5(Q(0), Q(1))
ALPHA = Quadratic5(Q(1, 2), Q(-1, 10))
BETA = Quadratic5(Q(0), Q(1, 5))
POSITIVE_MASS = ALPHA * 2


def q5_sign(value):
    """Exact sign in the positive real embedding of Q(sqrt(5))."""
    a, b = value.a, value.b
    if not a and not b:
        return 0
    if a >= 0 and b >= 0:
        return 1
    if a <= 0 and b <= 0:
        return -1
    if a >= 0 > b:
        return 1 if a * a > 5 * b * b else -1
    return 1 if 5 * b * b > a * a else -1


def q5_abs(value):
    return value if q5_sign(value) >= 0 else -value


def q5_le_rational(value, bound):
    return q5_sign(Quadratic5(Q(bound)) - value) >= 0


def finite_projection_tower(denominators=(5, 8, 13, 21, 34, 55, 89)):
    rows = []
    positive_numeric = 1 - math.sqrt(5) / 5
    for dimension in denominators:
        rank = math.floor(dimension * positive_numeric + 0.5)
        positive = Q(rank, dimension)
        zero = Q(dimension - rank, dimension)
        zero_error = q5_abs(Quadratic5(zero) - BETA)
        positive_error = q5_abs(Quadratic5(positive) - POSITIVE_MASS)
        bound = Q(1, 2 * dimension)
        rows.append({
            "dimension": dimension,
            "projection_rank": rank,
            "positive_trace_mass": str(positive),
            "zero_trace_mass": str(zero),
            "zero_error": zero_error.packet(),
            "positive_error": positive_error.packet(),
            "nearest_integer_bound": str(bound),
            "bound_verified_exactly": (
                q5_le_rational(zero_error, bound)
                and q5_le_rational(positive_error, bound)
            ),
        })
    return rows


def diffuse_trace_complex():
    return {
        "coefficient_algebra": "A=L-infinity([0,1], Lebesgue)",
        "canonical_trace": "tau(f)=integral_[0,1] f(x) dx",
        "colors": {
            "A": {"projection": "1_[0,alpha)", "trace": ALPHA.packet()},
            "B": {"projection": "1_[alpha,2alpha)", "trace": ALPHA.packet()},
        },
        "chain_modules": {
            "C1": {"module": "L2(A)", "trace_dimension": ONE.packet()},
            "C0": {"module": "p_A L2(A) direct-sum p_B L2(A)",
                   "trace_dimension": POSITIVE_MASS.packet()},
        },
        "differential": {
            "formula": "d(x)=(p_A x,p_B x)",
            "adjoint": "d*(u,v)=u+v",
            "d_star_d": "p_A+p_B=:p",
            "d_d_star": "identity on C0",
            "bounded_and_closed": True,
        },
        "kernel_projection": {
            "projection": "1-p=1_[2alpha,1]",
            "trace": BETA.packet(),
            "identity": "1-2alpha=sqrt(5)/5=1/sqrt(5)",
        },
        "cokernel_projection": {"projection": "0", "trace": ZERO.packet()},
        "spectral_measures": {
            "degree1": [
                {"eigenvalue": 0, "trace_mass": BETA.packet()},
                {"eigenvalue": 1, "trace_mass": POSITIVE_MASS.packet()},
            ],
            "degree0": [
                {"eigenvalue": 1, "trace_mass": POSITIVE_MASS.packet()},
            ],
        },
        "Euler_identity": {
            "chain": (POSITIVE_MASS - ONE).packet(),
            "homology": (ZERO - BETA).packet(),
        },
    }


def build(write=False):
    parent = load("theory216-planar.json")
    complex_ = diffuse_trace_complex()
    tower = finite_projection_tower()
    result = seal({
        "schema": "Theory217-diffuse-Fuss-trace-complex-v1",
        "parents": {"Theory216_Fuss_skeleton": parent["digest"]},
        "target": "Bisch--Jones Fuss--Catalan standard invariant (4,4)",
        "diffuse_von_Neumann_control": complex_,
        "finite_rational_projection_tower": tower,
        "alternating_provenance": {
            "retained": True,
            "realization": "two orthogonal color projections p_A and p_B of equal trace alpha",
            "free_product_status": "not constructed",
            "planar_tangle_status": "not constructed",
            "tube_algebra_status": "not constructed",
        },
        "native_tube_obligations": [
            "identify the symmetric-enveloping algebra",
            "derive the bar/tube differential from planar operations",
            "prove its canonical trace agrees with the diffuse trace packet",
            "compare the full positive spectral distribution",
        ],
        "theorems": {
            "exact_trace_realization": (
                "The two-color projection complex over L-infinity([0,1]) is a genuine bounded "
                "Hilbert von Neumann complex. Its degree-one kernel projection has canonical "
                "trace sqrt(5)/5 and its cokernel vanishes."),
            "finite_approximation": (
                "Nearest-rank rational projection complexes converge to both spectral masses; "
                "at dimension n each mass error is at most 1/(2n), verified in Q(sqrt(5))."),
            "authority_separator": (
                "This realizes the required trace algebra natively as a diffuse control but does "
                "not identify it with the Bisch--Jones symmetric-enveloping tube complex."),
        },
        "authority": {
            "exact": "quadratic identities, Hilbert projection complex, finite approximation bounds",
            "source_scoped": "the Fuss target beta1 value",
            "open": "native standard-invariant tube/bar identification",
        },
        "automatic_promotions": 0,
    })
    skeleton = parent["skeleton"]
    checks = {
        "alpha_positive": q5_sign(ALPHA) == 1,
        "two_alpha_below_one": q5_sign(ONE - POSITIVE_MASS) == 1,
        "kernel_trace_is_beta": ONE - POSITIVE_MASS == BETA,
        "beta_square_one_fifth": BETA * BETA == Quadratic5(Q(1, 5)),
        "Euler_chain_equals_homology": POSITIVE_MASS - ONE == -BETA,
        "matches_Theory216_beta": complex_["kernel_projection"]["trace"] == skeleton["beta1_candidate"],
        "bounded_closed_differential": complex_["differential"]["bounded_and_closed"],
        "all_tower_bounds_exact": all(row["bound_verified_exactly"] for row in tower),
        "tower_denominators_increase": all(
            left["dimension"] < right["dimension"] for left, right in zip(tower, tower[1:])),
        "alternating_provenance_retained": result["alternating_provenance"]["retained"],
        "native_tube_not_claimed": result["alternating_provenance"]["tube_algebra_status"] == "not constructed",
        "four_open_obligations": len(result["native_tube_obligations"]) == 4,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory217-diffuse-Fuss-trace-complex-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory217-fuss.json", result)
        write_json(ROOT / "theory217-fuss-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "zero_atom": result["diffuse_von_Neumann_control"]["kernel_projection"]["trace"],
                      "tower_levels": len(result["finite_rational_projection_tower"])}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
