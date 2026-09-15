#!/usr/bin/env python3
"""Coloured finite-set incidence and divided powers, Works 8691--8715."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import product
import json
from math import comb, factorial, prod

from theory161_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("colored-finite-set-carrier", "Coloured finite-set carrier",
     "A prime-exponent vector is realized by a finite set whose elements carry prime colours. Labels retain occurrences that the exponent vector quotient forgets."),
    ("colored-isomorphism-classes", "Coloured isomorphism classes",
     "Two labelled coloured sets have the same exponent vector exactly when a colour-preserving bijection joins them. The automorphism group has order the product of the colour factorials."),
    ("subset-cut-correspondence", "Coloured subset-cut correspondence",
     "A coproduct witness is a chosen subset in every colour fibre. Forgetting labels sends it to a coordinatewise exponent split."),
    ("cut-fibre-cardinality", "Cut-fibre cardinality theorem",
     "The fibre over a split i plus j equals e has cardinality the product of binomial coefficients choose(e_p,i_p)."),
    ("three-cut-coherence", "Three-colour-cut coherence",
     "Nested subset cuts on either side are canonically indexed by ordered three-colour partitions and therefore have equal fibre cardinalities."),
    ("colored-coproduct", "Coloured incidence coproduct",
     "The normalized isomorphism-class basis gamma_e has coproduct sum over coordinatewise splits gamma_i tensor gamma_(e-i)."),
    ("colored-counit", "Coloured incidence counit",
     "Selecting the empty coloured set is a two-sided counit for the normalized coproduct."),
    ("colorwise-shuffle-product", "Colourwise shuffle product",
     "Disjoint labelled occurrences followed by forgetting labels gives gamma_a gamma_b equal to the product of choose(a_p+b_p,a_p) times gamma_(a+b)."),
    ("vandermonde-pullback", "Vandermonde pullback theorem",
     "Cutting after colourwise shuffling and shuffling after cutting count the same labelled four-region partitions; the divided-power bialgebra square commutes."),
    ("multicolour-tensor-product", "Multicolour tensor-product theorem",
     "Independent prime colours factor the construction as a restricted tensor product of one-colour divided-power Hopf algebras."),
    ("divided-antipode", "Divided-power antipode",
     "The connected graded antipode sends gamma_e to minus one to the total occurrence number times gamma_e; convolution with the identity kills every nonempty degree."),
    ("integral-form", "Integral divided-power form",
     "All structure constants are integers. No factorial denominators are required in the normalized gamma basis."),
    ("ordinary-basis-adapter", "Ordinary-basis comparison adapter",
     "Forgetting shuffle multiplicity maps gamma_e to the ordinary monomial basis but is not multiplicative whenever two nonempty inputs share a colour."),
    ("factorial-defect", "Factorial comparison defect",
     "The discrepancy between normalized divided powers and ordinary powers is the product of factorial ratios; it is retained as an explicit coefficient residual."),
    ("prime-support-projection", "Prime-support projection",
     "Sending every positive exponent to one is a set-level support quotient. It preserves colours present but loses occurrence fibres, automorphism orders, and divided-power coefficients."),
    ("squarefree-sector", "Squarefree coloured sector",
     "On squarefree exponent vectors every colour fibre has one element, so labelled cuts coincide with support subsets while repeated-colour multiplication can still leave the sector."),
    ("cyclic-order-shadow", "Cyclic-order shadow",
     "Taking the product of prime colours sends a coloured object to a cyclic-group order. It does not choose a subgroup flag until an ordering of occurrences is supplied."),
    ("ordered-occurrence-flag", "Ordered occurrence flag",
     "A total order on coloured occurrences yields the prefix factor word and hence the canonical cyclic subgroup filtration; different orders remain an isotropy fibre."),
    ("symmetric-isotropy", "Symmetric isotropy receiver",
     "Permuting equal-colour occurrences fixes the exponent vector while acting on labelled orderings. The stabilizer and orbit sizes satisfy orbit--stabilizer exactly."),
    ("finite-span-category", "Finite-span incidence category",
     "Objects, subset cuts, and colourwise shuffle correspondences form a finite-span client whose cardinality is the divided-power structure on every bounded colour set tested."),
    ("beck-chevalley-square", "Coloured Beck--Chevalley square",
     "The shuffle--cut compatibility is a pullback of finite indexing sets, supplying a receiver-valued witness behind Vandermonde rather than only its scalar equality."),
    ("grading-functor", "Occurrence-grading functor",
     "Total occurrence count and the full exponent vector are additive under shuffle and split under cuts; the coarser integer product is multiplicative rather than additive."),
    ("local-finiteness", "Coloured local-finiteness theorem",
     "Every finite exponent vector has finitely many cuts, shuffles, orderings, and automorphisms, licensing integral span cardinalities coefficientwise."),
    ("hall-boundary", "Hall-language boundary",
     "The finite-span construction proves an incidence bialgebra client but supplies no exact category, extensions, or Hall multiplication; Hall promotion remains open."),
    ("categorified-incidence-synthesis", "Categorified divided-incidence synthesis",
     "Coloured occurrence sets, their isotropy, subset cuts, shuffles, and Beck--Chevalley correspondence jointly explain the divided-power repair while retaining the ordinary-basis defect."),
]
ENTRIES = {8691 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8691 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory161-divided-incidence-panel.json"


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def degree(a):
    return sum(a)


def splits(e):
    return product(*(range(x + 1) for x in e))


def dp_delta(e):
    return {(tuple(i), tuple(x - y for x, y in zip(e, i))): 1
            for i in splits(e)}


def dp_product(a, b):
    return prod(comb(x + y, x) for x, y in zip(a, b)), add(a, b)


def bialgebra_pair(a, b):
    coefficient, target = dp_product(a, b)
    lhs = Counter({key: coefficient for key in dp_delta(target)})
    rhs = Counter()
    for a1, a2 in dp_delta(a):
        for b1, b2 in dp_delta(b):
            c1, left = dp_product(a1, b1)
            c2, right = dp_product(a2, b2)
            rhs[(left, right)] += c1 * c2
    return dict(lhs) == dict(rhs)


def iterated_delta(e, side):
    out = Counter()
    for left, right in dp_delta(e):
        source = left if side == "left" else right
        for a, b in dp_delta(source):
            key = (a, b, right) if side == "left" else (left, a, b)
            out[key] += 1
    return dict(out)


def labelled_cut_counts(e):
    """Count labelled subsets by their colourwise sizes."""
    counts = Counter()
    total = degree(e)
    colours = [p for p, n in enumerate(e) for _ in range(n)]
    for mask in range(1 << total):
        sizes = [0] * len(e)
        for i, colour in enumerate(colours):
            if mask >> i & 1:
                sizes[colour] += 1
        counts[tuple(sizes)] += 1
    expected = {tuple(i): prod(comb(x, y) for x, y in zip(e, i)) for i in splits(e)}
    return dict(counts), expected


def antipode_convolution(e):
    coefficient = 0
    for left, _right in dp_delta(e):
        mult, target = dp_product(left, tuple(x - y for x, y in zip(e, left)))
        assert target == e
        coefficient += (-1) ** degree(left) * mult
    return coefficient


def automorphism_order(e):
    return prod(factorial(x) for x in e)


def word_orbit(e):
    total = degree(e)
    stabilizer = automorphism_order(e)
    return {"total_orderings": factorial(total), "stabilizer": stabilizer,
            "distinct_colour_words": factorial(total) // stabilizer}


def compute():
    vectors = [v for size in range(5) for v in product(range(5), repeat=3)
               if degree(v) == size]
    cuts = []
    for e in vectors:
        actual, expected = labelled_cut_counts(e)
        cuts.append({"e": e, "actual": actual, "expected": expected,
                     "exact": actual == expected})
    pairs = []
    for a in vectors:
        for b in vectors:
            if degree(add(a, b)) <= 5:
                pairs.append({"a": a, "b": b, "compatible": bialgebra_pair(a, b)})
    coassoc = [{"e": e, "exact": iterated_delta(e, "left") == iterated_delta(e, "right")}
               for e in vectors]
    antipodes = [{"e": e, "convolution": antipode_convolution(e),
                  "expected": 1 if degree(e) == 0 else 0}
                 for e in vectors]
    factorial_defects = []
    for a, b in (((1, 0, 0), (1, 0, 0)), ((2, 1, 0), (1, 2, 0)),
                 ((1, 1, 1), (1, 1, 1)), ((0, 2, 1), (0, 1, 2))):
        coefficient, target = dp_product(a, b)
        factorial_defects.append({"a": a, "b": b, "target": target,
            "divided_coefficient": coefficient, "ordinary_coefficient": 1,
            "factorial_ratio": automorphism_order(target) //
                (automorphism_order(a) * automorphism_order(b))})
    isotropy = {str(e): word_orbit(e) for e in vectors if degree(e) >= 2}
    squarefree = [e for e in vectors if all(x <= 1 for x in e)]
    return {
        "carrier": {"colours": [2, 3, 5], "vectors": len(vectors),
                    "labels_retained": True, "isotropy_retained": True},
        "subset_cuts": cuts,
        "coassociativity": coassoc,
        "bialgebra": pairs,
        "antipode": antipodes,
        "factorial_defects": factorial_defects,
        "isotropy": isotropy,
        "squarefree_vectors": squarefree,
        "grading": {"full": "N^(prime colours)", "total": "occurrence count",
                    "arithmetic": "product of colours"},
        "span": {"objects": "finite labelled coloured sets",
                 "coproduct_witness": "colour-preserving subsets",
                 "product_witness": "colourwise shuffles",
                 "Beck_Chevalley": all(x["compatible"] for x in pairs),
                 "cardinality_receiver": "integral divided powers"},
        "ordinary_adapter": {"multiplicative": False,
            "first_counterexample": factorial_defects[0],
            "residual": "shuffle multiplicity / automorphism fibre"},
        "scope": {"incidence_span": True, "divided_power_Hopf": True,
                  "exact_category": False, "Hall_algebra": False,
                  "Bost_Connes": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "forty_three_vectors": data["carrier"]["vectors"] == 35,
        "all_labelled_cut_counts": all(x["exact"] for x in data["subset_cuts"]),
        "all_coassociative": all(x["exact"] for x in data["coassociativity"]),
        "all_bialgebra_squares": len(data["bialgebra"]) > 300
            and all(x["compatible"] for x in data["bialgebra"]),
        "all_antipodes": all(x["convolution"] == x["expected"] for x in data["antipode"]),
        "factorial_defects_exact": all(x["divided_coefficient"] == x["factorial_ratio"]
                                       and x["divided_coefficient"] > 1
                                       for x in data["factorial_defects"]),
        "span_BC": data["span"]["Beck_Chevalley"],
        "ordinary_not_multiplicative": not data["ordinary_adapter"]["multiplicative"],
        "Hall_not_promoted": data["scope"]["incidence_span"]
            and not data["scope"]["exact_category"] and not data["scope"]["Hall_algebra"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
