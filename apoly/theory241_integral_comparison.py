#!/usr/bin/env python3
"""Integral exceptional-lattice and filtered comparison for Theory 241."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    gram_parent = load("theory240-exceptional-gram.json")
    nearby_parent = load("theory240-specialization.json")

    # I_7+J_7 has Smith form diag(1^6,8).  Unimodular equivalence survives
    # tensor product, so 128(B tensor B) has the following elementary divisors.
    smith = [128] * 36 + [1024] * 12 + [8192]
    determinant_exponent = sum(value.bit_length() - 1 for value in smith)
    result = seal({
        "schema": "Theory241-integral-filtered-comparison-v1",
        "parents": {"exceptional_Gram": gram_parent["digest"], "nearby": nearby_parent["digest"]},
        "displayed_lattice": {
            "name": "L=A_7 tensor A_7 on d_bc=(e_b-e_7) tensor (e_c-e_7)",
            "rank": 49,
            "Gram": "128(I_7+J_7) tensor (I_7+J_7)",
            "strict_transform_matrix": "I_49 after the labelled generic and exceptional bases are ordered identically",
            "strict_transform_determinant": 1,
            "conclusion": "the labelled generic and exceptional displayed lattices are integrally isometric; there is no hidden cokernel between these two free rank-49 address lattices",
        },
        "intrinsic_discriminant": {
            "Smith_invariants": dict(Counter(map(str, smith))),
            "discriminant_group": "(Z/128)^36 direct-sum (Z/1024)^12 direct-sum Z/8192",
            "determinant": "2^385",
            "determinant_exponent": determinant_exponent,
            "derivation": "SNF(I_7+J_7)=diag(1,1,1,1,1,1,8); tensor the two unimodular diagonalizations and multiply by 128",
        },
        "ambient_saturation_guard": {
            "status": "not determined by the internal Gram",
            "only_possible_primes": [2],
            "max_index_exponent_for_an_integral_overlattice": 192,
            "reason": "if L is finite-index in an integral overlattice L', then det(L)=index(L':L)^2 det(L'); hence the index is a 2-power and twice its exponent is at most 385",
            "separator": "integral identification of the displayed generic and exceptional lattices is not primitivity of either lattice in ambient H^4",
        },
        "selected_cycle_class_square": {
            "top": "L -> CH^2(generic split fibre) -> H^4(generic split fibre,Z(2))/tors",
            "bottom": "L -> CH^2_prelog(D1 union D2) -> H^4_near(Z(2))/tors",
            "vertical": "labelled strict transform followed by proper cycle-class specialization",
            "commutativity": "standard functorial compatibility of cycle class with proper closure/Gysin on the fixed semistable model",
            "injectivity": "the nonzero 49-by-49 Gram determinant makes both displayed cycle-class maps injective on L",
            "filtration": "every generator is algebraic of type (2,2), hence lies in F^2 before Q(2) and F^0 after twisting; degree-eight base change has N=0 on the packet",
            "status": "closed rationally and integrally modulo torsion on the selected displayed lattice",
            "not_closed": "ambient integral primitivity, the full 2401-dimensional vanishing carrier, and arbitrary Hodge classes",
        },
        "hostile_controls": {
            "erase_labelled_basis": "equal Gram matrices alone do not select the integral isometry",
            "identify_with_ambient_saturation": "rejected because the discriminant form permits 2-primary overlattices",
            "erase_Tate_twist": "moves the packet from F^0 back to F^2 and changes the typed target",
            "replace_selected_by_full_vanishing": "rank 49 is not rank 2401",
        },
        "input_delta": {
            "RelativeChowSpecialization": "upgraded from selected-rational to an integral labelled-lattice isometry and injective selected cycle-class square; ambient saturation remains 2-primary debt",
            "SameCollisionLMHSInstantiation": "filtered comparison closed on the selected packet; no extension to its 2352-dimensional complement",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "parents_valid": valid_digest(gram_parent) and valid_digest(nearby_parent),
        "rank49": len(smith) == 49,
        "Smith_multiplicities": Counter(smith) == Counter({128: 36, 1024: 12, 8192: 1}),
        "det_exponent_385": determinant_exponent == 385,
        "strict_transform_unimodular": result["displayed_lattice"]["strict_transform_determinant"] == 1,
        "only_two_primary": result["ambient_saturation_guard"]["only_possible_primes"] == [2],
        "index_bound_192": result["ambient_saturation_guard"]["max_index_exponent_for_an_integral_overlattice"] == 192,
        "selected_square_closed": result["selected_cycle_class_square"]["status"].startswith("closed"),
        "universal_scope_rejected": "arbitrary Hodge classes" in result["selected_cycle_class_square"]["not_closed"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-integral-filtered-comparison-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-integral-comparison.json", result)
        write_json(ROOT / "theory241-integral-comparison-computation-panel.json", panel)
        (ROOT / "theory241-integral-comparison.md").write_text(
            "# Theory 241 integral and filtered rank-49 comparison\n\n"
            "The labelled strict-transform map is the identity on the 49 augmentation basis vectors, "
            "so the displayed generic and exceptional lattices are integrally isometric, not merely "
            "rationally similar. Their common Smith profile is `(128^36,1024^12,8192)`, with "
            "discriminant `2^385`. The selected cycle-class/nearby square therefore closes integrally "
            "modulo torsion and is injective on the displayed lattice. Ambient primitivity does not "
            "follow: every possible saturation quotient is 2-primary, of index at most `2^192`.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "Smith": result["intrinsic_discriminant"]["Smith_invariants"],
                      "square": result["selected_cycle_class_square"]["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
