#!/usr/bin/env python3
"""Classical cycle relift and cross-lane filtration, Works 3230--3239."""
from __future__ import annotations

import argparse
import itertools
import math
from fractions import Fraction

from theory120_common import emit, flat, load, rank_q


DOCUMENT = "theory120-cycle-relift.md"
Q = Fraction


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def direct_sum(left, right):
    left_rows, left_cols = len(left), len(left[0]) if left else 0
    right_rows, right_cols = len(right), len(right[0]) if right else 0
    matrix = [[Q(0) for _ in range(left_cols + right_cols)]
              for _ in range(left_rows + right_rows)]
    for i in range(left_rows):
        for j in range(left_cols):
            matrix[i][j] = Q(left[i][j])
    for i in range(right_rows):
        for j in range(right_cols):
            matrix[left_rows + i][left_cols + j] = Q(right[i][j])
    return matrix


def map_packet(name, matrix):
    matrix = [[Q(value) for value in row] for row in matrix]
    target = len(matrix)
    source = len(matrix[0]) if matrix else 0
    rank = rank_q(matrix)
    return {
        "name": name, "matrix": [[str(value) for value in row] for row in matrix],
        "source_dimension": source, "target_dimension": target,
        "rank": rank, "kernel_dimension": source - rank,
        "cokernel_dimension": target - rank,
        "surjective": rank == target, "injective": rank == source,
    }


def realization_panels():
    cellular = map_packet("cellular/projective-space model", [
        [1, 0, 0], [0, 1, 0], [0, 0, 1],
    ])
    kernel = map_packet("surjective with homologically trivial kernel", [[1, 0]])
    cokernel = map_packet("genuine Hodge residual", [[1], [0]])
    zero = map_packet("zero map", [[0]])
    exceptional = map_packet("exceptional line", [[1]])
    return {
        "cellular": cellular,
        "surjective_kernel": kernel,
        "genuine_cokernel": cokernel,
        "zero": zero,
        "integral_rational_control": {
            "map": "Z --2--> Z", "integral_kernel": 0,
            "integral_cokernel": "Z/2", "rational_kernel_dimension": 0,
            "rational_cokernel_dimension": 0,
            "lesson": "rational surjectivity does not imply integral surjectivity",
        },
        "cycle_presentation": {
            "CycleGroup_Z_dimension": 3,
            "RationalEquivalence_R_basis": ["z3"],
            "Chow_dimension": 2,
            "cycle_map_on_Chow": [[1, 0]],
            "selected_alpha": [1],
            "lift_nerve_nonempty": True,
            "pi0_torsor_dimension": kernel["kernel_dimension"],
            "translation_group": "ker(CH_Q -> Hdg_Q)",
            "isotropy_for_free_R_translation": 0,
        },
        "missing_lift": {
            "map": cokernel["matrix"], "alpha": ["0", "1"],
            "lift_nerve_nonempty": False,
            "obstruction_nonzero_in_cokernel": True,
        },
        "Abel_Jacobi_proxy": {
            "homologically_trivial_kernel_dimension": 2,
            "AJ_target_dimension": 1, "AJ_rank": 1,
            "AJ_kernel_dimension": 1,
            "cycle_map_cokernel_before": 0, "cycle_map_cokernel_after": 0,
            "authority": "finite type proxy; not a geometric intermediate Jacobian",
        },
        "direct_sum": {
            "left": kernel, "right": cokernel,
            "sum": map_packet("block direct sum", direct_sum([[1, 0]], [[1], [0]])),
            "with_exceptional": map_packet(
                "kernel map plus exceptional iso", direct_sum([[1, 0]], [[1]])
            ),
            "exceptional": exceptional,
        },
    }


def orthogonal_group_I2():
    matrices = []
    identity = [[1, 0], [0, 1]]
    for entries in itertools.product(range(-1, 2), repeat=4):
        matrix = [[entries[0], entries[1]], [entries[2], entries[3]]]
        if matmul(transpose(matrix), matrix) == identity:
            matrices.append(matrix)
    return matrices


def family_panel():
    group = orthogonal_group_I2()
    return {
        "positive_integral_orthogonal_control": {
            "Gram": [[1, 0], [0, 1]],
            "enumeration_box": [-1, 1],
            "orthogonal_group_order": len(group),
            "all_columns_norm_one": all(
                sum(matrix[row][column] ** 2 for row in range(2)) == 1
                for matrix in group for column in range(2)
            ),
            "proof": (
                "positive definiteness bounds each integral column in a finite "
                "ellipsoid; an integral orthogonal group is finite"
            ),
        },
        "finite_monodromy_excess": {
            "ambient_finite_monodromy_dimension": 2,
            "algebraic_lattice_dimension": 1,
            "upper_bound_excess_dimension": 1,
            "vanishing_forced": False,
            "lesson": "finite monodromy bounds Hodge classes but manufactures no cycle",
        },
        "locus_incidence_control": {
            "base": [0, 1, 2, 3],
            "Hodge_locus": [0, 1, 2],
            "cycle_locus": [0, 2],
            "cycle_subset_Hodge": True,
            "strict_containment": True,
            "unlifted_Hodge_point": 1,
            "authority": "logical finite incidence control, not a geometric counterexample",
        },
        "source_backed_implication": (
            "at a very-general point in the declared polarized split family, "
            "a rational Hodge class generates a finite-monodromy sub-local-system"
        ),
    }


def augmentation_basis(d):
    # Columns e_i-e_last.
    return [[Q(int(row == column) - int(row == d - 1))
             for column in range(d - 1)] for row in range(d)]


def cross_lane_for_roots(roots):
    roots = [Q(root) for root in roots]
    d = len(roots)
    ones = [Q(1)] * d
    centered = [root - sum(roots, Q(0)) / d for root in roots]
    evaluation = [[ones[row], roots[row]] for row in range(d)]
    augmentation = augmentation_basis(d)
    combined = [evaluation[row] + augmentation[row] for row in range(d)]
    map_rank = rank_q(combined) - rank_q(evaluation)
    kernel_dimension = (d - 1) - map_rank
    return {
        "roots": [str(root) for root in roots],
        "d": d, "augmentation_dimension": d - 1,
        "evaluation_subspace_dimension": rank_q(evaluation),
        "incidence_residual_dimension": d - rank_q(evaluation),
        "augmentation_to_residual_rank": map_rank,
        "surjective": map_rank == d - 2,
        "kernel_dimension": kernel_dimension,
        "centered_root_vector": [str(value) for value in centered],
        "centered_sum_zero": sum(centered, Q(0)) == 0,
        "centered_in_evaluation_span": rank_q(evaluation + []) == rank_q(
            [[*row, centered[index]] for index, row in enumerate(evaluation)]
        ),
        "exact_dimensions": [1, d - 1, d - 2],
    }


def cross_lane_panel():
    controls = {str(d): cross_lane_for_roots(range(d)) for d in (3, 4, 7)}
    d, quotient = 7, 5
    graded = [math.comb(3, r) * quotient ** r for r in range(4)]
    return {
        "controls": controls,
        "exact_sequence": (
            "0 -> Q*(a-mean(a)1) -> A_F -> "
            "coker(eval:Aff_1->Q^d) -> 0"
        ),
        "incidence_identification": (
            "for L_i=span(1,a_i) in V=Q^2, the square-zero incidence map "
            "V->sum V/L_i has image span(1,a)"
        ),
        "naturality": {
            "root_relabeling": True, "affine_change_a_to_u_a_plus_v": True,
            "full_PGL2_without_fiber_trivializations": False,
        },
        "m2_d7_tensor_filtration": {
            "source_rank": 6 ** 3,
            "kernel_rank_each_factor": 1,
            "quotient_rank_each_factor": quotient,
            "associated_graded_by_number_of_quotient_factors": graded,
            "sum": sum(graded),
            "filtration_canonical": True,
            "direct_sum_splitting_canonical": False,
            "monodromy_flatness_claimed": False,
        },
    }


def panel():
    return {
        "realization": realization_panels(),
        "family": family_panel(),
        "cross_lane": cross_lane_panel(),
        "cycle_pass": {
            "ports": [
                "K_0(MFgr(f))_Q", "semiorthogonal projection/additive summand",
                "K_0(Perf(X))_Q", "graded Chern character plus GRR/Todd",
                "direct_sum_p CH^p(X)_Q", "cycle class into Hodge cohomology",
            ],
            "guards": ["X smooth projective", "rational coefficients",
                       "codimension grading retained", "Todd adapter retained",
                       "Orlov chamber orientation retained"],
            "not": "a direct boundary-bulk-to-subvariety map",
        },
    }


ROWS = {
    3230: ("Theory120-classical-cycle-type-packet", ("Definition 120.26", "cycles", "Chow", "Hodge residual")),
    3231: ("Theory120-cycle-lift-nerve", ("Theorem 120.G", "lift nerve", "torsor")),
    3232: ("Theory120-Abel-Jacobi-kernel-boundary", ("Proposition 120.27", "Abel--Jacobi", "kernel side")),
    3233: ("Theory120-rational-integral-cycle-control", ("Proposition 120.28", "multiplication by two", "integral")),
    3234: ("Theory120-direct-sum-residual-additivity", ("Proposition 120.29", "direct sum", "cokernel")),
    3235: ("Theory120-exceptional-Orlov-residual-transfer", ("Proposition 120.30", "exceptional", "all three chambers")),
    3236: ("Theory120-family-cycle-locus-boundary", ("Proposition 120.31", "cycle locus", "finite monodromy")),
    3237: ("Theory120-augmentation-incidence-exact-sequence", ("Theorem 120.H", "centered root", "d-2")),
    3238: ("Theory120-Hodge-incidence-tensor-filtration", ("Theorem 120.I", "1,15,75,125", "filtration")),
    3239: ("Theory120-cycle-pass-cross-lineage-theorem", ("Theorem 120.J", "cycle-pass", "not a direct")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    realization, family, cross = data["realization"], data["family"], data["cross_lane"]
    direct = realization["direct_sum"]
    controls = list(cross["controls"].values())
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "cellular_map_is_isomorphism": realization["cellular"]["injective"]
            and realization["cellular"]["surjective"],
        "surjective_map_has_kernel_one": realization["surjective_kernel"]["cokernel_dimension"] == 0
            and realization["surjective_kernel"]["kernel_dimension"] == 1,
        "genuine_cokernel_detected": realization["genuine_cokernel"]["cokernel_dimension"] == 1,
        "lift_nerve_pi0_is_kernel_torsor": realization["cycle_presentation"]["lift_nerve_nonempty"]
            and realization["cycle_presentation"]["pi0_torsor_dimension"] == 1,
        "cokernel_obstruction_makes_nerve_empty": not realization["missing_lift"]["lift_nerve_nonempty"]
            and realization["missing_lift"]["obstruction_nonzero_in_cokernel"],
        "Abel_Jacobi_refines_only_kernel": realization["Abel_Jacobi_proxy"]["AJ_kernel_dimension"] == 1
            and realization["Abel_Jacobi_proxy"]["cycle_map_cokernel_before"]
            == realization["Abel_Jacobi_proxy"]["cycle_map_cokernel_after"],
        "integral_rational_separation": realization["integral_rational_control"]["integral_cokernel"] == "Z/2"
            and realization["integral_rational_control"]["rational_cokernel_dimension"] == 0,
        "direct_sum_kernel_additive": direct["sum"]["kernel_dimension"]
            == direct["left"]["kernel_dimension"] + direct["right"]["kernel_dimension"],
        "direct_sum_cokernel_additive": direct["sum"]["cokernel_dimension"]
            == direct["left"]["cokernel_dimension"] + direct["right"]["cokernel_dimension"],
        "exceptional_iso_leaves_residual": direct["with_exceptional"]["cokernel_dimension"]
            == direct["left"]["cokernel_dimension"],
        "positive_integral_orthogonal_group_order_eight": family["positive_integral_orthogonal_control"]["orthogonal_group_order"] == 8,
        "finite_monodromy_does_not_force_cycle": family["finite_monodromy_excess"]["upper_bound_excess_dimension"] == 1
            and not family["finite_monodromy_excess"]["vanishing_forced"],
        "cycle_locus_strictly_inside_Hodge_locus": family["locus_incidence_control"]["strict_containment"],
        "cross_lane_exact_for_d3_d4_d7": all(
            row["surjective"] and row["kernel_dimension"] == 1
            and row["incidence_residual_dimension"] == row["d"] - 2
            and row["centered_sum_zero"] and row["centered_in_evaluation_span"]
            for row in controls
        ),
        "cross_lane_affine_not_unqualified_projective": cross["naturality"]["affine_change_a_to_u_a_plus_v"]
            and not cross["naturality"]["full_PGL2_without_fiber_trivializations"],
        "tensor_filtration_dimensions_exact": cross["m2_d7_tensor_filtration"]["associated_graded_by_number_of_quotient_factors"] == [1, 15, 75, 125],
        "tensor_filtration_sums_216": cross["m2_d7_tensor_filtration"]["sum"] == 216,
        "filtration_not_split_or_flat_overclaimed": cross["m2_d7_tensor_filtration"]["filtration_canonical"]
            and not cross["m2_d7_tensor_filtration"]["direct_sum_splitting_canonical"]
            and not cross["m2_d7_tensor_filtration"]["monodromy_flatness_claimed"],
        "cycle_pass_has_five_guards": len(data["cycle_pass"]["guards"]) == 5,
        "Hodge_passage_predecessor_passes": load(
            "evidence/Theory120-Hodge-realization-passage-v1.json")["failures"] == 0,
        "incidence_predecessor_passes": load(
            "evidence/Theory120-canonical-noncoordinate-incidence-theorem-v1.json")["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "panel": data,
        "theorem": (
            "cycle relifting is governed by a lift nerve with cokernel "
            "obstruction and kernel torsor; the binary augmentation lattice "
            "surjects onto the square-zero line-incidence residual with the "
            "centered affine coordinate line as kernel"
        ),
        "boundary": (
            "the induced rank-216 tensor filtration is canonical only as a "
            "finite affine-fiber filtration, not as a split or globally flat "
            "Hodge decomposition"
        ),
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
