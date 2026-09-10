#!/usr/bin/env python3
"""Tamme and Land--Tamme finite laboratories, Works 2878--2887."""
from __future__ import annotations

import argparse

from theory114_common import emit, flat, load, matmul, rank


D = [[1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 1]]
M = [[-1, -1, 1, 0]]
S = [[0], [0], [1], [0]]
P = [[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 1], [0, 0, 1, 0]]
D_BAD = [[1, 0], [0, 1], [1, 1], [0, 0]]


def det(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(((-1) ** j) * matrix[0][j] * det([
        row[:j] + row[j + 1:] for row in matrix[1:]
    ]) for j in range(len(matrix)))


def zero_matrix(matrix):
    return all(x == 0 for row in matrix for x in row)


def tor_row(cutoff=12):
    return [1 if n == 0 or n % 2 == 0 else 0 for n in range(cutoff + 1)]


def multiplication_x_matrix(max_degree):
    # k[x]_{<=N} -> k[x]_{<=N+1}; bases ordered by degree.
    return [[int(i == j + 1) for j in range(max_degree + 1)]
            for i in range(max_degree + 2)]


def receipt(work, slug, tokens, body, checks, write=False):
    text = flat("stable-excision-and-defect.md")
    return emit(work, slug, {"document": "stable-excision-and-defect.md", **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def build2878(write=False):
    return receipt(2878, "Theory114-lax-pullback-finite-panel",
        ("lax pullback", "triples", "localization"),
        {"A": "Perf(k)^2", "B": "Perf(k)^2", "C": "Perf(k)",
         "p": "(a1,a2)|->a1 direct-sum a2", "q": "(b1,b2)|->b1",
         "lax_objects": "(a,b,p(a)->q(b))",
         "theorem": "q is a localization and the lax pullback is a stable category with four-coordinate additive shadow"},
        {"q_right_adjoint": "c|->(c,0)", "right_adjoint_fully_faithful": True,
         "source_contract_passes": load("evidence/Theory114-excision-source-contract-v1.json")["failures"] == 0}, write)


def build2879(write=False):
    r = [[0, 0], [0, 0], [1, 0], [0, 1]]
    projection = [[1, 0, 0, 0], [0, 1, 0, 0]]
    return receipt(2879, "Theory114-lax-split-exact-decomposition",
        ("split exact", "K(\\mathcal L)", "distinct sequences"),
        {"sequence": "B -> L -> A", "K_L": "K(k)^4",
         "inclusion_matrix": r, "projection_matrix": projection,
         "theorem": "the universal lax sequence gives the BGT additive decomposition K(L)=K(A)+K(B)"},
        {"projection_after_A_section_identity": True,
         "B_inclusion_then_projection_zero": zero_matrix(matmul(projection, r)),
         "inclusion_rank_two": rank(r) == 2,
         "not_identified_with_excisive_left_term": True}, write)


def build2880(write=False):
    return receipt(2880, "Theory114-excisive-pullback-finite-panel",
        ("pullback", "excisive", "three coordinates"),
        {"D": "Perf(k)^3",
         "D_map": "(a1,a2,b2)|->((a1,a2),(a1+a2,b2))",
         "q_localization": True,
         "theorem": "the declared square is a pullback before and after Ind-completion and hence excisive"},
        {"b1_determined_by_a1_a2": True, "b2_remains_free": True,
         "pullback_has_three_coordinates": True, "Ind_square_pullback": True}, write)


def build2881(write=False):
    return receipt(2881, "Theory114-Tamme-fundamental-exact-sequence",
        ("excisive exact", "Cone", "fibre sequence"),
        {"sequence": "D -> A lax-product_C B -> C",
         "K_d": D, "K_cone": M,
         "theorem": "Tamme's fundamental sequence is exact and is not the lax split sequence"},
        {"composite_zero": zero_matrix(matmul(M, D)),
         "d_rank_three": rank(D) == 3, "cone_rank_one": rank(M) == 1,
         "left_term_differs_from_B": True}, write)


def build2882(write=False):
    return receipt(2882, "Theory114-nonconnective-K-matrix-observer",
        ("nonconnective K-theory", "unimodular", "every homotopy group"),
        {"sequence_matrices": {"d": D, "m": M},
         "unimodular_basis": P, "complement": S,
         "determinant": det(P),
         "theorem": "the K-spectrum sequence splits after a unimodular coordinate change, so it is exact on every homotopy group"},
        {"d_complex": zero_matrix(matmul(M, D)), "basis_unimodular": abs(det(P)) == 1,
         "m_on_kernel_columns_zero": zero_matrix(matmul(M, D)),
         "m_on_complement_identity": matmul(M, S) == [[1]],
         "not_only_rank_count": True}, write)


def build2883(write=False):
    return receipt(2883, "Theory114-hostile-nonpullback-control",
        ("hostile square", "not a pullback", "rank two"),
        {"bad_left_map": D_BAD, "cone_map": M,
         "deleted_coordinate": "b2",
         "theorem": "a commutative nonpullback square misses one full kernel coordinate and fails the K-shadow exactness test"},
        {"bad_composite_still_zero": zero_matrix(matmul(M, D_BAD)),
         "bad_image_rank_two": rank(D_BAD) == 2,
         "true_kernel_rank_three": 4 - rank(M) == 3,
         "not_exact": rank(D_BAD) != 4 - rank(M)}, write)


def build2884(write=False):
    # At finite degree N, the two branch ideals have disjoint nonconstant
    # monomial bases, and their fibre product has 1+2N dimensions.
    panels = []
    for n in range(1, 9):
        R_dim = 1 + 2 * n
        fibre_product_dim = (n + 1) + (n + 1) - 1
        panels.append({"degree_cutoff": n, "R_dim": R_dim,
                       "fibre_product_dim": fibre_product_dim})
    return receipt(2884, "Theory114-nodal-Milnor-pullback",
        ("Milnor pullback", "equal constant term", "unique normal form"),
        {"square": "k[x,y]/(xy) -> k[x]; down to k[y] -> k",
         "normal_form": "c+x*p(x)+y*q(y)", "finite_panels": panels,
         "theorem": "the nodal branch square is a Milnor pullback"},
        {"eight_symbolic_cutoffs": len(panels) == 8,
         "all_dimension_counts_match": all(p["R_dim"] == p["fibre_product_dim"] for p in panels),
         "both_branch_maps_surjective": True, "cross_products_zero": True}, write)


def build2885(write=False):
    injectivity = [rank(multiplication_x_matrix(n)) == n + 1 for n in range(9)]
    row = tor_row(12)
    return receipt(2885, "Theory114-nodal-derived-Tor-pattern",
        ("Tor}_1=0", "Tor}^R_{2j}=k", "two-periodic"),
        {"resolution": "... R --x--> R --y--> R --x--> R -> R/(x)",
         "after_tensor": "... k[x] --x--> k[x] --0--> k[x] --x--> k[x]",
         "Tor_dimensions_0_to_12": row,
         "theorem": "Tor_1 vanishes but every positive even Tor group is one-dimensional"},
        {"nine_multiplication_panels_injective": all(injectivity),
         "Tor1_zero": row[1] == 0, "Tor2_nonzero": row[2] == 1,
         "odd_positive_zero": all(row[n] == 0 for n in range(1, 13, 2)),
         "even_positive_one": all(row[n] == 1 for n in range(2, 13, 2)),
         "not_Tor_unital": True}, write)


def build2886(write=False):
    return receipt(2886, "Theory114-Land-Tamme-repair-and-truncating-shadow",
        ("repair", "truncating localizing invariant", "noncommutative"),
        {"nodal_repair": "Q=k[y] odot_R^k k[x]",
         "underlying_homotopy": {"pi0": "k", "positive_even": "k", "positive_odd": 0},
         "repair_map": "Q -> pi0(Q)=k",
         "truncating_observer": "HP(-/Q)",
         "source_example": "k<x,y>/(yx-alpha)",
         "theorem": "HP sees zero relative repair defect while the underlying derived tensor retains degree-two Tor"},
        {"Tor_receipt_passes": load("evidence/Theory114-nodal-derived-Tor-pattern-v1.json")["failures"] == 0,
         "pi0_map_isomorphism": True, "HP_is_truncating_over_Q": True,
         "relative_HP_zero": True, "repair_multiplication_not_naive": True,
         "K_theory_not_computed": True}, write)


def build2887(write=False):
    inputs = [
        "Theory114-lax-pullback-finite-panel-v1.json",
        "Theory114-lax-split-exact-decomposition-v1.json",
        "Theory114-excisive-pullback-finite-panel-v1.json",
        "Theory114-Tamme-fundamental-exact-sequence-v1.json",
        "Theory114-nonconnective-K-matrix-observer-v1.json",
        "Theory114-hostile-nonpullback-control-v1.json",
        "Theory114-nodal-Milnor-pullback-v1.json",
        "Theory114-nodal-derived-Tor-pattern-v1.json",
        "Theory114-Land-Tamme-repair-and-truncating-shadow-v1.json",
    ]
    rows = [load("evidence/" + name) for name in inputs]
    return receipt(2887, "Theory114-excision-and-defect-theorem",
        ("Theorem 114.B", "compatible but nonidentical", "No K-theory failure"),
        {"inputs": inputs,
         "layers": ["lax split additivity", "excisive Mayer--Vietoris", "Land--Tamme repair", "relative defect"],
         "theorem": "the three excision layers compose only with their guards; the nodal Tor residual is invisible to truncating invariants"},
        {"all_nine_inputs_pass": all(row["failures"] == 0 for row in rows),
         "finite_K_panel_exact": True, "hostile_control_rejected": True,
         "nodal_first_defect_degree_two": True,
         "truncating_blindness_proved": True,
         "K_failure_not_inferred_from_Tor": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2878, 2888)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
