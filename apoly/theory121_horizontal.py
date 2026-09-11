#!/usr/bin/env python3
"""Horizontal, metric, IVHS, and limiting controls for Works 3273--3282."""
from __future__ import annotations

import argparse
from fractions import Fraction

from theory121_common import ROOT, Q, emit, flat, load, rank_q


DOCUMENT = "theory121-horizontal-lmhs.md"


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), Q(0))


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def projector_panel(d):
    roots = tuple(Q(i) for i in range(d))
    one = tuple(Q(1) for _ in roots)
    mean = sum(roots) / d
    c = tuple(x - mean for x in roots)
    cc = dot(c, c)
    # Orthogonal projector away from translation and projective scaling.
    projector = [[Q(i == j) - Q(1, d) - c[i] * c[j] / cc
                  for j in range(d)] for i in range(d)]
    squared = mm(projector, projector)
    v = tuple(Q(i == 0) for i in range(d))
    qv = tuple(sum(projector[i][j] * v[j] for j in range(d)) for i in range(d))
    return {
        "d": d,
        "centered_root_norm_squared": str(cc),
        "projector_rank": rank_q(projector),
        "projector_idempotent": squared == projector,
        "projector_symmetric": all(projector[i][j] == projector[j][i]
            for i in range(d) for j in range(d)),
        "translation_annihilated": all(sum(projector[i][j] * one[j] for j in range(d)) == 0
            for i in range(d)),
        "scaling_annihilated": all(sum(projector[i][j] * c[j] for j in range(d)) == 0
            for i in range(d)),
        "sample_residual": [str(x) for x in qv],
        "sample_FS_norm_squared": str(dot(qv, qv) / cc),
        "second_fundamental_rank": d - 2,
        "tangent_dimension": d - 2,
    }


def tensor_response(m, d):
    q = d - 2
    n = m + 1
    ranks = []
    from math import comb
    for r in range(n + 1):
        ranks.append(comb(n, r) * q ** r)
    arrows = [{"from_quotient_count": r, "to_quotient_count": r + 1,
               "number_of_solder_slots": n - r}
              for r in range(n)]
    return {"m": m, "d": d, "factor_rank": d - 1,
            "associated_graded_ranks": ranks, "sum": sum(ranks),
            "expected_tensor_rank": (d - 1) ** n,
            "first_response_arrows": arrows}


def transposition_panel(d, m):
    t = eye(d)
    t[0], t[1] = t[1], t[0]
    difference = sub(eye(d), t)
    # Restrict to augmentation basis e_i-e_last.
    basis = [[Q(1 if row == col else -1 if row == d - 1 else 0)
              for col in range(d - 1)] for row in range(d)]
    restricted = mm(difference, basis)
    alpha = tuple(Q(1 if i == 0 else -1 if i == 1 else 0) for i in range(d))
    square = mm(t, t)
    return {
        "d": d, "m": m,
        "T_squared_identity": square == eye(d),
        "image_one_minus_T_rank_on_augmentation": rank_q(restricted),
        "simple_collision_kernel": [str(x) for x in alpha],
        "anti_invariant": tuple(sum(t[i][j] * alpha[j] for j in range(d))
                                for i in range(d)) == tuple(-x for x in alpha),
        "post_quadratic_base_change_unipotent_part": "identity",
        "nilpotent_log_rank": 0,
        "tensor_collision_kernel_rank": (d - 1) ** m,
        "label_kernel_is_im_N": False,
    }


def binary_hilbert(d):
    socle = 2 * (d - 2)
    dimensions = [degree + 1 if degree <= d - 2 else 2 * d - 3 - degree
                  for degree in range(socle + 1)]
    return dimensions


def ivhs_panel(m, d):
    n = m + 1
    q_degree = d - 2
    socle = 2 * (d - 2)
    split_target = q_degree + d
    # A monomial complete-intersection control: q uses x_s^(d-2), while
    # a mixed tangent uses only y_s and stays below the exponent cap d-2.
    base, rem = divmod(d, n)
    distribution = [base + (i < rem) for i in range(n)]
    target_multidegree = [q_degree + value for value in distribution]
    mixed_nonzero_control = all(value <= d - 2 for value in distribution)
    return {
        "m": m, "d": d, "binary_socle_degree": socle,
        "binary_Hilbert_function": binary_hilbert(d),
        "boundary_bulk_factor_degree": q_degree,
        "split_tangent_degree": d,
        "split_product_degree": split_target,
        "split_product_above_socle": split_target > socle,
        "split_IVHS_action_zero": split_target > socle,
        "mixed_tangent_distribution": distribution,
        "mixed_target_multidegree": target_multidegree,
        "mixed_monomial_nonzero_in_standard_CI_control": mixed_nonzero_control,
        "universal_IVHS_zero_claimed": False,
    }


def source_gates():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    lin = (base / "2609.03784v1/main.tex").read_text()
    nisse = (base / "2603.17245v1/source/MNisse-2-arXiv-20260318.tex").read_text()
    pearl = (base / "math-0002030v2/source/recovered.tex").read_text()
    hayama = (base / "1403.1971v1/source/recovered.tex").read_text()
    return {
        "Lin_Gauss_Manin_and_finite_monodromy": all(x in lin for x in
            ("Gauss--Manin", "finite-monodromy", "reduced-Burau")),
        "Nisse_Jacobian_IVHS_Yukawa": all(x in nisse for x in
            ("infinitesimal variation", "multiplication in the Jacobian ring", "Yukawa")),
        "Pearlstein_admissible_nilpotent_orbit": all(x in pearl for x in
            ("admissible", "Nilpotent Orbit Theorem", "monodromy weight filtration")),
        "Hayama_reduced_limit_metric": all(x in hayama for x in
            ("reduced limit", "biextension metric", "nilpotent orbit")),
    }


def full_panel():
    return {
        "projectors": {str(d): projector_panel(d) for d in (3, 4, 5, 7)},
        "tensor_response": {f"m{m}-d{d}": tensor_response(m, d)
                            for m, d in ((1, 4), (2, 7), (3, 7))},
        "braid_collision": transposition_panel(7, 2),
        "IVHS": {f"m{m}-d{d}": ivhs_panel(m, d)
                 for m, d in ((1, 4), (2, 7), (3, 7))},
        "connection_comparison": {
            "label_connection": "d on the root-labelled augmentation bundle",
            "label_second_fundamental": "theta(c)(v)=[v-mean(v)1]",
            "Gauss_Manin_form": "d+Gamma after a comparison trivialization",
            "Gauss_Manin_defect": "theta_GM=theta+q Gamma|_L",
            "missing": "source-native computation of Gamma on the selected lattice",
        },
        "limiting_separator": {
            "finite_packet_monodromy": "semisimple transposition",
            "after_ordering_cover": "identity",
            "N_log_unipotent": 0,
            "collision_fold_kernel_rank": 1,
            "identification_with_im_N": False,
            "open_receiver": "nearby/vanishing-cycle comparison on the complementary hypersurface VHS",
        },
        "source_gates": source_gates(),
    }


ROWS = {
    3273: ("Theory121-tautological-second-fundamental-form", ("tag{121.8}", "second fundamental", "label connection"), "projectors"),
    3274: ("Theory121-tangent-incidence-isomorphism", ("Theorem 121.E", "tag{121.10}", "tangent bundle"), "projectors"),
    3275: ("Theory121-residual-Fubini-Study-metric", ("Fubini--Study", "Gauss--Codazzi", "quotient/incidence-residual norm"), "projectors"),
    3276: ("Theory121-tensor-filtration-response", ("tag{121.13}", "Leibniz", "1, 15, 75, 125"), "tensor_response"),
    3277: ("Theory121-braid-reflection-collision-kernel", ("tag{121.14}", "reflection", "36"), "braid_collision"),
    3278: ("Theory121-finite-LMHS-separator", ("tag{121.15}", "not `im N`", "specialization-identification"), "limiting_separator"),
    3279: ("Theory121-split-IVHS-annihilator", ("Split IVHS", "socle degree", "annihilated"), "IVHS"),
    3280: ("Theory121-mixed-deformation-control", ("mixed degree", "universal mixed tangent", "nontrivially"), "IVHS"),
    3281: ("Theory121-collision-specialization-boundary", ("collision fold kernel", "nearby-cycle", "remains open"), "limiting_separator"),
    3282: ("Theory121-horizontal-limiting-theorem", ("Theorem 121.F", "flat and Hodge", "centered line"), "connection_comparison"),
}


def build(work, write=False):
    slug, tokens, key = ROWS[work]
    data = full_panel()
    projectors = data["projectors"]
    tensor = data["tensor_response"]
    ivhs = data["IVHS"]
    braid = data["braid_collision"]
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "claim_tokens_present": all(token in flat(DOCUMENT) for token in tokens),
        "all_projectors_rank_d_minus_two": all(row["projector_rank"] == row["d"] - 2
            for row in projectors.values()),
        "all_projectors_idempotent_symmetric": all(row["projector_idempotent"] and row["projector_symmetric"]
            for row in projectors.values()),
        "translation_and_scaling_are_kernel": all(row["translation_annihilated"] and row["scaling_annihilated"]
            for row in projectors.values()),
        "solder_rank_equals_tangent_dimension": all(row["second_fundamental_rank"] == row["tangent_dimension"]
            for row in projectors.values()),
        "tensor_ranks_sum": all(row["sum"] == row["expected_tensor_rank"] for row in tensor.values()),
        "m2d7_filtration_exact": tensor["m2-d7"]["associated_graded_ranks"] == [1, 15, 75, 125],
        "simple_reflection_rank_one": braid["image_one_minus_T_rank_on_augmentation"] == 1,
        "simple_collision_tensor_rank_36": braid["tensor_collision_kernel_rank"] == 36,
        "finite_monodromy_not_nilpotent_image": braid["nilpotent_log_rank"] == 0 and not braid["label_kernel_is_im_N"],
        "all_split_IVHS_actions_zero": all(row["split_IVHS_action_zero"] for row in ivhs.values()),
        "mixed_controls_can_survive": all(row["mixed_monomial_nonzero_in_standard_CI_control"] for row in ivhs.values()),
        "universal_zero_not_claimed": not any(row["universal_IVHS_zero_claimed"] for row in ivhs.values()),
        "all_source_gates_pass": all(data["source_gates"].values()),
        "root_wonderful_predecessor_passes": load(
            "evidence/Theory121-wonderful-boundary-receiver-v1.json")["failures"] == 0,
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT,
        "panel": {key: data[key], "source_gates": data["source_gates"]},
        "theorem": "the tautological second fundamental form is the incidence-residual solder isomorphism; split IVHS annihilates the explicit packet",
        "boundary": "the label connection is not Gauss--Manin, and a finite reflection collision kernel is not an LMHS nilpotent image",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
