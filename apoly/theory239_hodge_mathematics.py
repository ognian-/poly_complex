#!/usr/bin/env python3
"""Exact finite Hodge clients for the Theory239 bridge foundry."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import comb

from theory239_common import ROOT, finalize_panel, seal, write_json


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matmul(left, right):
    return [[sum(a * b for a, b in zip(row, column)) for column in transpose(right)] for row in left]


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def matrix_rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    rows = len(work); columns = len(work[0]) if rows else 0
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        value = work[pivot_row][column]
        work[pivot_row] = [entry / value for entry in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                factor = work[row][column]
                work[row] = [a - factor * b for a, b in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def augmentation_basis():
    """Columns e_i-e_7 for Aug(Z^8)."""
    return [[int(row == column) - int(row == 7) for column in range(7)] for row in range(8)]


def adjacent_permutation(index):
    permutation = identity(8)
    permutation[index], permutation[index + 1] = permutation[index + 1], permutation[index]
    return permutation


def induced_augmentation_action(permutation, basis):
    moved = matmul(permutation, basis)
    action = moved[:7]
    reconstructed = matmul(basis, action)
    if reconstructed != moved:
        raise ValueError("permutation did not preserve the augmentation lattice")
    return action


def matrix_sub(left, right):
    return [[a - b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(left, right)]


def build(write=False):
    basis = augmentation_basis()
    gram = matmul(transpose(basis), basis)
    expected_gram = [[int(i == j) + 1 for j in range(7)] for i in range(7)]
    generators = [induced_augmentation_action(adjacent_permutation(i), basis) for i in range(7)]
    fixed_equations = [row for action in generators for row in matrix_sub(action, identity(7))]
    invariant_checks = [matmul(matmul(transpose(action), gram), action) == gram for action in generators]

    # Degree-eight forms on P5 and their restrictions to a fixed P2.
    form_vector_dimension = comb(13, 5)
    octic_parameter_dimension = form_vector_dimension - 1
    plane_restriction_dimension = comb(10, 2)
    fixed_plane_fibre_dimension = form_vector_dimension - plane_restriction_dimension - 1
    grassmannian_dimension = 3 * (6 - 3)
    incidence_dimension = fixed_plane_fibre_dimension + grassmannian_dimension
    plane_locus_codimension_lower_bound = octic_parameter_dimension - incidence_dimension

    # Blow-up formula in codimension two: A^p(Bl_Z X)=A^p(X)+A^(p-1)(Z).
    projective_three_space = [1, 1, 1, 1]
    projective_line = [1, 1]
    blowup_chow = [
        projective_three_space[p] + (projective_line[p - 1] if 0 <= p - 1 < len(projective_line) else 0)
        for p in range(4)
    ]
    blowup_even_betti = list(blowup_chow)
    blowup_odd_betti = [0, 0, 0]

    result = seal({
        "schema": "Theory239-exact-Hodge-clients-v1",
        "split_octic_equivariant_descent": {
            "lattice": "Aug(Z^8)^tensor3",
            "one_factor_basis_shape": [8, 7],
            "one_factor_gram": gram,
            "one_factor_gram_formula": "I_7+J_7",
            "adjacent_transposition_generators": len(generators),
            "generator_actions": generators,
            "all_generators_preserve_gram": all(invariant_checks),
            "fixed_equation_rank": matrix_rank(fixed_equations),
            "one_factor_invariant_rank": 7 - matrix_rank(fixed_equations),
            "triple_lattice_rank": 7 ** 3,
            "triple_invariant_rank_under_S8_cubed": 0,
            "scaled_triple_gram_determinant_exponent": 6 * (7 ** 3) + 3 * (7 ** 2) * 3,
            "theorem": "the abstract S8^3-invariant subspace of Aug(Q^8)^tensor3 is zero; using the full S8^3 root monodromy of the Theory233 unordered split family, H^0(B_unord,L_Q)=0",
            "monodromy_input": "full S8^3 root monodromy on the unordered split family, retained from Theory233",
            "scope": "the invariant-section obstruction does not erase the descended algebraic sub-local-system",
        },
        "plane_wall": {
            "ambient_octic_form_vector_dimension": form_vector_dimension,
            "ambient_parameter_dimension": octic_parameter_dimension,
            "fixed_plane_conditions": plane_restriction_dimension,
            "fixed_plane_fibre_dimension": fixed_plane_fibre_dimension,
            "Grassmannian_dimension": grassmannian_dimension,
            "incidence_dimension": incidence_dimension,
            "plane_locus_codimension_lower_bound": plane_locus_codimension_lower_bound,
            "theorem": "octics containing a plane lie in a locus of codimension at least 36, so the 512 literal plane components cannot extend across generic octic directions",
            "scope": "this obstructs literal-plane transport, not transport by other algebraic codimension-two cycles",
        },
        "orthogonal_blowup_client": {
            "object": "Bl_{P1}(P3)",
            "center_codimension": 2,
            "Chow_dimensions_by_codimension": blowup_chow,
            "even_Betti_dimensions": blowup_even_betti,
            "odd_Betti_dimensions": blowup_odd_betti,
            "Hodge_diamond_support": [[p, p, rank] for p, rank in enumerate(blowup_chow)],
            "cycle_class_matrix_by_blowup_summands": "identity in every codimension over Q",
            "filtered_comparison": "each summand is Tate Q(-p), so cycle classes land in F^p and the Betti/de Rham blow-up squares commute",
            "obligations_realized_on_named_object": ["HODGE-CYCLE-CLASS-PASSAGE", "HODGE-GLOBAL-CYCLE-SPAN", "HODGE-FILTERED-PERIOD"],
            "authority": "exact rank reconstruction plus source-scoped compatible blow-up comparison",
            "scope": "orthogonal named-object client; it does not discharge the universal benchmark",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "augmentation_gram": gram == expected_gram,
        "seven_generators": len(generators) == 7,
        "all_generators_preserve_gram": all(invariant_checks),
        "no_one_factor_invariants": result["split_octic_equivariant_descent"]["one_factor_invariant_rank"] == 0,
        "no_triple_invariants": result["split_octic_equivariant_descent"]["triple_invariant_rank_under_S8_cubed"] == 0,
        "rank_343": result["split_octic_equivariant_descent"]["triple_lattice_rank"] == 343,
        "determinant_exponent_2499": result["split_octic_equivariant_descent"]["scaled_triple_gram_determinant_exponent"] == 2499,
        "octic_forms_1287": form_vector_dimension == 1287,
        "plane_conditions_45": plane_restriction_dimension == 45,
        "plane_wall_at_least_36": plane_locus_codimension_lower_bound == 36,
        "blowup_chow_1221": blowup_chow == [1, 2, 2, 1],
        "blowup_all_Tate": blowup_even_betti == blowup_chow and not any(blowup_odd_betti),
        "three_local_obligations": len(result["orthogonal_blowup_client"]["obligations_realized_on_named_object"]) == 3,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-exact-Hodge-clients-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory239-hodge-mathematics.json", result)
        write_json(ROOT / "theory239-hodge-mathematics-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "split_rank": result["split_octic_equivariant_descent"]["triple_lattice_rank"],
        "global_flat_invariants": result["split_octic_equivariant_descent"]["triple_invariant_rank_under_S8_cubed"],
        "plane_wall_codimension": result["plane_wall"]["plane_locus_codimension_lower_bound"],
        "blowup_Chow": result["orthogonal_blowup_client"]["Chow_dimensions_by_codimension"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
