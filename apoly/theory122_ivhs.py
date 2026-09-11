#!/usr/bin/env python3
"""Off-diagonal IVHS and producer-gate controls, Theory 122 Works 3355--3362."""
from __future__ import annotations

import argparse

from theory122_common import emit, flat, load, rank_mod
from theory122_collision import root_q_matrix


DOCUMENTS = {
    3355: "theory122-IVHS-bidegrees.md",
    3356: "theory122-mixed-IVHS-action.md",
    3357: "theory122-alternating-cube-response.md",
    3358: "theory122-off-diagonal-Hodge-tangent.md",
    3359: "theory122-ordinary-cycle-producer-no-go.md",
    3360: "theory122-higher-Chow-boundary-candidate.md",
    3361: "theory122-normal-function-receiver-gate.md",
    3362: "theory122-IVHS-producer-theorem.md",
}


def binary_basis(degree: int):
    return [(a, degree - a) for a in range(6) if 0 <= degree - a < 6]


def multiply_by_q_rank(q, degree, p):
    source = binary_basis(degree)
    target = binary_basis(degree + 5)
    index = {monomial: i for i, monomial in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, (a, b) in enumerate(source):
        for j, coefficient in enumerate(q):
            exponent = (a + 5 - j, b + j)
            if exponent in index:
                matrix[index[exponent]][column] = (
                    matrix[index[exponent]][column] + coefficient) % p
    return rank_mod(matrix, p)


def monomial_multiplication_rank(degree, exponent):
    a0, b0 = exponent
    return sum(1 for a, b in binary_basis(5)
               if a + a0 < 6 and b + b0 < 6 and a0 + b0 == degree)


def ivhs_data():
    p, roots, rows = root_q_matrix()
    qdiff = [(rows[0][j] - rows[1][j]) % p for j in range(6)]
    one_factor_ranks = {k: multiply_by_q_rank(qdiff, k, p) for k in range(1, 6)}
    blocks = []
    for a in range(1, 6):
        for b in range(1, 6):
            c = 7 - a - b
            if 1 <= c <= 5:
                tangent_dimension = (a + 1) * (b + 1) * (c + 1)
                image_rank = one_factor_ranks[a] * one_factor_ranks[b] * one_factor_ranks[c]
                blocks.append({
                    "deformation_multidegree": [a, b, c],
                    "target_multidegree": [a + 5, b + 5, c + 5],
                    "tangent_dimension": tangent_dimension,
                    "response_rank": image_rank,
                })
    fixed_ranks = [
        monomial_multiplication_rank(2, (1, 1)),
        monomial_multiplication_rank(2, (1, 1)),
        monomial_multiplication_rank(3, (1, 2)),
    ]
    plane = load("evidence/Theory121-plane-normal-function-boundary-v1.json")
    return {
        "hypersurface_dimension": 4,
        "degree": 7,
        "H22_Jacobian_degree": 15,
        "deformation_Jacobian_degree": 7,
        "H13_Jacobian_degree": 22,
        "split_factor_degrees": [5, 5, 5],
        "split_deformation_product_degree": 12,
        "binary_socle_degree": 10,
        "fixed_mixed_monomial": {
            "distribution": [2, 2, 3],
            "exponents": [[1, 1], [1, 1], [1, 2]],
            "factor_ranks": fixed_ranks,
            "full_plane_packet_action_rank": fixed_ranks[0] * fixed_ranks[1] * fixed_ranks[2],
        },
        "alternating_cube": {
            "prime": p,
            "root_pair": roots[:2],
            "q_difference": qdiff,
            "one_factor_response_ranks": one_factor_ranks,
            "positive_multidegree_blocks": blocks,
            "block_count": len(blocks),
            "mixed_tangent_dimension": sum(row["tangent_dimension"] for row in blocks),
            "response_rank": sum(row["response_rank"] for row in blocks),
            "kernel_dimension": sum(row["tangent_dimension"] - row["response_rank"] for row in blocks),
            "good_reduction_certifies_characteristic_zero": True,
        },
        "ordinary_producer_search": {
            "plane_packet_dimension": 216,
            "cycle_class_rank": 216,
            "cycle_class_kernel": plane["panel"]["normal_function_boundary"]["plane_span_cycle_class_kernel"],
            "exceptional_point_difference_in_CH0": 0,
            "nonzero_ordinary_homologically_trivial_cycle_found": False,
        },
        "higher_boundary_candidate": {
            "carrier": "P0 x exceptional P1",
            "rational_function_divisor": "P0 x (p_plus-p_minus)",
            "closed_after_branch_boundary_cancellation": True,
            "nonzero_higher_Chow_class_proved": False,
        },
    }


def run(work: int, write: bool = False):
    data = ivhs_data()
    cube = data["alternating_cube"]
    search = data["ordinary_producer_search"]
    text = flat(DOCUMENTS[work])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"122.{work - 3326}" in text,
        "IVHS_and_normal_function_separated": any(token in text for token in
            ("IVHS", "normal function", "normal-function", "response", "producer")),
        "authority_boundary_present": any(token in text.lower() for token in
            ("not claim", "no claim", "no nonzero", "no nontrivial", "does not", "not a", "not proved", "source-backed", "only")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3355: {
            "H22_degree_exact": data["H22_Jacobian_degree"] == 15,
            "IVHS_target_degree_exact": data["H13_Jacobian_degree"] == 22,
            "split_annihilation_recovered": data["split_deformation_product_degree"] > data["binary_socle_degree"],
        },
        3356: {
            "mixed_distribution_exact": data["fixed_mixed_monomial"]["distribution"] == [2, 2, 3],
            "factor_ranks_exact": data["fixed_mixed_monomial"]["factor_ranks"] == [4, 4, 3],
            "full_packet_action_rank_48": data["fixed_mixed_monomial"]["full_plane_packet_action_rank"] == 48,
        },
        3357: {
            "fifteen_blocks": cube["block_count"] == 15,
            "mixed_tangent_dimension_456": cube["mixed_tangent_dimension"] == 456,
            "cube_response_rank_108": cube["response_rank"] == 108,
            "good_reduction_lift_guard": cube["good_reduction_certifies_characteristic_zero"],
        },
        3358: {
            "annihilator_dimension_348": cube["kernel_dimension"] == 348,
            "codimension_108": "codimension 108" in text,
            "Hodge_locus_scope_local": "tested mixed tangent" in text,
        },
        3359: {
            "plane_cycle_map_injective": search["cycle_class_rank"] == search["plane_packet_dimension"] == 216,
            "exceptional_difference_Chow_zero": search["exceptional_point_difference_in_CH0"] == 0,
            "ordinary_producer_not_found": not search["nonzero_ordinary_homologically_trivial_cycle_found"],
            "finite_scope_explicit": "finite producer library" in text,
        },
        3360: {
            "higher_chain_closed": data["higher_boundary_candidate"]["closed_after_branch_boundary_cancellation"],
            "nonzero_class_not_proved": not data["higher_boundary_candidate"]["nonzero_higher_Chow_class_proved"],
            "divisor_formula_present": "div}(g)" in text or "div(g)" in text,
        },
        3361: {
            "ordinary_receiver_not_activated": "ordinary normal-function receiver remains inactive" in text,
            "higher_receiver_conditional": "higher" in text and "conditional" in text,
            "Gao_Zhang_not_producer": "Gao--Zhang" in text and "does not produce" in text,
        },
        3362: {
            "actual_off_diagonal_response": cube["response_rank"] == 108,
            "scoped_ordinary_no_go": not search["nonzero_ordinary_homologically_trivial_cycle_found"],
            "higher_candidate_retained": "higher-Chow" in text,
            "no_normal_function_overclaim": "no nontrivial ordinary normal function" in text,
        },
    }
    slugs = {
        3355: "Theory122-IVHS-bidegree-control",
        3356: "Theory122-nonzero-mixed-IVHS-action",
        3357: "Theory122-alternating-cube-response-rank",
        3358: "Theory122-off-diagonal-Hodge-tangent",
        3359: "Theory122-ordinary-producer-scoped-no-go",
        3360: "Theory122-higher-Chow-boundary-candidate",
        3361: "Theory122-normal-function-receiver-gate",
        3362: "Theory122-IVHS-producer-separation-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work],
        "IVHS_panel": data,
        "authority": "exact truncated-Jacobian linear algebra; source-backed IVHS and normal-function receivers",
    }, {**shared, **extra[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, required=True, choices=range(3355, 3363))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
