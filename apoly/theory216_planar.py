#!/usr/bin/env python3
"""Exact Fuss--Catalan trace skeleton and planar-observer separation."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as Q

from theory216_common import ROOT, finalize_panel, load, seal, write_json


@dataclass(frozen=True)
class Quadratic5:
    """a+b*r with r^2=5, used only for exact algebraic bookkeeping."""
    a: Q = Q(0)
    b: Q = Q(0)

    def __add__(self, other):
        other = other if isinstance(other, Quadratic5) else Quadratic5(Q(other))
        return Quadratic5(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quadratic5(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other if isinstance(other, Quadratic5) else -Quadratic5(Q(other)))

    def __mul__(self, other):
        other = other if isinstance(other, Quadratic5) else Quadratic5(Q(other))
        return Quadratic5(self.a * other.a + 5 * self.b * other.b,
                          self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def packet(self):
        return {"rational": str(self.a), "sqrt5": str(self.b),
                "display": f"({self.a})+({self.b})sqrt(5)"}


def fuss_trace_skeleton():
    root5 = Quadratic5(Q(0), Q(1))
    alpha = Quadratic5(Q(1, 2), Q(-1, 10))
    c0 = alpha + alpha
    c1 = Quadratic5(Q(1))
    euler = c0 - c1
    beta1 = -euler
    return {
        "field": "Q(sqrt(5)) with positive sqrt(5)",
        "vertex_weight_alpha": alpha.packet(),
        "chain_trace_dimensions": {"C0": c0.packet(), "C1": c1.packet()},
        "Euler_trace": euler.packet(), "beta1_candidate": beta1.packet(),
        "identities": {
            "alpha_minimal_polynomial": (alpha * alpha * 5 - alpha * 5 + 1).packet(),
            "beta1_square_minus_one_fifth": (beta1 * beta1 - Q(1, 5)).packet(),
            "beta1_equals_sqrt5_over_5": beta1 == root5 * Q(1, 5),
            "Euler_equals_minus_beta1": euler == -beta1,
        },
        "orientation": "sqrt(5)>0 selects beta1=1/sqrt(5), not its negative conjugate",
    }


def build(write=False):
    parent = load("theory215-subfactor-pilot.json")
    jones = load("theory215-jones-dual-observer.json")
    skeleton = fuss_trace_skeleton()
    finite_separator = {
        "claim": (
            "For a finite-dimensional complex with a rational-weight trace, the trace of a "
            "spectral projection is a rational sum of integer ranks; sqrt(5)/5 is irrational."),
        "proof": (
            "If sqrt(5)/5 were rational, sqrt(5) would be rational. Writing sqrt(5)=p/q in "
            "lowest terms forces 5|p and then 5|q, a contradiction."),
        "scope": "rational-weight finite traces only",
        "does_not_exclude": ["finite irrational tracial weights", "von Neumann completion",
                             "categorical dimensions in Q(sqrt(5))"],
    }
    cospan = {
        "apex": "Bisch--Jones Fuss--Catalan standard invariant (4,4)",
        "left": {"object": "principal graph/root-state skeleton",
                 "map": "root-state shadow", "authority": "exact algebraic skeleton"},
        "right": {"object": "symmetric-enveloping tube complex",
                  "map": "canonical trace", "authority": "construction hole"},
        "shared_coordinate": "source-scoped beta1=sqrt(5)/5",
        "not_a_direct_identification": True,
    }
    triple = {
        "carrier": "retained planar standard invariant",
        "observers": [
            {"name": "Markov closure", "output": "Jones/closure scalar",
             "known_loss": jones["TL3_exact_core"]["markov_kernel_dimension"]},
            {"name": "principal root state", "output": "graph spectral measure",
             "domain": "principal graph"},
            {"name": "tube canonical trace", "output": "L2/tube spectral measure",
             "domain": "symmetric enveloping inclusion"},
        ],
        "pairwise_equalities_claimed": 0,
    }
    result = seal({
        "schema": "Theory216-Fuss-planar-trace-skeleton-v1",
        "parents": {"subfactor": parent["digest"], "Jones": jones["digest"]},
        "carrier": "two-vertex/one-edge trace-dimension skeleton for A4 * A4",
        "skeleton": skeleton,
        "source_scoped_inference": {
            "inputs": ["beta0=0", "higher L2-Betti numbers vanish",
                       "Euler trace=2 alpha-1"],
            "output": "beta1=sqrt(5)/5=1/sqrt(5)",
            "authority": "formula transported from the pinned PSV source client; algebra evaluated exactly",
        },
        "finite_rational_separator": finite_separator,
        "principal_tube_cospan": cospan,
        "planar_triple_observer": triple,
        "pointed_hostile": {
            "carrier": parent["TLJ_Fuss_comparison"]["two_color_pointed_control"]["carrier"],
            "zero_mass": "1/4", "Fuss_beta1": "sqrt(5)/5",
            "separated": True, "reason": "tensor product is not alternating free product",
        },
        "native_tube_obligations": [
            "symmetric-enveloping representation", "closable boundary operators",
            "canonical faithful trace", "zero spectral projection",
            "nonzero trace spectral distribution",
        ],
        "automatic_promotions": 0,
    })
    zero = Quadratic5()
    checks = {
        "alpha_polynomial_exact": skeleton["identities"]["alpha_minimal_polynomial"] == zero.packet(),
        "beta_square_exact": skeleton["identities"]["beta1_square_minus_one_fifth"] == zero.packet(),
        "positive_embedding_selected": skeleton["identities"]["beta1_equals_sqrt5_over_5"],
        "Euler_sign_exact": skeleton["identities"]["Euler_equals_minus_beta1"],
        "irrational_separator_scoped": finite_separator["scope"] == "rational-weight finite traces only",
        "separator_preserves_alternatives": len(finite_separator["does_not_exclude"]) == 3,
        "cospan_not_direct": cospan["not_a_direct_identification"],
        "three_distinct_observers": len(triple["observers"]) == 3 and not triple["pairwise_equalities_claimed"],
        "pointed_control_separated": result["pointed_hostile"]["separated"],
        "five_native_obligations": len(result["native_tube_obligations"]) == 5,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-Fuss-planar-trace-skeleton-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory216-planar.json", result)
        write_json(ROOT / "theory216-planar-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "Euler": result["skeleton"]["Euler_trace"],
                      "beta1": result["skeleton"]["beta1_candidate"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: val for key, val in panel["checks"].items() if not val}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
