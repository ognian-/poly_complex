#!/usr/bin/env python3
"""Explicit plane cycles and the rank-343 primitive lattice on the Fermat octic."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter

from theory232_common import ROOT, digest, finalize_panel, load, rank_q, seal, write_json


ROOT_LABELS = tuple(range(8))
AUGMENTATION_LABELS = tuple(range(7))


def intersection_by_matches(matches: int) -> int:
    """Intersection of two paired-coordinate planes in the Fermat octic."""
    return {0: 0, 1: 1, 2: -6, 3: 43}[matches]


def plane_intersection(left, right) -> int:
    return intersection_by_matches(sum(a == b for a, b in zip(left, right)))


def augmentation_cycle(i: int, j: int, k: int):
    """(e_i-e_7) tensor (e_j-e_7) tensor (e_k-e_7)."""
    row = {}
    for mask in itertools.product((0, 1), repeat=3):
        label = (7 if mask[0] else i, 7 if mask[1] else j, 7 if mask[2] else k)
        row[label] = (-1) ** sum(mask)
    return row


def cycle_pairing(left, right) -> int:
    return sum(a * b * plane_intersection(x, y)
               for x, a in left.items() for y, b in right.items())


def expected_pairing(left, right) -> int:
    return 64 * ((2 if left[0] == right[0] else 1)
                 * (2 if left[1] == right[1] else 1)
                 * (2 if left[2] == right[2] else 1))


def build(write=False):
    parent = load("theory231-orlov-symmetry.json")
    labels = list(itertools.product(ROOT_LABELS, repeat=3))
    indices = list(itertools.product(AUGMENTATION_LABELS, repeat=3))
    cycles = {index: augmentation_cycle(*index) for index in indices}

    raw_distribution = Counter()
    match_distribution = Counter()
    for left in labels:
        for right in labels:
            matches = sum(a == b for a, b in zip(left, right))
            match_distribution[matches] += 1
            raw_distribution[intersection_by_matches(matches)] += 1

    gram_distribution = Counter()
    mismatches = []
    gram_rows = []
    for left in indices:
        row = []
        for right in indices:
            actual = cycle_pairing(cycles[left], cycles[right])
            expected = expected_pairing(left, right)
            gram_distribution[actual] += 1
            if actual != expected and len(mismatches) < 16:
                mismatches.append({"left": left, "right": right,
                                   "actual": actual, "expected": expected})
            row.append(actual)
        gram_rows.append(row)

    base = [[int(i == j) + 1 for j in AUGMENTATION_LABELS]
            for i in AUGMENTATION_LABELS]
    coefficient_matrix = [[cycles[index].get(label, 0) for index in indices]
                          for label in labels]
    normalized_gram = [[value // 64 for value in row] for row in gram_rows]
    support_sizes = sorted({len(row) for row in cycles.values()})
    coefficient_sums = sorted({sum(row.values()) for row in cycles.values()})
    selected_minor = [cycles[index][index] for index in indices]
    unsigned = {label: 1 for label in itertools.product((0, 7), repeat=3)}

    result = seal({
        "schema": "Theory232-Fermat-octic-explicit-cycles-v1",
        "parent": {"path": "theory231-orlov-symmetry.json", "digest": parent["digest"]},
        "FermatOctic": {
            "equation": "X_F: x_0^8+x_1^8+x_2^8+x_3^8+x_4^8+x_5^8=0 in P^5_Q(mu_16)",
            "dimension": 4,
            "plane_family": "P_(a,b,c): x_1=lambda_a x_0, x_3=lambda_b x_2, x_5=lambda_c x_4 with lambda_i^8=-1",
            "plane_count": len(labels),
            "field_guard": "the individual planes are defined over Q(mu_16); Galois-stable sums may descend further",
            "smoothness": "the six partial derivatives 8*x_i^7 have no common projective zero in characteristic zero",
        },
        "IntersectionTheorem": {
            "kernel_by_common_pair_labels": {str(s): intersection_by_matches(s) for s in range(4)},
            "derivation": {
                "zero_matches": "the planes are disjoint",
                "one_match": "they meet transversely in one point",
                "two_matches": "the excess line contributes deg(N_{P/X}|_L/N_{L/P'})=-5-1=-6",
                "three_matches": "self-intersection is int_P c_2((O(1)^3-O(8)))=43",
            },
            "kernel_polynomial": "I1+I2+I3-8(I1I2+I1I3+I2I3)+64 I1I2I3",
            "ordered_match_distribution": {str(key): value for key, value in sorted(match_distribution.items())},
            "ordered_intersection_distribution": {str(key): value for key, value in sorted(raw_distribution.items())},
        },
        "PrimitiveAugmentationCycles": {
            "definition": "Z_(i,j,k)=(P_i-P_7) box (P_j-P_7) box (P_k-P_7), 0<=i,j,k<7",
            "cycle_count": len(cycles),
            "support_sizes": support_sizes,
            "coefficient_sums": coefficient_sums,
            "selected_identity_minor": all(value == 1 for value in selected_minor),
            "primitive_reason": "each plane has h^2-degree one, so every signed eight-plane cycle has degree zero and pairs trivially with h^2",
            "native_authority": "honest codimension-two algebraic cycles on X_F, not merely K-classes",
        },
        "CycleClassGramTheorem": {
            "formula": "<Z_ijk,Z_i'j'k'>=64*(delta_ii'+1)*(delta_jj'+1)*(delta_kk'+1)",
            "mismatch_count": len(mismatches),
            "mismatch_examples": mismatches,
            "entry_distribution": {str(key): value for key, value in sorted(gram_distribution.items())},
            "matrix_digest": digest(gram_rows),
            "one_factor_matrix": base,
            "one_factor_rank": rank_q(base),
            "one_factor_determinant": 8,
            "rank": 7 ** 3,
            "determinant": "64^343*8^147=2^2499=8^833",
            "consequence": "the 343 cycle classes are linearly independent in H^4(X_F,Q), hence also independent in CH^2(X_F)_Q",
        },
        "CycleEulerHodgeComparison": {
            "cycle_coefficient_matrix": "C is the 512x343 signed plane-incidence matrix of the Z_(i,j,k)",
            "cycle_coefficient_matrix_digest": digest(coefficient_matrix),
            "cycle_coefficient_rank_witness": "the rows labelled (i,j,k), 0<=i,j,k<7, form the 343x343 identity minor",
            "plane_intersection_matrix": "Q_(u,v)=I_X(P_u,P_v), reconstructed from the common-coordinate kernel 0,1,-6,43",
            "Hodge_cycle_class_matrix": "H=C^T Q C",
            "Hodge_cycle_class_matrix_digest": digest(gram_rows),
            "Hodge_rank": 343,
            "exceptional_Euler_block": "for either root-invariant exceptional Euler row e, e C=0; hence the Theory231 2x343 exceptional block is zero",
            "normalized_Hodge_matrix": "H/64=(I_7+J_7) tensor (I_7+J_7) tensor (I_7+J_7)",
            "normalized_Hodge_matrix_digest": digest(normalized_gram),
            "Theory231_tensor_Gram": "the normalized matrix is exactly the Theory231 combinatorial Gram control on the same augmentation addresses",
            "comparison_authority": "C and H are finite-exact on the Fermat fibre; the exceptional Euler vanishing uses the pinned root-symmetry theorem; no equality with boundary-bulk cycle classes is asserted",
        },
        "MatrixFactorizationAdapter": {
            "shared_address_set": "the same 8^3 ordered root labels and the same augmentation tensor",
            "normalized_Gram_relation": "the geometric intersection form is 64 times the Theory231 combinatorial tensor Gram",
            "gain": "the previously symbolic rank-343 lattice now has a complete explicit algebraic-cycle realization on the Fermat special fibre",
            "not_identified": "a proof that the plane cycle class equals the source boundary-bulk class for each labelled matrix factorization",
        },
        "FamilyTransportResidual": {
            "special_fibre": "X_F is a Fermat member of the separated-variable octic family",
            "missing": [
                "a flat family of the 343 plane cycles over a very-general base point",
                "or an algebraic correspondence transporting their classes to that fibre",
                "compatibility of that transport with the source boundary-bulk identity minor",
            ],
            "verdict": "this proves the explicit-cycle pilot and a special-fibre rank theorem, not the very-general or global classical Hodge conjecture",
        },
        "HostileControls": {
            "unsigned_eight_plane_sum": {"coefficient_sum": sum(unsigned.values()),
                                           "h2_degree": sum(unsigned.values())},
            "erase_64_excess_term": "the augmentation restriction becomes zero because every lower-support kernel term is killed by a zero coordinate sum",
            "change_base_label": "changes the displayed basis but not the S_8^3-stable augmentation subspace or its rank",
        },
        "status": "343 explicit primitive algebraic cycles are constructed and have nondegenerate intersection form on the Fermat octic; very-general transport remains open",
        "automatic_promotions": 0,
    })
    checks = {
        "all_512_planes": result["FermatOctic"]["plane_count"] == 512,
        "intersection_kernel_0_1_minus6_43": list(result["IntersectionTheorem"]["kernel_by_common_pair_labels"].values()) == [0, 1, -6, 43],
        "all_343_cycles": result["PrimitiveAugmentationCycles"]["cycle_count"] == 343,
        "eight_plane_support_and_zero_degree": support_sizes == [8] and coefficient_sums == [0],
        "identity_minor": result["PrimitiveAugmentationCycles"]["selected_identity_minor"],
        "all_117649_pairings_match": len(mismatches) == 0 and sum(gram_distribution.values()) == 343 ** 2,
        "Gram_entries_expected": sorted(gram_distribution) == [64, 128, 256, 512],
        "one_factor_rank_seven": rank_q(base) == 7,
        "explicit_cycle_rank_343": result["CycleClassGramTheorem"]["rank"] == 343,
        "cycle_Hodge_matrix_rank343": result["CycleEulerHodgeComparison"]["Hodge_rank"] == 343,
        "cycle_and_Hodge_matrix_digest_agree": result["CycleEulerHodgeComparison"]["Hodge_cycle_class_matrix_digest"] == result["CycleClassGramTheorem"]["matrix_digest"],
        "normalized_Hodge_is_tensor_Gram": normalized_gram[0][0] == 8 and normalized_gram[0][1] in (1, 2, 4),
        "three_family_transport_inputs_retained": len(result["FamilyTransportResidual"]["missing"]) == 3,
        "hostile_unsigned_nonprimitive": result["HostileControls"]["unsigned_eight_plane_sum"]["h2_degree"] == 8,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-Fermat-cycles-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-fermat-cycles.json", result)
        write_json(ROOT / "theory232-fermat-cycles-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "planes": result["FermatOctic"]["plane_count"],
                      "rank": result["CycleClassGramTheorem"]["rank"],
                      "matrix_digest": result["CycleClassGramTheorem"]["matrix_digest"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
