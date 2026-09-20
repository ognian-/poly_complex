#!/usr/bin/env python3
"""Executable typed construction-language audit."""
from __future__ import annotations

import argparse
import json

from theory216_common import ROOT, finalize_panel, load, seal, write_json
from theory216_core import (
    AUTHORITY_ORDER, RESIDUAL_FAMILIES, SHAPES, Port, Production, Residual,
    Term, apply, dominates, first_information_loss, pareto_front, render,
    terminal, validate_term,
)


def build(write=False):
    parent = load("theory215-propagation.json")
    a = Port("A", "Z", "boundary-S", "q", "source")
    b = Port("B", "Z", "boundary-S", "q", "target")
    c = Port("C", "Z", "boundary-S", "q", "target")
    map_ab = Production(
        "GuardedMap", (a,), b, shape="map", layer="atlas",
        requires=frozenset({"orientation", "coefficient"}),
        supplies=frozenset({"mapped"}), authority="exact-client", cost=2)
    correct_bc = Production(
        "ChainCorrection", (b,), c, shape="residual-map", layer="atlas",
        requires=frozenset({"chain-boundary"}), residual_family="chain",
        authority="conditional", observer_delta=(0, 1), native_debt=1, cost=3)
    registry = {row.name: row for row in (map_ab, correct_bc)}
    source = terminal(a, {"orientation", "coefficient"}, name="source-A")
    mapped = apply(map_ab, (source,), "r0")
    corrected = apply(correct_bc, (mapped,), "r1")

    cheap = Term(
        port=c, shape="residual-map", rule="candidate-cheap",
        guard_debt=frozenset({"chain-boundary"}), residual=Residual("chain"),
        authority="proposal", observer_residual=(0, 1), native_debt=2,
        complexity=2, occurrence="cheap")
    guarded = Term(
        port=c, shape="residual-map", rule="candidate-guarded",
        guard_debt=frozenset(), residual=Residual("chain"),
        authority="conditional", observer_residual=(0, 1), native_debt=1,
        complexity=5, occurrence="guarded")
    front = pareto_front((cheap, guarded))

    incompatible_rejected = False
    bad_child = Term(
        port=b, shape="map", rule="Terminal", residual=Residual("group", ("holonomy",)),
        authority="exact-client", occurrence="bad")
    try:
        apply(correct_bc, (bad_child,), "bad-compose")
    except TypeError:
        incompatible_rejected = True

    wrong_port_rejected = False
    try:
        apply(map_ab, (terminal(b),), "bad-port")
    except TypeError:
        wrong_port_rejected = True

    shape_examples = [
        {"shape": shape, "source": "A", "target": "B",
         "interpretation": {
             "map": "A->B", "span": "A<-X->B", "cospan": "A->X<-B",
             "residual-map": "A->B+R", "cone": "Cone(A->B)",
             "fibre": "Fib(A->B)", "fold": "A->A/~",
             "trace": "End(A)->scalar", "totalizer": "boundary->filler",
             "higher-diagram": "commuting/coherent diagram",
         }[shape]}
        for shape in SHAPES
    ]
    result = seal({
        "schema": "Theory216-typed-construction-language-v1",
        "parents": {"Theory215": parent["digest"]},
        "shapes": shape_examples,
        "port_fields": list(a.packet()),
        "residual_families": list(RESIDUAL_FAMILIES),
        "authority_order": AUTHORITY_ORDER,
        "productions": [row.packet() for row in registry.values()],
        "example": {
            "term": corrected.packet(), "rendered": render(corrected),
            "valid": not validate_term(corrected, registry),
            "first_information_loss": first_information_loss(corrected),
        },
        "pareto_example": {
            "inputs": [cheap.packet(), guarded.packet()],
            "front": [row.packet() for row in front],
            "incomparable": not dominates(cheap, guarded) and not dominates(guarded, cheap),
        },
        "theorems": {
            "shape_is_semantic": "Ten construction shapes have distinct typed constructors.",
            "hard_port_gate": "A production rejects any child whose full Port differs from its declared input.",
            "residual_separation": "Composition of two nontrivial distinct residual families is undefined.",
            "Pareto_partiality": "Lower complexity does not dominate discharged guard debt or stronger authority.",
        },
        "hostiles": {
            "wrong_port_rejected": wrong_port_rejected,
            "cross_residual_family_rejected": incompatible_rejected,
            "conditional_not_native": corrected.authority == "conditional" and corrected.native_debt == 1,
            "shared_output_not_identified": len(front) == 2,
        },
        "scope": "finite executable IR; no global grammar completeness",
        "automatic_promotions": 0,
    })
    checks = {
        "ten_shapes": len(SHAPES) == 10,
        "nine_residual_families": len(RESIDUAL_FAMILIES) == 9,
        "nine_authorities": len(AUTHORITY_ORDER) == 9,
        "five_port_fields": len(result["port_fields"]) == 5,
        "recursive_term_valid": result["example"]["valid"],
        "guard_debt_visible": corrected.guard_debt == frozenset({"chain-boundary"}),
        "first_loss_guard": result["example"]["first_information_loss"] == {
            "kind": "guard-debt", "value": "chain-boundary"},
        "Pareto_keeps_two": len(front) == 2 and result["pareto_example"]["incomparable"],
        "wrong_port_rejected": wrong_port_rejected,
        "cross_family_rejected": incompatible_rejected,
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-typed-construction-language-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory216-language.json", result)
        write_json(ROOT / "theory216-language-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "shapes": len(result["shapes"]),
                      "residuals": len(result["residual_families"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
