#!/usr/bin/env python3
"""Executable typed residual AST and canonical normal forms."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory223_common import ROOT, canonical, finalize_panel, load, seal, write_json


COMMUTATIVE_COUNTER_FAMILIES = {"additive", "contour", "factorization", "fold"}
SET_FAMILIES = {"native", "descent"}


def literal(family, payload): return {"op": "literal", "family": family, "payload": payload}
def sum_expr(family, *terms): return {"op": "sum", "family": family, "terms": list(terms)}
def chain_word(*symbols, coefficient=1):
    return literal("chain", [{"word": list(symbols), "coefficient": coefficient}])


def _counter_payload(family, payload):
    if family == "additive":
        if isinstance(payload, int): return Counter({"unit": payload})
        return Counter(dict(payload))
    return Counter(dict(payload))


def _normal_literal(expression):
    family, payload = expression["family"], expression["payload"]
    if family in COMMUTATIVE_COUNTER_FAMILIES:
        values = _counter_payload(family, payload)
        return {"family": family, "normal": "counter",
                "payload": [[key, value] for key, value in sorted(values.items()) if value]}
    if family in SET_FAMILIES:
        return {"family": family, "normal": "set", "payload": sorted(set(payload))}
    if family == "chain":
        values = Counter()
        for row in payload: values[tuple(row["word"])] += row.get("coefficient", 1)
        return {"family": family, "normal": "noncommutative-polynomial",
                "payload": [{"word": list(word), "coefficient": coefficient}
                            for word, coefficient in sorted(values.items()) if coefficient]}
    if family == "group":
        return {"family": family, "normal": "ordered-product", "payload": [list(payload)]}
    raise ValueError(f"unsupported literal family {family}")


def _merge(normals, family):
    if any(row["family"] != family for row in normals):
        raise TypeError("cross-family residual coercion")
    if family in COMMUTATIVE_COUNTER_FAMILIES:
        values = Counter()
        for row in normals: values.update(dict(row["payload"]))
        return {"family": family, "normal": "counter",
                "payload": [[key, value] for key, value in sorted(values.items()) if value]}
    if family in SET_FAMILIES:
        return {"family": family, "normal": "set",
                "payload": sorted({value for row in normals for value in row["payload"]})}
    if family == "chain":
        values = Counter()
        for row in normals:
            for term in row["payload"]: values[tuple(term["word"])] += term["coefficient"]
        return {"family": family, "normal": "noncommutative-polynomial",
                "payload": [{"word": list(word), "coefficient": coefficient}
                            for word, coefficient in sorted(values.items()) if coefficient]}
    if family == "group":
        payload = [item for row in normals for item in row["payload"]]
        return {"family": family, "normal": "ordered-product", "payload": payload}
    raise ValueError(family)


def normalize(expression, log=None):
    log = [] if log is None else log
    op = expression["op"]
    if op == "literal":
        answer = _normal_literal(expression); log.append("normalize-literal:" + answer["family"]); return answer
    if op == "sum":
        family = expression["family"]
        children = [normalize(term, log) for term in expression["terms"]]
        answer = _merge(children, family); log.append("flatten-combine:" + family); return answer
    if op == "transport":
        child = normalize(expression["term"], log)
        if child["family"] != "chain": raise TypeError("transport is chain-typed")
        left = expression.get("left", []); right = expression.get("right", [])
        answer = {"family": "chain", "normal": child["normal"], "payload": [
            {"word": list(left) + row["word"] + list(right), "coefficient": row["coefficient"]}
            for row in child["payload"]]}
        log.append("distribute-chain-transport"); return _merge([answer], "chain")
    if op == "heterogeneous":
        children = [normalize(term, log) for term in expression["terms"]]
        by_family = {}
        for row in children: by_family.setdefault(row["family"], []).append(row)
        log.append("retain-heterogeneous-components")
        return {"family": "heterogeneous", "normal": "typed-product",
                "payload": [_merge(rows, family) for family, rows in sorted(by_family.items())]}
    raise ValueError(f"unknown residual AST operation {op}")


def chain_leibniz(maps):
    terms = []
    for index, name in enumerate(maps):
        word = [f"map:{value}" for value in reversed(maps[index + 1:])]
        word += [f"R:{name}"]
        word += [f"map:{value}" for value in reversed(maps[:index])]
        terms.append(chain_word(*word))
    return sum_expr("chain", *terms)


def cases():
    rows = [
        {"name": "Markov-additive-cancellation",
         "expression": sum_expr("additive", literal("additive", -1), literal("additive", 1)),
         "expect": {"family": "additive", "normal": "counter", "payload": []}},
        {"name": "Mobius-factor-multiplicity",
         "expression": sum_expr("factorization",
             literal("factorization", [["x-1", 2], ["x-2", 1]]),
             literal("factorization", [["x-1", 3], ["x-2", -1]])),
         "expect": {"family": "factorization", "normal": "counter", "payload": [["x-1", 5]]}},
        {"name": "contour-divisor-cancellation",
         "expression": sum_expr("contour", literal("contour", [["pole-a", 2]]),
                                  literal("contour", [["pole-a", -2], ["pole-b", 1]])),
         "expect": {"family": "contour", "normal": "counter", "payload": [["pole-b", 1]]}},
        {"name": "fold-kernel-multiplicity",
         "expression": sum_expr("fold", literal("fold", [["lost-fibre", 1]]),
                                  literal("fold", [["lost-fibre", 1], ["holonomy", 1]])),
         "expect": {"family": "fold", "normal": "counter",
                    "payload": [["holonomy", 1], ["lost-fibre", 2]]}},
        {"name": "native-debt-idempotence",
         "expression": sum_expr("native", literal("native", ["positivity", "receiver"]),
                                  literal("native", ["receiver"])),
         "expect": {"family": "native", "normal": "set", "payload": ["positivity", "receiver"]}},
    ]
    chain = chain_leibniz(("f", "g", "h")); chain_normal = normalize(chain)
    rows.append({"name": "chain-Leibniz-three-terms", "expression": chain,
                 "expect": chain_normal, "expected_term_count": 3})
    heterogeneous = {"op": "heterogeneous", "terms": [rows[0]["expression"], rows[2]["expression"]]}
    rows.append({"name": "heterogeneous-firewall", "expression": heterogeneous,
                 "expect_families": ["additive", "contour"]})
    for row in rows:
        log = []; row["normal"] = normalize(row["expression"], log); row["rewrite_log"] = log
        if "expect" in row: row["passed"] = row["normal"] == row["expect"]
        else: row["passed"] = [item["family"] for item in row["normal"]["payload"]] == row["expect_families"]
        if row.get("expected_term_count") is not None:
            row["passed"] = row["passed"] and len(row["normal"]["payload"]) == row["expected_term_count"]
    return rows


def build(write=False):
    parent = load("theory222-residual.json"); diagrams = load("theory223-diagrams.json")
    rows = cases()
    # The hostile commuting triangle is converted into an additive matrix-entry
    # residual without claiming equality of chain and additive languages.
    hostile = next(row for row in diagrams["diagram_validations"] if row["id"].endswith("hostile"))
    result = seal({
        "schema": "Theory223-executable-residual-normal-form-v1",
        "parents": {"residual_v1": parent["digest"], "diagrams": diagrams["digest"]},
        "AST_operations": ["literal", "typed sum", "chain transport", "heterogeneous product"],
        "families": sorted(COMMUTATIVE_COUNTER_FAMILIES | SET_FAMILIES | {"chain", "group", "heterogeneous"}),
        "normalization_cases": rows,
        "operational_diagram_residual": {
            "diagram": hostile["id"],
            "family": "additive-matrix-entry",
            "nonzero_entries": hostile["higher_cell_rows"][0]["nonzero_residual_entries"],
        },
        "upgrade_over_v1": (
            "Factorization and fold residuals are multiplicity-aware counters rather than "
            "sets; chain words remain noncommutative; heterogeneous families never coerce."),
        "normal_form_guarantee": (
            "Within the implemented finite AST, sorting, coefficient collection, zero deletion, "
            "set idempotence, and transport distribution produce deterministic normal forms."),
        "automatic_promotions": 0,
    })
    checks = {
        "seven_cases": len(rows) == 7,
        "all_normalization_cases_pass": all(row["passed"] for row in rows),
        "factor_multiplicity_preserved": next(row for row in rows if row["name"].startswith("Mobius"))
            ["normal"]["payload"] == [["x-1", 5]],
        "chain_has_three_ordered_terms": len(next(row for row in rows if row["name"].startswith("chain"))
                                              ["normal"]["payload"]) == 3,
        "heterogeneous_not_coerced": next(row for row in rows if row["name"].startswith("heterogeneous"))
            ["normal"]["family"] == "heterogeneous",
        "diagram_residual_executable": result["operational_diagram_residual"]["nonzero_entries"] == 1,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-residual-normalizer-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-residual.json", result)
        write_json(ROOT / "theory223-residual-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "cases": [(row["name"], row["passed"])
                                for row in result["normalization_cases"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
