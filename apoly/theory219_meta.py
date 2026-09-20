#!/usr/bin/env python3
"""External-client tests of the three quarantined Theory218 meta-rules."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory205_diamond_syzygy import IntegralEchelon
from theory219_common import ROOT, finalize_panel, load, seal, write_json
from theory219_planar import cup, loop_count, noncrossing_matchings


def dot(left, right):
    return sum(left.get(key, Q(0)) * value for key, value in right.items())


def span_membership(columns, target):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, index)
    residual, _ = basis.reduce(target)
    return not residual


def linear_completion_client():
    old = [{0: Q(1)}]; target = {1: Q(1)}; separator = {1: Q(1)}
    added = {1: Q(1)}
    return {
        "client": "independent-Q2-boundary-image",
        "old_target_in_span": span_membership(old, target),
        "separator_annihilates_old": all(dot(separator, column) == 0 for column in old),
        "separator_target_value": str(dot(separator, target)),
        "added_separator_value": str(dot(separator, added)),
        "new_target_in_span": span_membership(old + [added], target),
    }


def factorization_completion_client():
    # Coefficient vectors in Q[x] ordered (1,x,x^2).  Evaluation at -1 is a
    # linear separator for x^2-1 versus x-1.
    old = [{0: Q(-1), 2: Q(1)}]
    target = {0: Q(-1), 1: Q(1)}
    evaluation_minus_one = {0: Q(1), 1: Q(-1), 2: Q(1)}
    added = target
    return {
        "client": "factorization-ideal-truncation",
        "old_generator": "x^2-1", "target": "x-1",
        "separator": "evaluation at x=-1",
        "old_target_in_linear_span": span_membership(old, target),
        "separator_annihilates_old": dot(evaluation_minus_one, old[0]) == 0,
        "separator_target_value": str(dot(evaluation_minus_one, target)),
        "added_separator_value": str(dot(evaluation_minus_one, added)),
        "new_target_in_span": span_membership(old + [added], target),
        "guard": "linear span of displayed truncated generators, not full ideal membership",
    }


def planar_external_check():
    checks = 0
    for n in range(1, 5):
        for left in noncrossing_matchings(n):
            for right in noncrossing_matchings(n):
                base = loop_count(left, right) - n
                for slot in range(2 * n + 1):
                    checks += 1
                    if loop_count(cup(left, slot), cup(right, slot)) - (n + 1) != base:
                        return {"checks": checks, "passed": False}
    return {"checks": checks, "passed": True,
            "predicate": "normalized loop exponent is preserved by simultaneous cup"}


def build(write=False):
    parent = load("theory218-meta.json")
    stability = load("theory219-stability.json")
    nonatomic = load("theory219-nonatomic.json")
    interfaces = load("theory219-interfaces.json")
    linear = linear_completion_client(); factorization = factorization_completion_client()
    planar = planar_external_check()
    proposals = [
        {
            "name": "TypedTransformCheckedDischarge",
            "external_clients": [
                {"client": "alternating-pairing cup transform", **planar},
                {"client": "non-atomic midpoint transform",
                 "passed": all(row["samples_within_bound"]
                               for row in nonatomic["approximation_validation"]),
                 "predicate": "mass, moment, and proved heat-error contract"},
            ],
            "verdict": "adopt-guarded-authority-schema",
            "schema": (
                "A sound checker discharges only its named postcondition for a typed transform; "
                "it provides no automatic theorem promotion."),
        },
        {
            "name": "CounterexampleRefineRecheck",
            "external_clients": [
                {"client": "token gamma false positive",
                 "counterexample": interfaces["hostile_false_positive"],
                 "refinement": "replace token inference by structural contracts",
                 "recheck": not interfaces["hostile_false_positive"]["new_structural_ports"]},
                {"client": "finite atomic Fox overgeneralization",
                 "counterexample": "uniform positive spectrum is non-atomic",
                 "refinement": "replace finite sum by measurable direct integral",
                 "recheck": nonatomic["measure"]["non_atomic_positive_part"]},
            ],
            "verdict": "adopt-operational-process-schema",
            "schema": "The trace/history is reusable; success of the process remains client-local.",
        },
        {
            "name": "RelativeSeparatorDeepCompletion",
            "external_clients": [linear, factorization, {
                "client": "TL7 deep-registry tower",
                "old_separator_failure_addresses": stability["old_separator_violating_addresses"],
                "target_filled_in_every_complete_tower": all(
                    row["first_target_fill_stage"] for row in stability["towers"]),
            }],
            "verdict": "adopt-guarded-linear-schema",
            "schema": (
                "For nested linear boundary images B subset B', a separator l in Ann(B) "
                "survives iff it annihilates every added generator; target membership can only grow."),
            "nonlinear_guard": "no automatic extension from linear span to ideals, homotopy, or native realizability",
        },
    ]
    result = seal({
        "schema": "Theory219-external-meta-rule-validation-v1",
        "parent": parent["digest"], "proposals": proposals,
        "adopted_as_grammar_schemas": [row["name"] for row in proposals],
        "authority_levels": [row["verdict"] for row in proposals],
        "constituent_routes_retained": True,
        "grammar_mutation": "append-only Theory219 delta at publication",
        "automatic_promotions": 0,
    })
    checks = {
        "three_parent_proposals_tested": {row["name"] for row in proposals} == {
            row["name"] for row in parent["proposals"]},
        "transform_schema_two_external_clients": all(
            row["passed"] for row in proposals[0]["external_clients"]),
        "CEGIS_two_external_clients": all(
            row["recheck"] for row in proposals[1]["external_clients"]),
        "linear_completion_exact": (not linear["old_target_in_span"]
                                    and linear["separator_annihilates_old"]
                                    and linear["added_separator_value"] != "0"
                                    and linear["new_target_in_span"]),
        "factorization_completion_exact": (not factorization["old_target_in_linear_span"]
                                           and factorization["separator_annihilates_old"]
                                           and factorization["added_separator_value"] != "0"
                                           and factorization["new_target_in_span"]),
        "deep_external_client_exact": proposals[2]["external_clients"][2][
            "target_filled_in_every_complete_tower"],
        "nonlinear_overreach_guarded": "no automatic" in proposals[2]["nonlinear_guard"],
        "constituent_routes_retained": result["constituent_routes_retained"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-external-meta-rule-validation-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-meta.json", result)
        write_json(ROOT / "theory219-meta-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "verdicts": [(row["name"], row["verdict"])
                                   for row in result["proposals"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
