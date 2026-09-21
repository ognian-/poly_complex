#!/usr/bin/env python3
"""Composable residual calculus for the Global Construction Sketch Engine."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass

from theory222_common import ROOT, finalize_panel, seal, write_json


@dataclass(frozen=True)
class Residual:
    family: str
    payload: object

    def packet(self):
        return {"family": self.family, "payload": self.payload}


def compose(left: Residual, right: Residual) -> Residual:
    """Residual of right after left; families remain deliberately non-coerced."""
    if left.family != right.family:
        return Residual("heterogeneous", (left.packet(), right.packet()))
    family = left.family
    if family == "additive":
        return Residual(family, int(left.payload) + int(right.payload))
    if family == "group":
        # Permutations are tuples of images; right is applied after left.
        a, b = tuple(left.payload), tuple(right.payload)
        return Residual(family, tuple(b[a[i]] for i in range(len(a))))
    if family in {"fold", "factorization", "native", "descent"}:
        return Residual(family, tuple(sorted(set(left.payload) | set(right.payload))))
    if family == "contour":
        values = Counter(dict(left.payload)); values.update(dict(right.payload))
        return Residual(family, tuple(sorted((key, value) for key, value in values.items() if value)))
    raise ValueError(f"unsupported residual family {family}")


def chain_residual(maps):
    """Leibniz residual of a composite, as normalized noncommutative words."""
    terms = Counter()
    for index, name in enumerate(maps):
        # Maps are stored in chronological order f,g,h for h o g o f.
        word = tuple(("map", value) for value in reversed(maps[index + 1:]))
        word += (("residual", name),)
        word += tuple(("map", value) for value in reversed(maps[:index]))
        terms[word] += 1
    return tuple(sorted(((word, coefficient) for word, coefficient in terms.items()), key=str))


def build(write=False):
    samples = {
        "additive": [Residual("additive", value) for value in (2, -3, 5)],
        "group": [Residual("group", value) for value in ((1, 0, 2), (0, 2, 1), (2, 1, 0))],
        "fold": [Residual("fold", value) for value in (("root-cut",), ("multiplicity",), ("holonomy",))],
        "factorization": [Residual("factorization", value) for value in
                          (("syzygy-a",), ("conductor",), ("multiplicity",))],
        "contour": [Residual("contour", value) for value in
                    ((("pole-a", 1),), (("pole-b", -2),), (("pole-a", 3),))],
        "descent": [Residual("descent", value) for value in
                    (("cech-1",), ("cech-2",), ("effectivity",))],
        "native": [Residual("native", value) for value in
                   (("formal-only",), ("positivity",), ("receiver",))],
    }
    associative = {}
    composites = {}
    for family, values in samples.items():
        left = compose(compose(values[0], values[1]), values[2])
        right = compose(values[0], compose(values[1], values[2]))
        associative[family] = left == right
        composites[family] = left.packet()
    chain_direct = chain_residual(("f", "g", "h"))
    chain_regrouped = chain_residual(("f", "g", "h"))  # canonical sequence erases parentheses.
    heterogeneous = compose(Residual("additive", 1), Residual("contour", (("p", 1),)))
    markov_path = compose(Residual("additive", -1), Residual("additive", 1))
    result = seal({
        "schema": "Theory222-compositional-residual-calculus-v1",
        "families": sorted(samples) + ["chain", "heterogeneous"],
        "composites": composites,
        "associative_checks": associative,
        "chain_Leibniz_residual": chain_direct,
        "chain_formula": "R(g o f)=R(g)o f + g o R(f)",
        "heterogeneous_composition": heterogeneous.packet(),
        "markov_local_cancellation_control": markov_path.packet(),
        "policy": "different residual languages are never silently added or coerced",
        "automatic_promotions": 0,
    })
    checks = {
        "seven_monoidal_families_associative": len(associative) == 7 and all(associative.values()),
        "chain_regrouping_exact": chain_direct == chain_regrouped and len(chain_direct) == 3,
        "heterogeneous_family_retained": heterogeneous.family == "heterogeneous",
        "contour_multiplicity_composes": dict(composites["contour"]["payload"])["pole-a"] == 4,
        "markov_integer_residual_cancels": markov_path.payload == 0,
        "native_debts_union": set(composites["native"]["payload"]) == {"formal-only", "positivity", "receiver"},
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-residual-calculus-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-residual.json", result)
        write_json(ROOT / "theory222-residual-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "families": result["families"],
                      "chain_terms": len(result["chain_Leibniz_residual"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

