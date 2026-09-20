#!/usr/bin/env python3
"""Finite positive normal trace/completion for annular pairing action groupoids."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory219_planar import noncrossing_matchings, rotate
from theory220_common import ROOT, finalize_panel, load, seal, write_json


def action(objects, shift):
    n = len(objects[0])
    return {x: rotate(x, shift) for x in objects}


def convolution(a, b, objects, order):
    """Convolution for arrows (x,g): x -> g.x in X // C_order."""
    out = {}
    for x in objects:
        for k in range(order):
            value = Q(0)
            for g in range(order):
                value += a.get((x, g), Q(0)) * b.get((rotate(x, g), (k - g) % order), Q(0))
            if value:
                out[(x, k)] = value
    return out


def star(a, objects, order):
    out = {}
    for x in objects:
        for g in range(order):
            value = a.get((rotate(x, g), (-g) % order), Q(0))
            if value:
                out[(x, g)] = value
    return out


def trace(a, objects):
    return sum((a.get((x, 0), Q(0)) for x in objects), Q(0)) / len(objects)


def sample_element(objects, order, salt):
    rows = {}
    for index, x in enumerate(objects):
        for g in range(order):
            value = Q(((index + 1) * (g + 2) + salt) % 7 - 3)
            if ((index + g + salt) % 3) != 0 and value:
                rows[(x, g)] = value
    return rows


def q(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def build(write=False):
    parent = load("theory219-tube.json")
    packets = []
    for n in range(1, 6):
        objects = tuple(noncrossing_matchings(n)); order = 2 * n
        a = sample_element(objects, order, 1)
        b = sample_element(objects, order, 4)
        astar_a = convolution(star(a, objects, order), a, objects, order)
        norm_square = sum((value * value for value in a.values()), Q(0)) / len(objects)
        trace_square = trace(astar_a, objects)
        trace_ab = trace(convolution(a, b, objects, order), objects)
        trace_ba = trace(convolution(b, a, objects, order), objects)
        identity = {(x, 0): Q(1) for x in objects}
        left_identity = convolution(identity, a, objects, order)
        right_identity = convolution(a, identity, objects, order)
        packets.append({
            "n": n, "object_count": len(objects), "group_order": order,
            "algebra_dimension": len(objects) * order,
            "sample_support": len(a),
            "trace_a_star_a": q(trace_square),
            "normalized_l2_coefficient_norm": q(norm_square),
            "positive_identity": trace_square == norm_square and trace_square >= 0,
            "faithful_on_sample": (trace_square == 0) == (not a),
            "tracial_sample": trace_ab == trace_ba,
            "unital_sample": left_identity == a == right_identity,
        })
    theorem = {
        "trace": "tau(a)=|X|^-1 sum_x a(x,e)",
        "positivity": "tau(a* a)=|X|^-1 sum_(x,g) |a(x,g)|^2 >= 0",
        "faithfulness": "tau(a* a)=0 iff every addressed arrow coefficient vanishes",
        "normality": "automatic for the finite-dimensional action-groupoid algebra",
        "completion": "the finite-dimensional regular representation is already weak-operator closed",
    }
    result = seal({
        "schema": "Theory220-finite-annular-positive-von-Neumann-completion-v1",
        "parent": parent["digest"], "packets": packets, "theorem": theorem,
        "constructed_ports": ["PositiveNormalTrace", "VonNeumannCompletion", "FiniteActionGroupoidAlgebra"],
        "receiver_scope": "finite annular alternating-pairing action groupoids through n=5",
        "comparison_guard": (
            "This closes the finite annular control receiver. It does not construct the "
            "Bisch--Jones/Fuss standard invariant, symmetric enveloping inclusion, or tube algebra."),
        "remaining_native_inputs": ["FullFussPlanarTangleAction", "StandardInvariantComparison",
                                    "SymmetricEnvelopingInclusion"],
        "authority": "general finite-dimensional coefficient identity plus exact finite samples",
        "automatic_promotions": 0,
    })
    checks = {
        "five_receivers": len(packets) == 5,
        "dimensions_match_parent": [row["algebra_dimension"] for row in packets] ==
            [row["morphism_count"] for row in parent["action_groupoids"]],
        "positive_identity_checked": all(row["positive_identity"] for row in packets),
        "traciality_checked": all(row["tracial_sample"] for row in packets),
        "units_checked": all(row["unital_sample"] for row in packets),
        "finite_normality_scoped": "finite-dimensional" in theorem["normality"],
        "Fuss_standard_invariant_not_claimed": "does not construct" in result["comparison_guard"],
        "three_native_holes_retained": len(result["remaining_native_inputs"]) == 3,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory220-finite-annular-positive-von-Neumann-completion-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory220-completion.json", result)
        write_json(ROOT / "theory220-completion-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "packets": result["packets"],
                      "remaining": result["remaining_native_inputs"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
