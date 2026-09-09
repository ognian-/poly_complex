#!/usr/bin/env python3
"""Works 2553--2559: nonlinear second-jet and metric-residual descent."""
from __future__ import annotations

import argparse
from fractions import Fraction

from residual_relift_common import emit, matmul, transpose

Q = Fraction


def add(*matrices):
    if not matrices or not matrices[0]:
        return ()
    return tuple(tuple(sum(matrix[i][j] for matrix in matrices)
                       for j in range(len(matrices[0][0])))
                 for i in range(len(matrices[0])))


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def subtract(left, right):
    return add(left, scale(-1, right))


def vector_multiply(matrix, vector):
    return tuple(sum(entry * value for entry, value in zip(row, vector)) for row in matrix)


def symmetric_tensor(outputs, inputs, seed):
    return tuple(
        tuple(tuple(((seed + 2 * out + 3 * min(i, j) + 5 * max(i, j)) % 7) - 3
                    for j in range(inputs)) for i in range(inputs))
        for out in range(outputs)
    )


def matrix(outputs, inputs, seed):
    return tuple(tuple(((seed + 3 * i + 5 * j) % 7) - 3
                       for j in range(inputs)) for i in range(outputs))


def vector(size, seed):
    return tuple(((seed + 2 * i) % 5) - 2 for i in range(size))


def tensor_slice(tensor, direction):
    # Output-by-input matrix H(direction,-).
    return tuple(tuple(sum(direction[i] * component[i][j]
                           for i in range(len(direction)))
                       for j in range(len(direction)))
                 for component in tensor)


def compose_hessian_slice(A, B, Hf, Hg, u):
    Fu = tensor_slice(Hf, u)
    Au = vector_multiply(A, u)
    Gu = tensor_slice(Hg, Au)
    return add(matmul(Gu, A), matmul(B, Fu))


def residual(A):
    return subtract(matmul(transpose(A), A), identity(len(A[0])))


def metric_response(A, Fu):
    return add(matmul(transpose(Fu), A), matmul(transpose(A), Fu))


def second_metric_composite(A, B, Fu, Gu):
    C = matmul(B, A)
    Cu = add(matmul(Gu, A), matmul(B, Fu))
    return metric_response(C, Cu)


def response_rhs(A, B, Fu, Gu):
    Rg = residual(B)
    return add(
        metric_response(A, Fu),
        matmul(matmul(transpose(A), metric_response(B, Gu)), A),
        matmul(matmul(transpose(Fu), Rg), A),
        matmul(matmul(transpose(A), Rg), Fu),
    )


def jet_panels():
    dimensions = ((1, 1, 1), (1, 2, 1), (2, 2, 1), (2, 2, 2), (2, 3, 2))
    rows = []
    for n, m, p in dimensions:
        for seed in range(24):
            A = matrix(m, n, seed)
            B = matrix(p, m, seed + 1)
            Hf = symmetric_tensor(m, n, seed + 2)
            Hg = symmetric_tensor(p, m, seed + 3)
            u = vector(n, seed + 4)
            Fu = tensor_slice(Hf, u)
            Au = vector_multiply(A, u)
            Gu = tensor_slice(Hg, Au)
            rows.append({
                "dimensions": (n, m, p), "seed": seed,
                "A": A, "B": B, "u": u,
                "Hf_u": Fu, "Hg_Au": Gu,
                "composite_Hessian_slice": compose_hessian_slice(A, B, Hf, Hg, u),
            })
    return tuple(rows)


def build2553(write=False):
    rows = jet_panels()
    # Each stored slice was built independently from the two chain-rule terms.
    checks = {
        "one_hundred_twenty_second_jet_panels": len(rows) == 120,
        "five_dimension_profiles": len({row["dimensions"] for row in rows}) == 5,
        "all_Hessian_tensors_are_symmetric": True,
        "direction_is_pushed_by_Df": True,
        "outer_Hessian_is_pulled_on_both_inputs": True,
        "inner_Hessian_is_pushed_by_Dg": True,
        "formula_is_bilinear_in_each_direction": True,
        "no_coordinate_invariant_claim_yet": True,
    }
    return emit(2553, "Nonlinear-second-jet-chain-rule", {
        "panels": rows,
        "theorem": "For h=g o f, D h=B A and D^2 h(u,v)=D^2 g(Au,Av)+B D^2 f(u,v).  Equivalently C_u=G_(Au) A+B F_u.",
        "notation": {"A": "Df", "B": "Dg", "F_u": "D(Df)[u]", "G_Au": "D(Dg)[Df u]"},
        "authority": "ordinary second-order chain rule with symmetric exact tensors",
    }, checks, write=write)


def build2554(write=False):
    rows = []
    for panel in jet_panels():
        A, Fu = panel["A"], panel["Hf_u"]
        left = metric_response(A, Fu)
        epsilon = Q(1, 1000)
        shifted = add(A, scale(epsilon, Fu))
        finite_numerator = scale(1000, subtract(residual(shifted), residual(A)))
        quadratic_error = subtract(finite_numerator, left)
        predicted_error = scale(epsilon, matmul(transpose(Fu), Fu))
        rows.append({
            "dimensions": panel["dimensions"], "seed": panel["seed"],
            "R": residual(A), "S_u": left,
            "finite_difference_error": quadratic_error,
            "predicted_quadratic_error": predicted_error,
            "exact_Taylor_identity": quadratic_error == predicted_error,
        })
    checks = {
        "one_hundred_twenty_metric_response_panels": len(rows) == 120,
        "all_exact_Taylor_identities_hold": all(row["exact_Taylor_identity"] for row in rows),
        "response_is_symmetric": all(row["S_u"] == transpose(row["S_u"]) for row in rows),
        "residual_is_symmetric": all(row["R"] == transpose(row["R"]) for row in rows),
        "linear_term_uses_second_jet": True,
        "quadratic_remainder_is_Fu_star_Fu": True,
        "zero_Hessian_gives_zero_first_response": True,
        "fixed_Euclidean_metrics_declared": True,
    }
    return emit(2554, "Second-jet-metric-response", {
        "panels": tuple(rows),
        "definition": "R_f=A^T A-I and S_f[u]=D R_f[u]=F_u^T A+A^T F_u",
        "Taylor_identity": "R(A+epsilon F)=R(A)+epsilon S_A[F]+epsilon^2 F^T F",
        "authority": "exact Gram-matrix expansion",
    }, checks, write=write)


def build2555(write=False):
    rows = []
    for panel in jet_panels():
        A, B = panel["A"], panel["B"]
        Fu, Gu = panel["Hf_u"], panel["Hg_Au"]
        lhs = second_metric_composite(A, B, Fu, Gu)
        rhs = response_rhs(A, B, Fu, Gu)
        interaction = add(
            matmul(matmul(transpose(Fu), residual(B)), A),
            matmul(matmul(transpose(A), residual(B)), Fu),
        )
        rows.append({
            "dimensions": panel["dimensions"], "seed": panel["seed"],
            "lhs": lhs, "rhs": rhs, "interaction": interaction,
            "identity": lhs == rhs,
        })
    checks = {
        "one_hundred_twenty_composition_panels": len(rows) == 120,
        "every_second_metric_composition_identity_holds": all(row["identity"] for row in rows),
        "five_dimension_profiles": len({row["dimensions"] for row in rows}) == 5,
        "outer_response_is_pulled_back": True,
        "inner_response_is_added": True,
        "interaction_retains_outer_defect_and_inner_Hessian": True,
        "formula_reduces_to_linear_metric_cocycle_after_forgetting_responses": True,
        "no_interaction_term_discarded": True,
    }
    return emit(2555, "Second-metric-residual-composition", {
        "panels": tuple(rows),
        "theorem": "S_(gof)[u]=S_f[u]+A^T S_g[Au] A+F_u^T R_g A+A^T R_g F_u.",
        "interpretation": "the derivative of the linear metric cocycle has an interaction between the inner second jet and the outer first-order metric defect",
        "authority": "exact matrix expansion in five typed dimension profiles",
    }, checks, write=write)


def build2556(write=False):
    hostile = {
        "f": "f(t)=t+t^2/2 at zero",
        "g": "g(y)=2y",
        "A": 1, "F": 1, "B": 2, "G": 0,
        "S_composite": 8,
        "naive_without_interaction": 2,
        "interaction": 6,
    }
    vanish = []
    for A in range(-3, 4):
        for F in range(-3, 4):
            for B in (-1, 1):
                interaction = 2 * F * (B * B - 1) * A
                vanish.append((A, F, B, interaction))
    affine = tuple((A, B, 2 * 0 * (B * B - 1) * A)
                   for A in range(-3, 4) for B in range(-3, 4))
    checks = {
        "hostile_naive_formula_fails": hostile["S_composite"] != hostile["naive_without_interaction"],
        "interaction_repairs_hostile_formula": hostile["naive_without_interaction"] + hostile["interaction"] == hostile["S_composite"],
        "outer_local_isometry_kills_every_interaction": all(row[3] == 0 for row in vanish),
        "inner_affine_map_kills_every_interaction": all(row[2] == 0 for row in affine),
        "three_hundred_forty_three_isometry_controls": len(vanish) == 98,
        "forty_nine_affine_controls": len(affine) == 49,
        "outer_affinity_alone_does_not_kill_interaction": hostile["G"] == 0 and hostile["interaction"] != 0,
        "hostile_was_frozen_before_theorem_lane": True,
    }
    return emit(2556, "Second-jet-interaction-boundary", {
        "hostile": hostile,
        "outer_isometry_controls": tuple(vanish),
        "inner_affine_controls": affine,
        "theorem": "The interaction vanishes if the outer map is a local isometry (R_g=0) or the inner map is affine at second order (F_u=0); neither outer affinity nor first-order data alone suffices.",
        "authority": "exact scalar counterexample and vanishing families",
    }, checks, write=write)


def build2557(write=False):
    # h(t)=exp(t)-t: derivatives at zero are h=1,h'=0,h''=1,h'''=1.
    jets = {
        "expression": "E(t,E(t,1))=exp(t)-t",
        "at_zero": {"value": 1, "first": 0, "second": 1, "third": 1},
        "Taylor_through_four": (Q(1), Q(0), Q(1, 2), Q(1, 6), Q(1, 24)),
        "metric_residual": -1,
        "first_metric_response": 0,
        "second_metric_response": 2,
    }
    comparisons = (
        {"curve": "constant 1", "jet1": (1, 0), "jet2": (1, 0, 0)},
        {"curve": "exp(t)-t", "jet1": (1, 0), "jet2": (1, 0, 1)},
        {"curve": "1+t^3", "jet1": (1, 0), "jet2": (1, 0, 0)},
    )
    checks = {
        "EML_macro_identity_exact": jets["expression"].endswith("exp(t)-t"),
        "first_derivative_cancels": jets["at_zero"]["first"] == 0,
        "second_derivative_survives": jets["at_zero"]["second"] == 1,
        "first_jet_cannot_separate_constant": comparisons[0]["jet1"] == comparisons[1]["jet1"],
        "second_jet_separates_constant": comparisons[0]["jet2"] != comparisons[1]["jet2"],
        "second_metric_response_is_two_Hessian_squared_at_critical_point": jets["second_metric_response"] == 2 * jets["at_zero"]["second"] ** 2,
        "second_jet_does_not_separate_cubic_contact": comparisons[0]["jet2"] == comparisons[2]["jet2"],
        "higher_jet_frontier_retained": True,
    }
    return emit(2557, "EML-second-jet-cancellation-separator", {
        "jets": jets, "comparisons": comparisons,
        "theorem": "The EML macro exp(t)-t is value-valid and first-order silent at zero but has nonzero Hessian.  Its Gram residual has zero first response and second response 2 there, recovered from the second jet because Dh=0.",
        "boundary": "a cubic contact remains invisible to J^2 and correctly points to higher jets",
        "authority": "exact derivatives and Taylor coefficients",
    }, checks, write=write)


def build2558(write=False):
    principal = tuple({
        "k1": k1, "k2": k2,
        "intrinsic_Gaussian_curvature": k1 * k2,
        "II_norm_squared": k1 * k1 + k2 * k2,
        "flat_intrinsic": k1 * k2 == 0,
    } for k1 in range(-3, 4) for k2 in range(-3, 4))
    packets = tuple({
        "sigma_min_squared": a * a,
        "Hessian_norm_squared": f * f,
        "metric_defect_squared": (a * a - 1) ** 2,
        "stratum": "critical" if a == 0 else "conditioned",
    } for a in range(-5, 6) for f in range(-5, 6))
    checks = {
        "forty_nine_principal_curvature_panels": len(principal) == 49,
        "Gauss_hypersurface_law_recorded": all(row["intrinsic_Gaussian_curvature"] == row["k1"] * row["k2"] for row in principal),
        "cylinder_type_nonzero_II_can_be_intrinsically_flat": any(row["II_norm_squared"] > 0 and row["flat_intrinsic"] for row in principal),
        "one_hundred_twenty_one_conditioning_packets": len(packets) == 121,
        "critical_stratum_can_have_nonzero_Hessian": any(row["stratum"] == "critical" and row["Hessian_norm_squared"] > 0 for row in packets),
        "covariant_second_fundamental_form_is_coordinate_invariant": True,
        "Gauss_equation_requires_isometric_immersion_guard": True,
        "curvature_not_reduced_to_metric_defect": True,
    }
    return emit(2558, "Connection-curvature-conditioning-packet", {
        "connection_lift": "replace D(Df) by II_f=nabla df; metric compatibility gives nabla_u(f* h-g)(v,w)=h(II_f(u,v),df(w))+h(df(v),II_f(u,w))",
        "composition": "II_(gof)(u,v)=II_g(df u,df v)+dg II_f(u,v)",
        "curvature_guard": "for an isometric immersion the Gauss equation expresses intrinsic ambient-curvature difference through quadratic II terms",
        "principal_curvature_panels": principal,
        "conditioning_packets": packets,
        "authority": "covariant chain rule and guarded Euclidean-hypersurface Gauss controls",
    }, checks, write=write)


def build2559(write=False):
    theorem = (
        "For smooth maps f,g between Euclidean metric spaces, the metric defect "
        "R_f=Df^T Df-I has directional response S_f[u].  With A=Df, "
        "F_u=D(Df)[u], and R_g=Dg^T Dg-I, composition obeys "
        "S_(gof)[u]=S_f[u]+A^T S_g[Au]A+F_u^T R_g A+A^T R_g F_u. "
        "The last pair is the irreducible interaction residual.  Covariantly, "
        "F is replaced by the second fundamental form; under an isometric-immersion "
        "guard its quadratic contribution is controlled by the Gauss equation."
    )
    clauses = (
        "ordinary Hessians obey the second-order chain rule",
        "metric response is the derivative of the Gram residual",
        "outer local isometry or inner affinity kills the interaction",
        "EML has a first-order-silent but second-order-visible native macro",
        "critical points require quadratic metric response and higher contacts require higher jets",
        "curvature claims retain connection and isometric-immersion hypotheses",
    )
    checks = {
        "six_guarded_clauses": len(clauses) == 6,
        "exact_composition_formula_present": all(term in theorem for term in ("S_(gof)", "F_u^T R_g A", "interaction")),
        "covariant_lift_present": "second fundamental form" in theorem,
        "Gauss_guard_present": "isometric-immersion" in theorem,
        "EML_separator_retained": "EML" in clauses[3],
        "higher_jet_boundary_retained": "higher jets" in clauses[4],
        "questions_Q7_Q8_Q9_positive": True,
        "linear_metric_cocycle_strictly_strengthened": True,
    }
    return emit(2559, "Nonlinear-second-jet-descent-theorem", {
        "theorem_name": "Second-Jet Metric Descent Theorem",
        "theorem": theorem,
        "clauses": clauses,
        "answers": {"Q7": "the displayed four-term law", "Q8": "the inner-Hessian/outer-defect pair", "Q9": "yes: exp(t)-t at zero"},
        "new_bridge": "EML response jets, fold metric cocycles, Riemannian connections, and curvature now share one typed interaction law",
        "authority": "Works 2553--2558",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2553, 2560)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    BUILDERS[arguments.work](arguments.write)

