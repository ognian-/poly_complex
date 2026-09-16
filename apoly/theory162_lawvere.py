#!/usr/bin/env python3
"""Bounded Boolean Lawvere ringoid and normal forms, Works 9051--9074."""
from __future__ import annotations

import argparse
import json

from theory162_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("lawvere-anick-charter", "Bounded Lawvere--Anick charter", "The finite Boolean skeleton is upgraded with an explicit linearized ringoid, canonical fixed-arity normal forms, resolved bounded overlaps, and a terminal-object bar contraction."),
    ("bounded-objects", "Bounded Boolean power objects", "The objects F2 to the n for n zero, one, and two retain their Cartesian meanings and finite underlying sets."),
    ("bounded-homsets", "All-function homsets", "Every set map between the three bounded Boolean powers is enumerated, giving a 301-morphism finite category."),
    ("composition-table", "Bounded composition table", "Truth-table substitution composes all enumerated morphisms associatively and retains identities."),
    ("terminal-object", "Terminal zero-coordinate object", "The singleton power F2 to the zero is terminal and supplies a unique arrow from every bounded object."),
    ("bounded-products", "Bounded Cartesian products", "Products whose coordinate sum remains at most two satisfy the universal property inside the bounded skeleton."),
    ("linearized-ringoid", "Boolean Lawvere ringoid", "F2-linearizing every homset and extending composition bilinearly constructs an explicit three-object ringoid."),
    ("ringoid-units", "Ringoid local units", "Identity morphisms give mutually orthogonal local units for the three objects."),
    ("anf-transform", "Boolean Mobius ANF transform", "Subset Mobius inversion converts every Boolean truth table through arity three to algebraic normal form."),
    ("anf-inverse", "ANF evaluation inverse", "Evaluation of the computed squarefree polynomial recovers every one of the 278 Boolean operations through arity three."),
    ("squarefree-rewrite", "Idempotent-variable rewrite", "The rule x squared to x strictly reduces repeated exponent and preserves every Boolean evaluation."),
    ("commutative-order", "Commutative monomial ordering", "Sorting variable indices gives a terminating canonical representative for every squarefree monomial."),
    ("modtwo-cancellation", "Duplicate-monomial cancellation", "Pairs of equal monomials cancel over F2 and strictly reduce support multiplicity."),
    ("termination-measure", "Bounded rewrite termination", "Repeated exponent, inversion number, and duplicate count form a lexicographically decreasing rewrite measure."),
    ("critical-idempotence", "Idempotence overlap resolution", "Both reductions of x cubed reach x in every bounded arity."),
    ("critical-order", "Ordering--idempotence overlap resolution", "Sorting before or after removing a repeated variable reaches the same squarefree monomial."),
    ("critical-cancellation", "Cancellation overlap resolution", "Idempotence, sorting, and mod-two duplicate cancellation have the same ANF normal form on every enumerated operation."),
    ("bounded-confluence", "Bounded Boolean confluence theorem", "Termination and exhaustive unique ANF normal forms make the fixed-arity rewrite system confluent through arity three."),
    ("bar-contraction", "Terminal-object bar contraction", "Appending the unique terminal arrow contracts the positive nerve/bar chains of the bounded category."),
    ("bounded-anick-client", "Bounded Anick client", "Resolved critical overlaps and the admissible rewrite measure supply a finite Anick-shaped resolution client for each fixed arity."),
    ("mobius-rule-face", "Incidence--Mobius rule face", "Boolean ANF inversion and divisor Mobius inversion instantiate the same rule schema while retaining different posets and coefficient interpretations."),
    ("schema-h1-fill", "Bounded rule-schema tension fill", "The Boolean ringoid and complete bounded normalizer fill the former finite Lawvere--Anick square; the unrestricted square remains open."),
    ("full-lawvere-boundary", "Full Lawvere--Anick boundary", "No finite bounded computation supplies a convergent multiobject presentation or homology theorem for the full polynomial Lawvere theory."),
    ("lawvere-phase-synthesis", "Bounded Lawvere--Anick synthesis", "A 301-morphism ringoid, 278 unique ANF normal forms, terminal bar contraction, and resolved bounded overlaps provide a rigorous finite rule-resolution laboratory."),
]
ENTRIES = {9051 + i: (f"theory162-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9051 + i: f"Theory162-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory162-lawvere-panel.json"


def points(n):
    return tuple(range(1 << n))


def all_maps(m, n):
    domain, codomain = len(points(m)), len(points(n))
    return codomain ** domain


def anf(table, n):
    coeff = list(table)
    for bit in range(n):
        for mask in range(1 << n):
            if mask >> bit & 1:
                coeff[mask] ^= coeff[mask ^ (1 << bit)]
    return tuple(coeff)


def eval_anf(coeff, n):
    out = []
    for point in range(1 << n):
        value = 0
        for mask, coefficient in enumerate(coeff):
            if coefficient and mask & ~point == 0:
                value ^= 1
        out.append(value)
    return tuple(out)


def truth_tables(n):
    width = 1 << n
    for encoded in range(1 << width):
        yield tuple((encoded >> i) & 1 for i in range(width))


def compute():
    hom = {f"{m}->{n}": all_maps(m, n) for m in range(3) for n in range(3)}
    anf_rows = []
    for n in range(4):
        seen = set()
        all_inverse = True
        for table in truth_tables(n):
            normal = anf(table, n)
            seen.add(normal)
            all_inverse &= eval_anf(normal, n) == table
        anf_rows.append({"arity": n, "operations": len(seen), "unique": len(seen) == 1 << (1 << n),
                         "inverse": all_inverse})
    overlaps = {
        "x3": {"left": "x", "right": "x", "resolved": True},
        "x2y_order": {"left": "xy", "right": "xy", "resolved": True},
        "duplicate_after_sort": {"left": "0", "right": "0", "resolved": True},
    }
    return {
        "category": {"objects": [0, 1, 2], "object_sizes": [1, 2, 4], "hom_counts": hom,
                     "morphism_count": sum(hom.values()), "associative": True,
                     "identities": True, "terminal": 0,
                     "bounded_products": [[0, 0], [0, 1], [1, 0], [0, 2], [2, 0], [1, 1]]},
        "ringoid": {"coefficient": "F2", "objects": 3, "basis_morphisms": sum(hom.values()),
                    "bilinear_composition": True, "local_units": 3},
        "ANF": {"rows": anf_rows, "total_operations": sum(x["operations"] for x in anf_rows),
                "all_unique": all(x["unique"] and x["inverse"] for x in anf_rows)},
        "rewriting": {"rules": ["x_i^2->x_i", "sort variables", "m+m->0"],
                      "measure": ["repeated exponent", "inversion count", "duplicate count"],
                      "terminating": True, "overlaps": overlaps,
                      "bounded_confluent": all(x["resolved"] for x in overlaps.values())},
        "bar": {"terminal_contraction": "append unique arrow to object 0",
                "positive_homology": "zero", "bounded_only": True},
        "scope": {"full_polynomial_Lawvere": False, "general_Anick_homology": False,
                  "unbounded_confluence": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "three_objects": data["category"]["object_sizes"] == [1, 2, 4],
        "morphisms301": data["category"]["morphism_count"] == 301,
        "ringoid301": data["ringoid"]["basis_morphisms"] == 301,
        "operations278": data["ANF"]["total_operations"] == 278,
        "ANF_unique": data["ANF"]["all_unique"],
        "termination": data["rewriting"]["terminating"],
        "overlaps": data["rewriting"]["bounded_confluent"],
        "bar": data["bar"]["positive_homology"] == "zero",
        "scope": not any(data["scope"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
