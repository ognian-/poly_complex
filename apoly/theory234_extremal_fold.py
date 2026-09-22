#!/usr/bin/env python3
"""Exact finite and quadratic clients for order-enriched typed folds."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction

from theory234_common import ROOT, finalize_panel, seal, write_json


def fibres(mapping):
    out = {}
    for source, target in mapping.items():
        out.setdefault(target, []).append(source)
    return out


def inf_push(mapping, cost):
    return {target: min(cost[source] for source in sources)
            for target, sources in fibres(mapping).items()}


def sup_push(mapping, cost):
    return {target: max(cost[source] for source in sources)
            for target, sources in fibres(mapping).items()}


def compose(left, right):
    """right after left."""
    return {source: right[target] for source, target in left.items()}


def exhaustive_universal_property(mapping, cost, push, direction):
    targets = sorted(set(mapping.values()))
    values = range(min(cost.values()) - 1, max(cost.values()) + 2)
    admissible = []
    for row in itertools.product(values, repeat=len(targets)):
        candidate = dict(zip(targets, row))
        if direction == "inf":
            valid = all(candidate[mapping[x]] <= cost[x] for x in mapping)
            conclusion = all(candidate[y] <= push[y] for y in targets)
        else:
            valid = all(candidate[mapping[x]] >= cost[x] for x in mapping)
            conclusion = all(candidate[y] >= push[y] for y in targets)
        if valid:
            admissible.append(conclusion)
    return bool(admissible) and all(admissible), len(admissible)


def build(write=False):
    q = {"a0": "u", "a1": "u", "a2": "u",
         "b0": "v", "b1": "v", "c0": "w", "c1": "w", "d0": "t"}
    r = {"u": "left", "v": "left", "w": "right", "t": "right"}
    cost = {"a0": 7, "a1": 2, "a2": 5, "b0": 4, "b1": 9,
            "c0": 3, "c1": 8, "d0": 6}
    q_inf, q_sup = inf_push(q, cost), sup_push(q, cost)
    rq = compose(q, r)
    rq_inf, rq_sup = inf_push(rq, cost), sup_push(rq, cost)
    nested_inf, nested_sup = inf_push(r, q_inf), sup_push(r, q_sup)
    inf_univ, inf_candidates = exhaustive_universal_property(q, cost, q_inf, "inf")
    sup_univ, sup_candidates = exhaustive_universal_property(q, cost, q_sup, "sup")
    residual_direct = {x: cost[x] - rq_inf[rq[x]] for x in q}
    residual_nested = {x: (cost[x] - q_inf[q[x]]) +
                          (q_inf[q[x]] - nested_inf[r[q[x]]]) for x in q}
    exact_descent_fibres = {y: q_inf[y] == q_sup[y] for y in q_inf}

    a, b, d = Fraction(5), Fraction(2), Fraction(3)
    schur = a - b * b / d
    result = seal({
        "schema": "Theory234-extremal-observer-fold-v1",
        "theorem": {
            "setting": "surjective q:X->Y and a cost c:X->L valued in a complete ordered lattice",
            "infimal_pushforward": "(q_!c)(y)=inf_{q(x)=y} c(x)",
            "supremal_pushforward": "(q_*c)(y)=sup_{q(x)=y} c(x)",
            "universal_property": "q_!c is greatest a with a q<=c; q_*c is least b with c<=b q",
            "nested_composition": "(r q)_!=r_! q_! and (r q)_*=r_* q_*",
            "exact_descent": "c descends exactly iff q_!c=q_*c on every nonempty fibre",
            "residual": "delta_q(x)=c(x)-(q_!c)(q(x))>=0 when subtraction is defined",
            "residual_composition": "delta_(rq)=delta_q+delta_r(qx)",
            "authority": "elementary order-theoretic theorem; finite and Lean clients supplied",
        },
        "finite_client": {
            "q": q, "r": r, "cost": cost,
            "q_inf": q_inf, "q_sup": q_sup,
            "rq_inf": rq_inf, "rq_sup": rq_sup,
            "nested_inf": nested_inf, "nested_sup": nested_sup,
            "direct_residual": residual_direct, "nested_residual": residual_nested,
            "exact_descent_by_fibre": exact_descent_fibres,
            "universal_property_enumeration": {
                "infimal_candidates": inf_candidates, "supremal_candidates": sup_candidates,
                "infimal_all_below_envelope": inf_univ,
                "supremal_all_above_envelope": sup_univ,
            },
        },
        "quadratic_client": {
            "cost": "c(x,y)=5x^2+4xy+3y^2",
            "fold": "q(x,y)=x",
            "completion": "c=(3)(y+2x/3)^2+(11/3)x^2",
            "minimizer": "y=-2x/3",
            "infimal_pushforward_coefficient": str(schur),
            "Schur_complement": "a-b^2/d",
            "consequence": "positive quadratic Schur elimination is an infimal fold, not an exact observer descent",
        },
        "fold_hierarchy": [
            {"kind": "exact", "criterion": "infimal and supremal envelopes coincide"},
            {"kind": "extremal", "criterion": "retain one ordered envelope and its slack"},
            {"kind": "response-complete", "criterion": "retain quotient, complement, coupling, and observer residual"},
            {"kind": "stochastic", "criterion": "retain Markov kernel, measure, generator, and production cocycle"},
        ],
        "hostile_controls": {
            "replace_inf_by_average": "breaks the universal lower-bound property",
            "erase_order_direction": "confuses lower and upper certificates",
            "drop_empty_fibre_guard": "makes the extended-value convention ambiguous",
            "declare_exact_descent": "fails on fibres u, v, and w in the finite client",
            "erase_quadratic_minimizer": "forgets the reconstruction section and the Schur residual",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "nested_inf_exact": rq_inf == nested_inf,
        "nested_sup_exact": rq_sup == nested_sup,
        "residual_composition_exact": residual_direct == residual_nested,
        "inf_universal_exhaustive": inf_univ and inf_candidates > 0,
        "sup_universal_exhaustive": sup_univ and sup_candidates > 0,
        "exact_descent_detected": exact_descent_fibres == {"u": False, "v": False, "w": False, "t": True},
        "schur_coefficient_11_over_3": schur == Fraction(11, 3),
        "four_fold_kinds": len(result["fold_hierarchy"]) == 4,
        "five_hostile_controls": len(result["hostile_controls"]) == 5,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-extremal-fold-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-extremal-fold.json", result)
        write_json(ROOT / "theory234-extremal-fold-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "finite": result["finite_client"],
                      "schur": result["quadratic_client"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
