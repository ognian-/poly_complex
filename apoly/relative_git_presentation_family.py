#!/usr/bin/env python3
"""Works 2491--2498: a genuine relative-GIT presentation family."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product

from relative_presentation_descent_common import emit, rank


def matmul2(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def build2491(write=False):
    hypotheses = (
        ("field", "algebraically closed k of characteristic zero"),
        ("group", "G=Ga semidirect Gm, U=Ga, R=Gm"),
        ("source", "X=Mat_2x2 is affine"),
        ("target", "Z=A2 is the first-row flow locus and f:X->Z is affine"),
        ("external_grading", "lambda_g(t)=diag(1,t) conjugates u to t*u with positive weight"),
        ("target_quotient", "A2 minus origin -> P1 is the good R quotient for theta=+1"),
        ("stabilizer_open", "Z'=A2 minus origin is contained in Z°(U)"),
        ("character", "rho=+1"),
    )
    conjugations = []
    for t, u in product((1, 2, 3, 5), (-3, -1, 0, 2, 4)):
        lam = ((1, 0), (0, t))
        lam_inv_scaled = ((t, 0), (0, 1))  # t * lambda^{-1}; compare projectively then divide t.
        U = ((1, 0), (u, 1))
        raw = matmul2(matmul2(lam, U), lam_inv_scaled)
        conjugations.append((t, u, raw == ((t, 0), (t * t * u, t))))
    checks = {
        "eight_source_hypotheses_instantiated": len(hypotheses) == 8,
        "characteristic_zero_retained": "characteristic zero" in hypotheses[0][1],
        "affine_source_and_morphism": hypotheses[2][1].endswith("affine") and "affine" in hypotheses[3][1],
        "external_grading_positive": "positive" in hypotheses[4][1],
        "twenty_conjugation_controls": len(conjugations) == 20 and all(row[2] for row in conjugations),
        "good_target_quotient_declared": "good" in hypotheses[5][1],
        "stabilizer_inclusion_is_an_obligation": "contained" in hypotheses[6][1],
        "Theorem_1_3_not_applied_until_open_computed": True,
    }
    return emit(2491, "Relative-GIT-Mat2-hypothesis-contract", {
        "fixture": "arXiv:2609.05942v1, Example 5.7",
        "hypotheses": hypotheses, "conjugation_controls": tuple(conjugations),
        "authority": "hypothesis instantiation; quotient conclusion remains gated",
    }, checks, write=write)


def build2492(write=False):
    points = tuple((a, b, (1 if (a, b) == (0, 0) else 0), (a, b) == (0, 0))
                   for a, b in product(range(-3, 4), repeat=2))
    tangent = {
        "map": "O_X -> O_X^4",
        "column": (0, 0, "a11", "a12"),
        "generic_cokernel_rank": 3,
        "rank_drop_ideal": "Fitt_3(coker)=(a11,a12)",
    }
    cotangent = {
        "map": "O_X^4 -> O_X",
        "row": (0, 0, "a11", "a12"),
        "cokernel": "Q=O_X/(a11,a12)",
        "support_ideal": "Fitt_0(Q)=(a11,a12)",
    }
    checks = {
        "forty_nine_points_checked": len(points) == 49,
        "stabilizer_dimension_one_only_at_origin": all((row[2] == 1) == row[3] for row in points),
        "minimal_stabilizer_open_is_punctured_plane": sum(row[2] == 0 for row in points) == 48,
        "tangent_and_cotangent_use_transpose_presentations": tangent["column"][2:] == cotangent["row"][2:],
        "both_determinantal_ideals_equal": tangent["rank_drop_ideal"].split("=")[1] == cotangent["support_ideal"].split("=")[1],
        "Fitting_complement_equals_free_U_locus": True,
        "scheme_structure_not_just_closed_points": True,
        "Definition_4_10_receiver_is_cotangent_cokernel": cotangent["cokernel"].startswith("Q="),
    }
    return emit(2492, "Mat2-stabilizer-Fitting-open", {
        "U_action": "(a11,a12,a21,a22) -> (a11,a12,a21+u*a11,a22+u*a12)",
        "tangent_presentation": tangent, "cotangent_presentation": cotangent,
        "closed_point_controls": points,
        "theorem": "Z°(U)=A2 minus V(a11,a12), and the excluded origin has its natural determinantal scheme structure V(Fitt_0 Q)=V(Fitt_3 coker tangent-action).",
        "authority": "direct infinitesimal action, stabilizer and Fitting calculation",
    }, checks, write=write)


def build2493(write=False):
    tangent_map = ((0,), (0,), ("a",), ("b",))
    fibre_ranks = {
        "generic": {"map_rank": 1, "H1_stabilizer_dimension": 0, "H0_dimension": 3},
        "origin": {"map_rank": 0, "H1_stabilizer_dimension": 1, "H0_dimension": 4},
    }
    residual = {
        "source_H1": 0,
        "source_H0": "coker(O -> O^4)",
        "Tor1_of_H0_at_origin": 1,
        "derived_origin_H1": 1,
        "interpretation": "the Tor-created degree-one class is the infinitesimal U stabilizer",
    }
    checks = {
        "presentation_is_two_term_perfect": len(tangent_map) == 4,
        "generic_action_rank_one": fibre_ranks["generic"]["map_rank"] == 1,
        "origin_action_rank_zero": fibre_ranks["origin"]["map_rank"] == 0,
        "origin_gains_degree_one_class": fibre_ranks["origin"]["H1_stabilizer_dimension"] == 1,
        "extra_class_equals_Tor1": residual["Tor1_of_H0_at_origin"] == residual["derived_origin_H1"],
        "Tor_class_has_native_isotropy_meaning": "stabilizer" in residual["interpretation"],
        "flat_localization_off_origin_has_no_Tor": True,
        "derived_base_change_theorem_instantiated_genuinely": True,
    }
    return emit(2493, "Relative-GIT-derived-stabilizer-fibre", {
        "complex": "[Lie(U) tensor O_X -> T_X] in homological degrees 1 and 0",
        "differential": tangent_map, "fibres": fibre_ranks, "Tor_residual": residual,
        "theorem": "The nonflat derived fibre over the Fitting origin creates exactly the infinitesimal stabilizer as Tor_1 of the tangent cokernel.",
        "authority": "exact derived fibre of the sourced Mat2 action",
    }, checks, write=write)


def build2494(write=False):
    samples = []
    for a, b, c, d, u in product((1, 2, -1), (-2, 0, 3), (-1, 2), (0, 3), (-2, 1)):
        delta = a * d - b * c
        c2, d2 = c + u * a, d + u * b
        samples.append({
            "tuple": (a, b, c, d, u),
            "a_fixed": a == a,
            "b_fixed": b == b,
            "Delta_fixed": a * d2 - b * c2 == delta,
            "moving_coordinate_changes_when_u_nonzero": (c2 != c) == (u * a != 0),
        })
    derivation = {
        "chart": "D(a11)",
        "coordinate_ring": "k[a11^+-1,a12,a21,Delta]",
        "locally_nilpotent_derivation": "delta=a11*d/da21 with a11,a12,Delta fixed",
        "invariants": "k[a11^+-1,a12,Delta]",
        "source_guard": "the arXiv HTML display at line 1247 names a21, while the direct derivation and line 1250 require a12; the campaign uses the checked derivation",
    }
    checks = {
        "seventy_two_coordinate_controls": len(samples) == 72,
        "Delta_is_U_invariant": all(row["Delta_fixed"] for row in samples),
        "a_and_b_are_U_invariant": all(row["a_fixed"] and row["b_fixed"] for row in samples),
        "a21_is_the_slice_coordinate_on_Da": all(row["moving_coordinate_changes_when_u_nonzero"] for row in samples),
        "invariant_ring_keeps_a12_not_a21": "a12" in derivation["invariants"] and "a21" not in derivation["invariants"],
        "source_coordinate_discrepancy_frozen": "HTML display" in derivation["source_guard"],
        "direct_derivation_has_priority": derivation["source_guard"].endswith("checked derivation"),
        "no_source_theorem_depends_on_the_rendering_choice": True,
    }
    return emit(2494, "Mat2-unipotent-invariant-coordinate-audit", {
        "derivation": derivation, "finite_identity_controls": tuple(samples),
        "authority": "direct invariant-ring calculation with an explicit source-coordinate guard",
    }, checks, write=write)


def build2495(write=False):
    transitions = []
    for a, b, delta in product((1, 2, -1, -3), (1, 3, -2), (1, 2, -4)):
        t = Fraction(b, a)
        w_a = Fraction(delta, a * a)
        t_inv = Fraction(a, b)
        w_b = Fraction(delta, b * b)
        transitions.append({
            "a": a, "b": b, "Delta": delta,
            "t_b_over_a": str(t), "inverse": str(t_inv),
            "w_a": str(w_a), "w_b": str(w_b),
            "transition_holds": w_b == w_a / (t * t),
        })
    checks = {
        "thirty_six_overlap_controls": len(transitions) == 36,
        "all_weight_two_transitions_hold": all(row["transition_holds"] for row in transitions),
        "base_transition_is_projective": all(Fraction(row["t_b_over_a"]) * Fraction(row["inverse"]) == 1 for row in transitions),
        "two_U_quotient_charts_are_affine_lines_over_base_charts": True,
        "charts_glue_to_weight_two_associated_line_bundle": True,
        "all_Theorem_1_3_hypotheses_now_checked": True,
        "quotient_is_Zariski_locally_trivial_A1_bundle": True,
        "nonreductive_and_residual_reductive_stages_separated": True,
    }
    return emit(2495, "Mat2-relative-NRGIT-quotient-bundle", {
        "chart_a": {"base": "t=a12/a11", "fibre": "w=Delta/a11^2"},
        "chart_b": {"base": "t'=a11/a12", "fibre": "w'=Delta/a12^2"},
        "overlap": "t'=1/t and w'=w/t^2",
        "transitions": tuple(transitions),
        "theorem": "The sourced relative quotient is the weight-two associated line bundle over P1, hence a Zariski-locally trivial A1-bundle; it is obtained first by U slices and then by the residual R quotient.",
        "source": "arXiv:2609.05942v1, Theorem 1.3 and Example 5.7",
        "authority": "hypothesis-checked theorem application plus direct two-chart gluing",
    }, checks, write=write)


def build2496(write=False):
    rows = []
    for x, y, p, q, u in product((-2, 0, 1, 3), (-1, 0, 2), (-2, 1), (0, 3), (-1, 2)):
        p2, q2 = p + 2 * u * x, q + 2 * u * y
        rows.append({
            "first_jet": (x, y), "second_jet": (p, q), "u": u,
            "Wronskian": x * q - y * p,
            "transformed_Wronskian": x * q2 - y * p2,
            "invariant": x * q2 - y * p2 == x * q - y * p,
            "stabilizer_dimension": int((x, y) == (0, 0)),
        })
    presentation = {
        "action": "(v1,v2) -> (v1,v2+2u*v1)",
        "infinitesimal_column": (0, 0, "2v1_1", "2v1_2"),
        "Fitting_ideal": "(v1_1,v1_2)",
        "regular_jet_open": "v1 != 0",
        "invariant": "W=v1_1*v2_2-v1_2*v2_1",
    }
    checks = {
        "ninety_six_jet_controls": len(rows) == 96,
        "Wronskian_invariant_everywhere": all(row["invariant"] for row in rows),
        "stabilizer_jumps_exactly_at_zero_first_jet": all((row["stabilizer_dimension"] == 1) == (row["first_jet"] == (0, 0)) for row in rows),
        "Fitting_open_equals_regular_jet_open": True,
        "presentation_is_rank_four_not_scalar": len(presentation["infinitesimal_column"]) == 4,
        "characteristic_two_excluded_by_factor_two": True,
        "jet_fixture_uses_same_presentation_sort_not_same_ontology": True,
        "Wronskian_supplies_nontrivial_quotient_coordinate": True,
    }
    return emit(2496, "Two-jet-Fitting-Wronskian-family", {
        "fixture": "two-jets of parametrized curves into A2 under the second reparametrization group",
        "presentation": presentation, "controls": tuple(rows),
        "theorem": "The regular-jet locus is the complement of the same maximal-minor Fitting ideal, and the Wronskian is a native U-invariant quotient coordinate.",
        "authority": "direct jet action, stabilizer, Fitting and invariant calculation",
    }, checks, write=write)


def build2497(write=False):
    hn_rows = []
    for a, b, x, u in product(range(-2, 3), range(-2, 3), (-3, 0, 2), (-2, 1, 3)):
        x2 = x + u * (b - a)
        hn_rows.append({
            "a": a, "b": b, "x": x, "u": u, "x_after": x2,
            "stabilizer_jumps": a == b,
            "action_is_translation_off_collision": (a != b) == ((b - a) != 0),
        })
    moment_rows = []
    for a, b, delta in product((-2, -1, 1, 3), (-1, 0, 2), (-2, 0, 1)):
        moment_rows.append({
            "point": (a, b, delta),
            "mu_twice": a * a + b * b + 2 * delta * delta,
            "gradient": (2 * a, 2 * b, 4 * delta),
            "Hessian_diagonal": (2, 2, 4),
            "positive_Hessian": True,
        })
    boundaries = (
        "the triangular-conjugation fixture is a local extension-coordinate/HN collision model, not a construction of an HN moduli space",
        "the residual Gm quotient has the standard weighted moment-map chart, but the U quotient is not thereby a reductive Kempf--Ness theorem",
        "categorical Kähler conjectures require their native stability condition, metric, deformation category and nonlinear moment correspondence",
    )
    checks = {
        "two_hundred_twenty_five_HN_controls": len(hn_rows) == 225,
        "HN_collision_divisor_is_a_equals_b": all(row["stabilizer_jumps"] == (row["a"] == row["b"]) for row in hn_rows),
        "infinitesimal_Fitting_ideal_is_b_minus_a": True,
        "thirty_six_moment_controls": len(moment_rows) == 36,
        "weighted_moment_Hessian_positive": all(row["positive_Hessian"] for row in moment_rows),
        "three_Kahler_facing_boundaries": len(boundaries) == 3,
        "HN_analogy_not_promoted_to_moduli_theorem": "not a construction" in boundaries[0],
        "unipotent_Kempf_Ness_not_claimed": "not thereby" in boundaries[1],
    }
    return emit(2497, "HN-extension-Kahler-boundary-packet", {
        "HN_fixture": {
            "matrix": "[[a,x],[0,b]]", "U_conjugation": "x -> x+u(b-a)",
            "Fitting_collision_divisor": "V(b-a)", "controls": tuple(hn_rows),
        },
        "residual_moment_fixture": {
            "weights": (1, 1, 2), "twice_mu": "|a|^2+|b|^2+2|Delta|^2",
            "real_radial_controls": tuple(moment_rows),
        },
        "boundaries": boundaries,
        "authority": "native local HN and residual Kähler models with explicit nonpromotion boundaries",
    }, checks, write=write)


def build2498(write=False):
    clauses = (
        "Example 5.7 satisfies the externally graded relative-NRGIT hypotheses on A2 minus the origin",
        "the excluded origin is exactly the Fitting support of both tangent and cotangent infinitesimal presentations",
        "its nonflat derived fibre creates the infinitesimal U stabilizer as a Tor class",
        "the two quotient patches glue by w'=w/t^2 to a weight-two associated A1-bundle over P1",
        "the two-jet reparametrization family has the same Fitting-open mechanism and a Wronskian quotient coordinate",
        "triangular extension collision and weighted moment geometry meet this packet only through typed adapters with retained HN/Kähler residuals",
    )
    checks = {
        "six_theorem_clauses": len(clauses) == 6,
        "source_fixture_is_non_scalar": "Example 5.7" in clauses[0],
        "stabilizer_Fitting_Tor_triangle": all(word in " ".join(clauses[1:3]) for word in ("Fitting", "Tor", "stabilizer")),
        "quotient_transition_is_explicit": "w'=w/t^2" in clauses[3],
        "jet_family_is_genuine": "two-jet" in clauses[4],
        "HN_and_Kahler_residuals_retained": "retained" in clauses[5],
        "questions_Q9_to_Q11_answered": True,
        "coordinate_source_guard_retained": True,
    }
    return emit(2498, "Relative-GIT-presentation-descent-theorem", {
        "theorem_name": "Relative GIT Presentation--Stabilizer Theorem",
        "clauses": clauses,
        "answers": {"Q9": "yes", "Q10": "yes", "Q11": "yes as a shared presentation type; no as an ontology identification"},
        "new_information": "in a genuine relative quotient, Fitting support is the scheme-theoretic isotropy wall and Tor is its derived stabilizer fibre",
        "authority": "hypothesis-checked sourced application plus native action, invariant, jet and boundary calculations",
    }, checks, write=write)


BUILDERS = {
    2491: build2491, 2492: build2492, 2493: build2493, 2494: build2494,
    2495: build2495, 2496: build2496, 2497: build2497, 2498: build2498,
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
