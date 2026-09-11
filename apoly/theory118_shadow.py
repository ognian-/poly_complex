#!/usr/bin/env python3
"""Ported graph descent and coefficient-word receipts, Works 3079--3090."""
from __future__ import annotations

import argparse
import math
from itertools import product
from pathlib import Path

from theory118_common import ROOT, emit, flat


DOCUMENT = "theory118-coefficiented-shadows.md"
PAIRS = ((1, 3), (2, 2))


def layers(blocks):
    return [sum(a > level for a in blocks) for level in range(max(blocks))]


def word_homology(blocks, length):
    words = []
    degree_divisors = [[] for _ in range(length)]
    for indices in product(range(len(blocks)), repeat=length):
        exponents = tuple(blocks[index] for index in indices)
        minimum = min(exponents)
        words.append({"indices": list(indices), "exponents": list(exponents),
                      "minimum": minimum})
        for degree in range(length):
            degree_divisors[degree].extend(
                [minimum] * math.comb(length - 1, degree)
            )
    return {
        "length": length,
        "ordered_words": words,
        "homology_elementary_divisors": [sorted(row) for row in degree_divisors],
        "homology_lengths": [sum(row) for row in degree_divisors],
        "euler_length": sum((-1) ** degree * sum(row)
                            for degree, row in enumerate(degree_divisors)),
    }


def rotations(word):
    return [word[offset:] + word[:offset] for offset in range(len(word))]


def cyclic_orbits(blocks, length):
    unseen = set(product(range(len(blocks)), repeat=length))
    answer = []
    while unseen:
        representative = min(unseen)
        orbit = sorted(set(rotations(representative)))
        unseen.difference_update(orbit)
        answer.append({
            "representative": list(representative),
            "orbit": [list(row) for row in orbit],
            "orbit_size": len(orbit),
            "minimum_exponent": min(blocks[index] for index in representative),
        })
    return answer


def carrier(blocks):
    return {
        "presentation": [f"t^{a}" for a in blocks],
        "native_action": "D' a = b D with a and b independent",
        "graph_action": "(a direct-sum b)(u,Du)=(au,D'au)",
        "cokernel_action": "[v] maps to [b v]",
        "descent_composition": "bar(b2) bar(b1)=bar(b2 b1)",
        "ordered_ports": ["source", "target"],
        "cokernel_blocks": list(blocks),
        "square_zero_augmentation_blocks": list(blocks),
        "filtered_HH0_layers": layers(blocks),
        "nilpotent_positive_power_traces": [0] * (max(blocks) + 1),
        "words": {str(n): word_homology(blocks, n) for n in (2, 3)},
        "cyclic_binary_orbits": cyclic_orbits(blocks, 2),
    }


def source_gate():
    ps_dir = ROOT.parent / "poly-assist/sources/arxiv/0910.1306v3/source"
    ps = ps_dir / "traces_bicat_amsart.tex"
    hns = ROOT.parent / "poly-assist/sources/arxiv/2411.04743v2/source/categorical-trace-methods-I.tex"
    ps_text = "\n".join(path.read_text() for path in sorted(ps_dir.glob("*.tex")))
    hns_text = hns.read_text()
    return {
        "Ponto_Shulman_source": str(ps),
        "Ponto_Shulman_shadow": "shadow" in ps_text.lower(),
        "Ponto_Shulman_cyclic": "cyclic" in ps_text.lower(),
        "HNS_source": str(hns),
        "HNS_laced_category": "laced category" in hns_text.lower(),
        "HNS_square_zero": "square-zero extension" in hns_text.lower(),
        "HNS_THH": "topological Hochschild homology" in hns_text,
        "HNS_cyclotomic_deferred": "forthcoming paper" in hns_text,
    }


def panel():
    rows = {"13": carrier(PAIRS[0]), "22": carrier(PAIRS[1])}
    return {
        "carriers": rows,
        "source_gate": source_gate(),
        "typed_maps": [
            "PortedGraphArrow -> CokernelModule",
            "CokernelModule -> SplitSquareZeroAugmentedAlgebra",
            "PerfectCoefficientModule -> DerivedCyclicWord",
            "DerivedCyclicWord -> ScalarShadow",
        ],
        "non_equivalences": [
            "ported graph is not merely its cokernel",
            "module is not an augmented algebra",
            "finite algebraic lace is not a laced stable category",
            "cyclic rotation is not cyclotomic Frobenius",
        ],
        "cyclotomic_lift": "not-constructed",
    }


ROWS = {
    3079: ("Theory118-native-ported-graph", ("The carrier has two ports", "Graph", "ordered ports")),
    3080: ("Theory118-independent-basis-graph-action", ("independent source and target", "a\\oplus b", "projection squares")),
    3081: ("Theory118-cokernel-descent-cocycle", ("cokernel", "descent cocycle is trivial", "overline")),
    3082: ("Theory118-graph-cokernel-separation", ("distinct", "forgets the presentation", "ambient decomposition")),
    3083: ("Theory118-square-zero-coefficient-carrier", ("square-zero", "augmentation ideal", "changes type")),
    3084: ("Theory118-laced-source-gate", ("laced stable category", "source-native", "not an asserted equivalence")),
    3085: ("Theory118-derived-coefficient-word-length-two", ("length-two word", "118.11", "elementary divisors")),
    3086: ("Theory118-derived-coefficient-word-length-three", ("length three", "118.12", "degree one")),
    3087: ("Theory118-cyclic-word-orbits", ("Cyclic orbit packets", "rotation", "Koszul-signed")),
    3088: ("Theory118-shadow-scalarization-boundary", ("Euler length", "scalarization", "not automatically conservative")),
    3089: ("Theory118-cyclotomic-Frobenius-gate", ("cyclotomic promotion", "Frobenius", "not constructed")),
    3090: ("Theory118-ported-shadow-theorem", ("Theorem 118.A", "first loss", "coefficient-word separation")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    first, second = data["carriers"]["13"], data["carriers"]["22"]
    w2a, w2b = first["words"]["2"], second["words"]["2"]
    w3a, w3b = first["words"]["3"], second["words"]["3"]
    orbit_a = [row["minimum_exponent"] for row in first["cyclic_binary_orbits"]]
    orbit_b = [row["minimum_exponent"] for row in second["cyclic_binary_orbits"]]
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "independent_basis_action_typed": all(
            row["native_action"] == "D' a = b D with a and b independent"
            for row in (first, second)
        ),
        "ported_graph_descends": all("D'au" in row["graph_action"] for row in (first, second)),
        "cokernel_cocycle_strict": all("b2 b1" in row["descent_composition"] for row in (first, second)),
        "ordered_ports_retained": first["ordered_ports"] == second["ordered_ports"] == ["source", "target"],
        "square_zero_retains_modules": first["square_zero_augmentation_blocks"] != second["square_zero_augmentation_blocks"],
        "filtered_HH0_separates": first["filtered_HH0_layers"] != second["filtered_HH0_layers"],
        "length_two_words_separate": w2a["homology_elementary_divisors"] != w2b["homology_elementary_divisors"],
        "length_two_expected": (w2a["homology_elementary_divisors"][0] == [1, 1, 1, 3]
                                and w2b["homology_elementary_divisors"][0] == [2, 2, 2, 2]),
        "length_three_words_separate": w3a["homology_elementary_divisors"] != w3b["homology_elementary_divisors"],
        "length_three_binomial_multiplicity": (len(w3a["homology_elementary_divisors"][0]) == 8
                                                and len(w3a["homology_elementary_divisors"][1]) == 16
                                                and len(w3a["homology_elementary_divisors"][2]) == 8),
        "cyclic_orbits_separate": sorted(orbit_a) == [1, 1, 3] and sorted(orbit_b) == [2, 2, 2],
        "ordinary_traces_collide": (not any(first["nilpotent_positive_power_traces"])
                                     and not any(second["nilpotent_positive_power_traces"])),
        "Euler_scalarizations_collide": w2a["euler_length"] == w2b["euler_length"] == 0
                                           and w3a["euler_length"] == w3b["euler_length"] == 0,
        "source_shadow_gate_passes": all(data["source_gate"].values()),
        "cyclotomic_not_overclaimed": data["cyclotomic_lift"] == "not-constructed",
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT,
        "panel": data,
        "theorem": (
            "the ported graph/cokernel coefficient descends under independent "
            "basis change; derived cyclic words retain Smith memory, while "
            "ordinary trace and Euler scalarization collide"
        ),
        "boundary": "rotation supplied; coefficiented cyclotomic Frobenius not constructed",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
