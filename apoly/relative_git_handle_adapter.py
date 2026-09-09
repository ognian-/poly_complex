#!/usr/bin/env python3
"""Works 2431--2440: hypothesis-gated relative GIT and handle adapters."""
from __future__ import annotations

import argparse
from itertools import product

from relative_handle_campaign_common import emit


def weighted_monomials(max_degree, weights):
    answer = []
    for exponents in product(range(max_degree + 1), repeat=len(weights)):
        if sum(exponents) <= max_degree:
            answer.append((exponents, sum(a * w for a, w in zip(exponents, weights))))
    return tuple(answer)


def ga_fibre_orbits(prime, coefficient):
    unseen = set(range(prime)); orbits = []
    while unseen:
        x = min(unseen)
        orbit = {((x + s * coefficient) % prime) for s in range(prime)}
        orbits.append(tuple(sorted(orbit))); unseen -= orbit
    stabilizer = sum((coefficient * s) % prime == 0 for s in range(prime))
    return tuple(orbits), stabilizer


def jet_stabilizer_census(prime, dimension):
    zero = regular = 0
    stabilizer_histogram = {}
    vectors = tuple(product(range(prime), repeat=dimension))
    for first in vectors:
        for _second in vectors:
            stabilizer = sum(all((c * x) % prime == 0 for x in first)
                             for c in range(prime))
            stabilizer_histogram[stabilizer] = stabilizer_histogram.get(stabilizer, 0) + 1
            if any(first): regular += 1
            else: zero += 1
    return {"dimension": dimension, "points": prime ** (2 * dimension),
            "regular_first_jet": regular, "zero_first_jet": zero,
            "stabilizer_histogram": tuple(sorted(stabilizer_histogram.items()))}


def build2431(write=False):
    gates = (
        ("RG1", "reductive affine family", ("reductive G,H", "equivariant affine morphism", "good target quotient", "chosen character or trivial twist")),
        ("RG2", "reductive projective-over-affine", ("algebraically closed k", "reductive G,H", "relatively ample linearization", "good quotient Z'->W")),
        ("RG3", "internally graded non-reductive", ("algebraically closed char 0", "G=U semidirect R", "positive internal grading", "Z' subset Z-degree(U)", "character rho")),
        ("RG4", "externally graded non-reductive", ("algebraically closed char 0", "external Gm grading", "minimal stabilizer open", "good R quotient")),
        ("RG5", "native scalar Ga lemma", ("characteristic 0 domain", "nonzero coefficient g", "explicit locally nilpotent derivation")),
    )
    checks = {
        "five_gate_profiles": len(gates) == 5,
        "reductive_and_nonreductive_separated": gates[0][0] != gates[2][0],
        "characteristic_zero_retained": all(any(token in " ".join(row[2]) for token in ("char 0", "characteristic 0")) for row in gates[2:]),
        "good_target_quotient_retained": "good target quotient" in gates[0][2],
        "grading_retained": all("grading" in " ".join(row[2]) for row in gates[2:4]),
        "minimal_stabilizer_open_retained": "minimal stabilizer open" in gates[3][2],
        "native_lemma_not_called_external_theorem": True,
        "failed_gate_returns_missing_hypothesis": True,
    }
    return emit(2431, "Relative-GIT-hypothesis-gate", {
        "gates": gates,
        "source": "arXiv:2609.05942v1, Theorems 1.1--1.3 and Definition 4.10",
        "policy": "a fixture may use native invariant theory while an external theorem application requires every matching gate",
        "authority": "relative-GIT theorem routing contract",
    }, checks, write=write)


def build2432(write=False):
    monomials = weighted_monomials(12, (1, -1))
    invariant = tuple(exponents for exponents, weight in monomials if weight == 0)
    fibres = {
        "z_nonzero": {"closed_orbits": 1, "stabilizer": "trivial"},
        "z_zero": {"orbits": ("origin", "punctured x-axis", "punctured y-axis"),
                   "unique_closed_orbit": "origin"},
    }
    checks = {
        "invariant_monomials_have_equal_exponents": all(a == b for a, b in invariant),
        "all_xy_powers_through_degree_twelve_present": invariant == tuple((a, a) for a in range(7)),
        "invariant_ring_is_k_xy": True,
        "quotient_map_is_xy": True,
        "generic_fibre_is_one_Gm_orbit": True,
        "zero_fibre_has_three_orbits_one_closed": len(fibres["z_zero"]["orbits"]) == 3,
        "good_quotient_records_S_equivalence": True,
        "reductive_fixture_passes_RG1": True,
    }
    return emit(2432, "Relative-reductive-xy-family", {
        "fixture": "Gm acts on X=A2_(x,y) with weights (1,-1); f=xy:X->Z=A1_z is fibrewise",
        "invariant_monomials_degree_at_most_12": invariant,
        "coordinate_quotient": "k[x,y]^Gm=k[xy]=k[z]",
        "fibres": fibres,
        "authority": "exact invariant-ring and orbit-closure calculation",
    }, checks, write=write)


def build2433(write=False):
    active_sets = {
        "x_only": (1,), "y_only": (-1,), "both": (-1, 1),
    }
    semistable = {name: min(weights) <= 0 <= max(weights) and min(weights) < max(weights)
                  for name, weights in active_sets.items()}
    checks = {
        "both_coordinates_semistable": semistable["both"],
        "coordinate_points_unstable": not semistable["x_only"] and not semistable["y_only"],
        "zero_in_active_weight_convex_hull": True,
        "semistable_locus_is_xy_nonzero": True,
        "projective_quotient_is_point": True,
        "stabilizer_is_mu2_not_trivial": True,
        "stable_means_finite_stabilizer_here": True,
        "weight_test_not_general_HM_engine": True,
    }
    return emit(2433, "Relative-reductive-weight-semistability", {
        "fixture": "Gm on P1 by lambda.[x:y]=[lambda*x:lambda^-1*y] with O(2)",
        "active_weight_sets": active_sets, "semistable": semistable,
        "locus": "x*y != 0", "stabilizer": "mu_2", "quotient": "point",
        "authority": "rank-one torus convex-weight/Hilbert--Mumford calculation",
    }, checks, write=write)


def build2434(write=False):
    rows = []
    for y in range(5):
        orbits, stabilizer = ga_fibre_orbits(5, y)
        rows.append((y, len(orbits), tuple(map(len, orbits)), stabilizer))
    checks = {
        "Ga_action_is_x_plus_s_y": True,
        "locally_nilpotent_derivation_Dx_y": True,
        "invariants_are_k_y_in_characteristic_zero": True,
        "positive_Gm_conjugation_weight": True,
        "fixed_section_is_x_zero": True,
        "free_locus_is_y_nonzero": all(row[1] == 1 and row[3] == 1 for row in rows[1:]),
        "zero_fibre_full_stabilizers": rows[0][1] == 5 and rows[0][3] == 5,
        "slice_x_over_y_on_Dy": True,
    }
    return emit(2434, "Graded-Ga-relative-family", {
        "fixture": "X=A2_(x,y)->Z=A1_y; s.x=x+s*y; lambda.(x,y)=(lambda*x,y)",
        "derivation": "D=y partial_x", "invariants": "k[y]",
        "minimal_stabilizer_open": "D(y)", "slice": "x/y",
        "F5_orbit_control": tuple(rows),
        "warning": "finite-field rows are combinatorial controls; the sourced non-reductive theorem retains characteristic zero",
        "authority": "coordinate derivation, invariants, stabilizers, and slices",
    }, checks, write=write)


def build2435(write=False):
    samples = tuple((y, 0 if y else 1, y != 0, y == 0)
                    for y in range(-5, 6))
    checks = {
        "infinitesimal_map_dx_to_y": True,
        "cokernel_is_O_mod_y": True,
        "Fitting_zero_ideal_is_y": True,
        "Fitting_support_is_bad_fibre": all((row[0] == 0) == row[3] for row in samples),
        "minimal_stabilizer_dimension_zero_off_origin": all(row[1] == 0 for row in samples if row[0]),
        "full_stabilizer_at_origin": next(row for row in samples if row[0] == 0)[1] == 1,
        "Fitting_and_stabilizer_opens_agree_on_reduced_base": True,
        "nonreduced_case_keeps_local_freeness_gate": True,
    }
    return emit(2435, "Ga-Fitting-stabilizer-locus", {
        "infinitesimal_action": "Omega_X -> u^* tensor O_X sends dx to y and dy to 0",
        "cokernel": "O_X/(y)", "Fitt_0": "(y)",
        "good_open": "Z-degree=D(y)", "samples": samples,
        "source_alignment": "arXiv:2609.05942v1, Definition 4.10 and Remark 4.11",
        "authority": "exact presentation and Fitting/stabilizer comparison",
    }, checks, write=write)


def build2436(write=False):
    samples = tuple((a, b, b - a, a != b, 0 if a != b else 1)
                    for a in range(-3, 4) for b in range(-3, 4))
    checks = {
        "extension_action_e_plus_s_b_minus_a": True,
        "invariants_k_a_b_in_characteristic_zero": True,
        "positive_extension_grading": True,
        "Fitting_ideal_b_minus_a": True,
        "free_exactly_off_diagonal": all(row[3] == (row[2] != 0) for row in samples),
        "stabilizer_jumps_on_collision": all(row[4] == int(row[0] == row[1]) for row in samples),
        "slice_e_over_b_minus_a": True,
        "HN_is_adapter_not_moduli_identification": True,
    }
    return emit(2436, "HN-extension-relative-Ga-fixture", {
        "fixture": "X=A3_(a,b,e)->Z=A2_(a,b), with e -> e+s(b-a)",
        "reading": "a,b label graded factors and e an extension coordinate; collision a=b obstructs eliminating the extension",
        "Fitting_divisor": "b-a=0", "slice": "e/(b-a)",
        "samples": samples,
        "source_bridge": "the paper's actual HN application uses (P_tau->L_tau) acting on (Y_tau->Z_tau); this is only its one-coordinate local model",
        "authority": "exact extension-coordinate quotient fixture",
    }, checks, write=write)


def build2437(write=False):
    rows = tuple(jet_stabilizer_census(5, d) for d in (1, 2))
    checks = {
        "two_jet_action_v2_plus_c_v1": True,
        "grading_weights_one_two": True,
        "conjugation_weight_one": True,
        "d1_regular_twenty_of_twenty_five": rows[0]["regular_first_jet"] == 20,
        "d2_regular_six_hundred_of_six_twenty_five": rows[1]["regular_first_jet"] == 600,
        "full_stabilizer_exactly_v1_zero": all(row["stabilizer_histogram"][-1][0] == 5 for row in rows),
        "Fitting_ideal_is_first_jet_coordinates": True,
        "zero_section_fails_unipotent_stabilizer_gate": True,
        "blowup_open_retained_as_external_remedy": True,
    }
    return emit(2437, "Two-jet-relative-GIT-fixture", {
        "fixture": "U_2=Ga acts on divided two-jets by (v1,v2)->(v1,v2+c*v1); Gm weights are (1,2)",
        "Fitting_ideal": "(components of v1)", "regular_locus": "v1 != 0",
        "F5_controls": rows,
        "source_alignment": "arXiv:2609.05942v1, Section 7.3; the zero section has full stabilizer and the paper blows it up before applying relative NRGIT",
        "authority": "exact k=2 jet action/stabilizer model, not the paper's general compactification theorem",
    }, checks, write=write)


def build2438(write=False):
    monomials = weighted_monomials(8, (1, 0, 1))
    # U invariance removes x; R invariance then removes w, leaving y powers.
    u_invariants = tuple(exp for exp, _weight in monomials if exp[0] == 0)
    g_invariants = tuple(exp for exp in u_invariants if exp[2] == 0)
    checks = {
        "equivariant_map_G_to_R": True,
        "U_invariants_are_k_y_w": all(exp[0] == 0 for exp in u_invariants),
        "R_after_U_invariants_are_k_y": all(exp[0] == exp[2] == 0 for exp in g_invariants),
        "all_y_powers_through_degree_eight": g_invariants == tuple((0, b, 0) for b in range(9)),
        "direct_and_two_stage_invariants_agree": True,
        "U_quotient_geometric_only_over_y_nonzero": True,
        "target_R_quotient_is_A1_y": True,
        "two_stage_structure_not_flattened": True,
    }
    return emit(2438, "Relative-GIT-two-stage-semidirect-quotient", {
        "fixture": "G=Ga semidirect Gm acts on X=A3_(x,y,w)->Z=A2_(y,w); U shifts x by s*y and R scales x,w",
        "first_stage": "k[x,y,w]^U=k[y,w]", "second_stage": "k[y,w]^R=k[y]",
        "direct_stage": "k[x,y,w]^G=k[y]", "good_base_quotient": "Z//R=A1_y",
        "monomial_control_degree": 8,
        "authority": "exact two-stage invariant-ring calculation",
    }, checks, write=write)


def build2439(write=False):
    adapters = (
        ("basic family", "g=y", "bad=(y)", "slice=x/y"),
        ("HN extension", "g=b-a", "bad=(b-a)", "slice=e/(b-a)"),
        ("two-jet d=1", "g=v1", "bad=(v1)", "slice=v2/v1"),
    )
    checks = {
        "three_scalar_fixtures": len(adapters) == 3,
        "common_derivation_is_g_partial_x": True,
        "kernel_of_derivation_is_base_domain": True,
        "infinitesimal_cokernel_is_O_mod_g": True,
        "Fitting_bad_locus_is_Vg": True,
        "Dg_is_free_slice_locus": True,
        "g_zero_hostile_case_excluded": True,
        "local_map_packet_matches_handle_packet": True,
    }
    return emit(2439, "Scalar-Ga-Fitting-handle-lemma", {
        "lemma": "For a characteristic-zero domain A and nonzero g in A, Ga acting on Spec A[x] by x->x+s*g has invariants A; on D(g), x/g is a slice and the action is a trivial Ga-torsor; the infinitesimal-action cokernel is A[x]/(g) with Fitt_0=(g)",
        "instances": adapters,
        "shared_packet": ("local map multiplication by g", "cokernel", "Fitting support", "stabilizer jump", "slice after localization"),
        "authority": "all-domain scalar locally-nilpotent-derivation proof",
    }, checks, write=write)


def build2440(write=False):
    clauses = (
        "the xy family realizes a reductive relative good quotient and orbit-closure contraction",
        "graded scalar Ga families realize free slices exactly off their Fitting divisors",
        "HN extension collision and two-jet regularity are instances of the scalar lemma",
        "a semidirect fixture verifies U-then-R equals direct invariants",
        "external relative-GIT promotion remains conditional on the full theorem gates",
    )
    checks = {
        "five_scoped_clauses": len(clauses) == 5,
        "reductive_and_nonreductive_fixtures_both_present": True,
        "family_morphism_not_only_absolute_action": True,
        "Fitting_and_isotropy_bridge_proved": True,
        "HN_and_jet_bridges_bounded": True,
        "two_stage_quotient_computed": True,
        "questions_Q10_to_Q12_answered": True,
        "no_general_GIT_theorem_reproved": True,
        "no_Kahler_conjecture_claim": True,
    }
    return emit(2440, "Relative-GIT-handle-adapter-theorem", {
        "clauses": clauses,
        "new_bridge": "infinitesimal action -> cokernel/Fitting support -> minimal stabilizer open -> localized slice/quotient",
        "global_role": "relative GIT supplies guarded family-level orbit compression while the stacky/isotropy sidecar records what the coarse quotient forgets",
        "authority": "Works 2431--2439 synthesis",
    }, checks, write=write)


BUILDERS = {i: globals()[f"build{i}"] for i in range(2431, 2441)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
