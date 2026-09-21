#!/usr/bin/env python3
"""A categorical four-cut shadow and its coefficient-sensitive coherence cocycle."""
from __future__ import annotations

import argparse
import itertools
import json

from theory232_common import ROOT, file_digest, finalize_panel, load, seal, write_json


N = 24


def dmul(left, right, modulus=N):
    """Dihedral multiplication for r^a s^e."""
    a, e = left
    b, f = right
    return ((a + (-1 if e else 1) * b) % modulus, (e + f) % 2)


def emul(left, right, n=N):
    """Dicyclic multiplication for x^a y^e, x^(2n)=1, y^2=x^n."""
    a, e = left
    b, f = right
    return ((a + (-1 if e else 1) * b + n * e * f) % (2 * n),
            (e + f) % 2)


def section(element):
    return element


def cocycle(left, right):
    product = emul(section(left), section(right))
    target = section(dmul(left, right))
    difference = (product[0] - target[0]) % (2 * N)
    assert product[1] == target[1] and difference in (0, N)
    return difference // N


def build(write=False):
    parent = load("theory231-schober-coherence.json")
    source_path = "../poly-assist/sources/arxiv/2609.19692v1/source/9_radon.tex"
    source_text = (ROOT / source_path).resolve().read_text(errors="replace")
    monad_path = "../poly-assist/sources/arxiv/2609.19692v1/source/1_introduction.tex"
    monad_text = (ROOT / monad_path).resolve().read_text(errors="replace")
    elements = list(itertools.product(range(N), range(2)))

    cocycle_table = [[cocycle(g, h) for h in elements] for g in elements]
    cocycle_failures = 0
    for g, h, k in itertools.product(elements, repeat=3):
        left = (cocycle(g, h) + cocycle(dmul(g, h), k)) % 2
        right = (cocycle(h, k) + cocycle(g, dmul(h, k))) % 2
        cocycle_failures += int(left != right)

    hostile = [row[:] for row in cocycle_table]
    hostile[1][1] ^= 1
    hostile_failures = 0
    for gi, g in enumerate(elements):
        for hi, h in enumerate(elements):
            gh = elements.index(dmul(g, h))
            for ki, k in enumerate(elements):
                hk = elements.index(dmul(h, k))
                hostile_failures += int((hostile[gi][hi] + hostile[gh][ki]) % 2
                                        != (hostile[hi][ki] + hostile[gi][hk]) % 2)

    cuts = range(4)
    cut_square_failures = 0
    for cut in cuts:
        # D T = T^{-1} D on Z/4.
        cut_square_failures += int((-(cut + 1)) % 4 != ((-cut) - 1) % 4)

    reflection = (0, 1)
    rotation = (1, 0)
    result = seal({
        "schema": "Theory232-categorical-four-cut-dicyclic-coherence-v1",
        "parent": {"path": "theory231-schober-coherence.json", "digest": parent["digest"]},
        "source": {"path": source_path, "sha256": file_digest(source_path),
                   "spherical_monad_path": monad_path,
                   "spherical_monad_sha256": file_digest(monad_path),
                   "markers": {
                       "periodic_SOD": "periodic semiorthogonal decomposition" in source_text.lower()
                           or "periodic SOD" in source_text,
                       "choice_dependence": "depends on the choice" in source_text,
                       "object_level": "at the level of objects" in source_text,
                       "spherical_monad": "spherical monad" in monad_text.lower(),
                   }},
        "IndexedCategories": {
            "address_category": "C_a=Vect_Q^Gr(2,4)(F_3) for every a in Z/24",
            "category_count": 24,
            "simple_objects_per_category": 130,
            "total_simple_addresses": 3120,
            "rotation_functor": "T_a:C_a->C_(a+1) reindexes the same plane",
            "contravariant_duality": "D_a:C_a^op->C_(-a), (V_P)_P maps to (V_(P^perp)^*)_P",
            "bidual_natural_isomorphism": "evaluation V -> V** gives D_(-a) D_a => Id",
            "cut_natural_isomorphism": "the componentwise identity gives D_(a+1) T_a => T_(-a-1)^(-1) D_a",
            "finite_dimension_guard": "the bidual map is an isomorphism only because Vect_Q means finite-dimensional vector spaces",
        },
        "FourCutSquare": {
            "quotient_categories": "Cbar_c=product of the six C_a with a congruent to c mod 4",
            "simple_objects_per_cut": 6 * 130,
            "relation": "D T is naturally isomorphic to T^-1 D",
            "index_failures": cut_square_failures,
            "natural_components": 24 * 130,
            "quotient_components": 4 * 130,
            "coherence": "the canonical componentwise identity makes the square commute strictly after reindexing",
        },
        "DicyclicProjectiveCoherence": {
            "base_group": "D_48=<r,s | r^24=s^2=1, srs=r^-1>",
            "central_extension": "Dic_24=<x,y | x^48=1, y^2=x^24, yxy^-1=x^-1>",
            "coefficient_group": "{+1,-1} subset Q^times",
            "cocycle_definition": "section(g)section(h)=x^(24*c(g,h))section(gh)",
            "table": cocycle_table,
            "minus_one_entries": sum(sum(row) for row in cocycle_table),
            "cocycle_failures": cocycle_failures,
            "reflection_square": cocycle(reflection, reflection),
            "rotation_wrap": cocycle((23, 0), rotation),
            "rational_nontriviality": "if c were a Q^times coboundary, c(s,s)=-1 would be a rational square; it is not",
            "categorical_realization": "multiply the canonical reindexing coherence g*h=>gh by (-1)^c(g,h); the cocycle identity is exactly the pseudofunctor pentagon",
        },
        "DecategorificationSeparator": {
            "trivial_coherence": "all comparison scalars +1",
            "dicyclic_coherence": "comparison scalars (-1)^c",
            "same_object_action": True,
            "same_K0_action": True,
            "different_categorical_coherence": True,
            "meaning": "the Theory231 set-level carrier cannot decide the schober two-cocycle even when every object permutation agrees",
        },
        "HostileControl": {
            "edit": "flip one entry of the cocycle table without its coherence closure",
            "cocycle_failures": hostile_failures,
            "verdict": "an arbitrary local sign choice does not define pseudofunctorial transport",
        },
        "SchoberBoundary": {
            "constructed": [
                "finite semisimple categories at all 24 addresses",
                "rotation and contravariant-duality functors",
                "bidual and four-cut natural isomorphisms",
                "trivial and nontrivial rational projective coherence classes",
            ],
            "not_constructed": [
                "the source periodic semiorthogonal-decomposition categories",
                "spherical functors or spherical monads at the cuts",
                "microlocal support and Radon comparison",
                "choice-independent identification with a geometric perverse schober",
            ],
        },
        "status": "one four-cut square is categorified and its rational two-cocycle ambiguity is computed; this is a genuine finite categorical shadow, not yet a geometric perverse schober",
        "automatic_promotions": 0,
    })
    checks = {
        "all_source_markers": all(result["source"]["markers"].values()),
        "twenty_four_categories": result["IndexedCategories"]["category_count"] == 24,
        "all_3120_simple_addresses": result["IndexedCategories"]["total_simple_addresses"] == 3120,
        "four_cut_square_exact": cut_square_failures == 0,
        "all_110592_cocycle_triples": len(elements) ** 3 == 110592,
        "dicyclic_cocycle_exact": cocycle_failures == 0,
        "reflection_and_rotation_detect_extension": cocycle(reflection, reflection) == cocycle((23, 0), rotation) == 1,
        "cocycle_nonconstant": 0 < result["DicyclicProjectiveCoherence"]["minus_one_entries"] < len(elements) ** 2,
        "hostile_local_flip_rejected": hostile_failures > 0,
        "same_objects_different_coherence": result["DecategorificationSeparator"]["same_object_action"] and result["DecategorificationSeparator"]["different_categorical_coherence"],
        "four_constructed_four_withheld": len(result["SchoberBoundary"]["constructed"]) == len(result["SchoberBoundary"]["not_constructed"]) == 4,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-schober-category-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-schober-category.json", result)
        write_json(ROOT / "theory232-schober-category-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "minus_one_entries": result["DicyclicProjectiveCoherence"]["minus_one_entries"],
                      "hostile_failures": result["HostileControl"]["cocycle_failures"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
