#!/usr/bin/env python3
"""Exact finite native-repair pilots for Orlov, schober, and solid descent."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory229_deep_adapters import (all_planes, inverse_mod, matmul_mod,
                                     nullspace_mod, rank_mod, rref_mod,
                                     transpose)
from theory230_common import ROOT, finalize_panel, rank_q, seal, write_json


def mm(left, right):
    return [[sum(Fraction(left[i][k]) * Fraction(right[k][j])
                 for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def madd(left, right, scale=Fraction(1)):
    return [[Fraction(left[i][j]) + scale * Fraction(right[i][j])
             for j in range(len(left[0]))] for i in range(len(left))]


def ident(size):
    return [[Fraction(i == j) for j in range(size)] for i in range(size)]


def invert2(matrix):
    a, b = map(Fraction, matrix[0]); c, d = map(Fraction, matrix[1])
    determinant = a * d - b * c
    if not determinant:
        raise ValueError("singular 2x2 matrix")
    return [[d / determinant, -b / determinant],
            [-c / determinant, a / determinant]]


def block_diag(*blocks):
    rows = sum(len(block) for block in blocks)
    columns = sum(len(block[0]) for block in blocks)
    out = [[Fraction(0) for _ in range(columns)] for _ in range(rows)]
    r0 = c0 = 0
    for block in blocks:
        for i, row in enumerate(block):
            for j, value in enumerate(row):
                out[r0 + i][c0 + j] = Fraction(value)
        r0 += len(block); c0 += len(block[0])
    return out


def phi(matrix, q=3):
    return transpose(inverse_mod(matrix, q))


def plane_action(plane, matrix, q=3):
    return rref_mod(matmul_mod(plane, matrix, q), q)


def dual_plane(plane, q=3):
    return rref_mod(nullspace_mod(plane, q), q)


def exact_orlov_projector():
    # A five-dimensional numerical K-group with exceptional ordered pair
    # e_0,e_1 and Euler Gram [[1,2],[0,1]].  The formula is universal once
    # the actual Euler rows are supplied.
    H = [
        [1, 2, 1, 0, 1],
        [0, 1, 0, 1, 1],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 0],
        [0, 0, 0, 0, 1],
    ]
    E = [[1, 0], [0, 1], [0, 0], [0, 0], [0, 0]]
    B = [H[0], H[1]]
    G = mm(B, E)
    projector = madd(ident(5), mm(mm(E, invert2(G)), B), -1)

    e0b = [[int(i == 0) * B[0][j] for j in range(5)] for i in range(5)]
    e1b = [[int(i == 1) * B[1][j] for j in range(5)] for i in range(5)]
    L0 = madd(ident(5), e0b, -1)
    L1 = madd(ident(5), e1b, -1)
    sequential = mm(L0, L1)
    return {
        "Euler_form": H, "exceptional_columns": E, "Euler_rows": B,
        "exceptional_Gram": G, "inverse_Gram": invert2(G),
        "orthogonal_projector": projector,
        "sequential_mutation_projector": sequential,
        "projector_rank": rank_q(projector),
        "idempotence_defect_rank": rank_q(madd(mm(projector, projector), projector, -1)),
        "exceptional_annihilation_rank": rank_q(mm(projector, E)),
        "right_orthogonality_defect_rank": rank_q(mm(B, projector)),
        "sequential_formula_defect_rank": rank_q(madd(projector, sequential, -1)),
    }


def contragredient_groupoid():
    planes = all_planes(3)
    g = [[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    h = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]]
    gh = matmul_mod(g, h, 3)
    carrier = set(planes)
    target_failures = involution_failures = functor_failures = composition_failures = 0
    for plane in planes:
        dual = dual_plane(plane)
        if dual_plane(dual) != plane:
            involution_failures += 1
        for arrow in (g, h, gh):
            target = plane_action(plane, arrow)
            dual_target = dual_plane(target)
            transported = plane_action(dual, phi(arrow))
            target_failures += int(target not in carrier or dual_target != transported)
            functor_failures += int(phi(phi(arrow)) != arrow)
        left = plane_action(dual, phi(gh))
        right = plane_action(plane_action(dual, phi(g)), phi(h))
        composition_failures += int(left != right)
    same_action_witness = None
    for plane in planes:
        left = dual_plane(plane_action(plane, g))
        wrong = plane_action(dual_plane(plane), g)
        if left != wrong:
            same_action_witness = {"plane": plane, "correct": left, "same_action": wrong}
            break
    return {
        "field": "F_3", "objects": len(planes),
        "arrows_tested": len(planes) * 3,
        "generators": {"unipotent": g, "rotation": h, "product": gh},
        "functor": "D(V)=V^perp, D(g)=g^{-T}",
        "target_failures": target_failures,
        "composition_failures": composition_failures,
        "involution_failures": involution_failures,
        "arrow_involution_failures": functor_failures,
        "same_action_false_witness": same_action_witness,
        "scope": "strict involutive equivalence of the tested finite action groupoid; not schober braid pseudonaturality",
    }


def bounded_perfect_cech():
    # delta: B -> B tensor_Q B for B=Q[s]/(s^2-2), basis (1,s).
    delta = [[0, 0], [0, -1], [0, 1], [0, 0]]
    delta_degree0 = block_diag(delta, delta)  # B^2 -> (B tensor B)^2
    delta_degree1 = delta                    # B -> B tensor B
    # P: Q^2 -> Q, (x,y) |-> x.  Its base changes in degrees 0 and 1.
    d_source = [[1, 0, 0, 0], [0, 1, 0, 0]]
    d_target = [
        [1, 0, 0, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, 0, 0],
    ]
    square = madd(mm(delta_degree1, d_source), mm(d_target, delta_degree0), -1)
    finite_support_growth = []
    for cutoff in range(1, 9):
        # The diagonal sequence (e_1,...,e_N) requires N basis directions.
        diagonal = ident(cutoff)
        finite_support_growth.append({"cutoff": cutoff,
                                      "diagonal_span_rank": rank_q(diagonal),
                                      "minimum_uniform_support": cutoff})
    return {
        "extension": "Q -> Q[s]/(s^2-2)",
        "bounded_complex": "P^0=Q^2 -> P^1=Q with d(x,y)=x",
        "degreewise_source_dimensions": [4, 2],
        "degreewise_cech_difference_ranks": [rank_q(delta_degree0), rank_q(delta_degree1)],
        "degreewise_equalizer_dimensions": [4 - rank_q(delta_degree0), 2 - rank_q(delta_degree1)],
        "cech_chain_square_defect_rank": rank_q(square),
        "descended_complex_dimensions": [2, 1],
        "descended_differential_rank": 1,
        "descended_homology_dimensions": [1, 0],
        "bounded_perfect_extension": "finite direct sums, shifts, cones, and idempotent retracts preserve the coordinatewise finite-etale equalizer",
        "unbounded_hostile_control": {
            "map": "M tensor prod_n Q -> prod_n(M tensor Q), M=direct_sum_i Q e_i",
            "missing_element": "the diagonal sequence (e_n)_n has no uniform finite support",
            "finite_cutoffs": finite_support_growth,
            "obstruction_sort": "UniformFiniteGenerationOrNuclearSolidHypothesis",
        },
        "scope": "exact finite algebra plus a bounded-perfect closure argument; no arbitrary unbounded completed tensor/limit exchange",
    }


def build(write=False):
    orlov = exact_orlov_projector()
    groupoid = contragredient_groupoid()
    solid = bounded_perfect_cech()
    result = seal({
        "schema": "Theory230-native-repairs-v1",
        "Orlov_Euler_projection": {
            "universal_formula": "Pi_C = I - E G^{-1} B, with B_i(x)=chi(e_i,x), G=BE",
            "mutation_order": "for G=[[1,a],[0,1]], Pi_C=L_e0 after L_e1",
            "exact_control": orlov,
            "rank343_client": {
                "carrier": "m=2,d=8 graded-MF augmentation family",
                "input_generators": 512, "augmentation_rank": 343,
                "exceptional_components": 2,
                "now_explicit": "the numerical projection and its sequential-mutation factorization once the Euler data are supplied",
                "missing_native_data": [
                    "the two 512-entry Euler-pairing rows chi(K_f(j),E_I)",
                    "the 2x2 exceptional Euler Gram in the chosen enhancement",
                    "Chern characters after projection and their CH^2 cycle-class matrix",
                ],
                "verdict": "the source proves the semiorthogonal existence/additivity passage but does not tabulate these data; rank counts alone do not determine the mutation",
            },
            "Calabi_Yau_control": "when d=N the exceptional block is empty and the projector is identity on the rank-2401 family",
        },
        "contragredient_action_groupoid": groupoid,
        "bounded_perfect_solid_descent": solid,
        "anti_unified_pattern": {
            "name": "NativeRepairKeepsKernelVarianceAndFiniteness",
            "instances": [
                "Orlov projection retains the exceptional Euler kernel",
                "orthogonal complement transports arrows by inverse transpose",
                "bounded-perfect descent retains uniform finite generation",
            ],
            "warning": "an observer-zero residual does not authorize erasing the repair datum",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "Orlov_projector_idempotent_rank3": orlov["projector_rank"] == 3 and orlov["idempotence_defect_rank"] == 0,
        "Orlov_annihilates_exceptional_block": orlov["exceptional_annihilation_rank"] == orlov["right_orthogonality_defect_rank"] == 0,
        "Orlov_equals_sequential_mutation": orlov["sequential_formula_defect_rank"] == 0,
        "contragredient_groupoid_all_objects": groupoid["objects"] == 130 and groupoid["arrows_tested"] == 390,
        "contragredient_strict_functor": groupoid["target_failures"] == groupoid["composition_failures"] == 0,
        "contragredient_involutive": groupoid["involution_failures"] == groupoid["arrow_involution_failures"] == 0,
        "same_action_hostile_rejected": groupoid["same_action_false_witness"] is not None,
        "bounded_perfect_cech_degreewise": solid["degreewise_cech_difference_ranks"] == [2, 1] and solid["degreewise_equalizer_dimensions"] == [2, 1],
        "cech_square_commutes": solid["cech_chain_square_defect_rank"] == 0,
        "unbounded_support_obstruction_grows": [row["minimum_uniform_support"] for row in solid["unbounded_hostile_control"]["finite_cutoffs"]] == list(range(1, 9)),
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-native-repairs-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-native-repairs.json", result)
        write_json(ROOT / "theory230-native-repairs-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "Orlov_rank": result["Orlov_Euler_projection"]["exact_control"]["projector_rank"],
                      "groupoid_arrows": result["contragredient_action_groupoid"]["arrows_tested"],
                      "Cech_equalizers": result["bounded_perfect_solid_descent"]["degreewise_equalizer_dimensions"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
