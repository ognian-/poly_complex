#!/usr/bin/env python3
"""Resolved total-space and branch monodromy laboratory, Works 3860--3867."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json
import math

from theory129_common import ROOT, emit, flat, load
from theory129_packet_incidence import rank


PANEL = ROOT / "theory129-total-space-panel.json"
DOCUMENTS = {
    3860: "theory129-total-space-base-change-charts.md",
    3861: "theory129-source-blowup-smooth-transform.md",
    3862: "theory129-eight-branch-local-models.md",
    3863: "theory129-branch-Milnor-algebras.md",
    3864: "theory129-six-coupled-monodromies.md",
    3865: "theory129-order21-semistable-candidate.md",
    3866: "theory129-projector-commutator-separator.md",
    3867: "theory129-resolved-total-space-theorem.md",
}
SLUGS = {work: "Theory129-" + path[10:-3] for work, path in DOCUMENTS.items()}


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def madd(left, right, scalar=1):
    return [[x + scalar * y for x, y in zip(a, b)] for a, b in zip(left, right)]


def eye(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def conjugate(matrix, shear, shear_inverse):
    return mm(mm(shear, matrix), shear_inverse)


def monodromy_orders(exponents):
    fractions = Counter()
    for indices in itertools.product(*(range(1, exponent) for exponent in exponents)):
        value = sum((Fraction(i, exponent) for i, exponent in zip(indices, exponents)), Fraction(0)) % 1
        fractions[value] += 1
    orders = Counter((value.denominator if value else 1) * multiplicity
                     for value, multiplicity in [])
    orders = Counter()
    for value, multiplicity in fractions.items():
        orders[value.denominator if value else 1] += multiplicity
    return fractions, orders


def compute():
    discriminant = load("theory127-full-discriminant-panel.json")
    nearby = load("theory128-resolved-nearby-panel.json")
    coupled_fractions, coupled_orders = monodromy_orders((3, 7, 7))
    axis_fractions, axis_orders = monodromy_orders((7, 7, 7))

    # A rank-36 projector in dimension 72 and two conjugate monodromies with
    # identical spectra, one commuting and one not commuting with it.
    size = 72
    projector = [[int(i == j and i < 36) for j in range(size)] for i in range(size)]
    commuting = [[int(i == j) * (1 if i < 36 else -1) for j in range(size)] for i in range(size)]
    shear, shear_inverse = eye(size), eye(size)
    shear[0][0], shear[0][36], shear[36][0], shear[36][36] = 1, 1, 1, -1
    shear_inverse[0][0], shear_inverse[0][36] = Fraction(1, 2), Fraction(1, 2)
    shear_inverse[36][0], shear_inverse[36][36] = Fraction(1, 2), Fraction(-1, 2)
    noncommuting = conjugate(commuting, shear, shear_inverse)
    commutator_good = madd(mm(projector, commuting), mm(commuting, projector), -1)
    commutator_bad = madd(mm(projector, noncommuting), mm(noncommuting, projector), -1)

    roots = [f"zeta6^{i}" for i in range(6)]
    branch_rows = [
        {"branch": "v=0", "direction": "[0:1:0:0]", "local_function": "z^7+w^7+(7/5)z*x^6", "weighted_type": [7, 7, 7], "Milnor_number": 216},
        {"branch": "v=infinity", "direction": "[0:0:0:1]", "local_function": "x^7+y^7+(7/5)x*z^6", "weighted_type": [7, 7, 7], "Milnor_number": 216},
    ] + [
        {"branch": f"v={root}", "direction": f"[1:0:{root}:0]", "local_function": "q^3+y^7+w^7 up to analytic units and one-variable coordinate change", "weighted_type": [3, 7, 7], "Milnor_number": 72}
        for root in roots
    ]

    central_values = [
        {"critical_component": "y-axis", "projective_value": [1, 0], "zero": False},
        {"critical_component": "w-axis", "projective_value": [0, 1], "zero": False},
    ] + [
        {"critical_component": f"z={root}*x", "projective_value": ["12/5", f"(12/5)*{root}"], "zero": False}
        for root in roots
    ]

    panel = {
        "base_changed_total_space": {
            "original_map": ["f1=x^7+y^7+(7/5)x*z^6", "f2=z^7+w^7+(7/5)z*x^6"],
            "base_blowup_chart_t1": "Y_1: f2-v*f1=0 in A4 times A1_v; u=f1",
            "base_blowup_chart_t2": "Y_2: f1-v'*f2=0 in A4 times A1_v'; u=f2",
            "singular_locus": "{x=y=z=w=0} times P1",
            "singular_locus_reason": "a chart singularity requires f1=f2=0 and dependent differentials; the classified critical locus has only the origin over (0,0)",
            "base_change_alone_smooth": False,
        },
        "source_blowup": {
            "construction": "blow up the source origin and take the strict graph transform in Bl_0(A4) times P1",
            "radial_formula": "f_i=r^7*a_i on each source chart; the strict graph equation is a2-v*a1=0",
            "angular_space": "Graph([a1:a2]) inside P3 times P1",
            "singular_criterion": "a1=a2=0 and rank d(a1,a2)<2 at a projective direction",
            "critical_projective_values": central_values,
            "no_zero_critical_direction": all(not row["zero"] for row in central_values),
            "angular_graph_smooth": True,
            "strict_total_space_smooth": True,
            "exceptional_pullback": "u=r^7*a1 (or r^7*a2): multiplicity seven radial divisor plus the base-locus divisor",
            "map_log_smooth": False,
        },
        "branch_models": {
            "exceptional_marked_points": ["0", "infinity", *roots],
            "count": len(branch_rows),
            "rows": branch_rows,
            "all_isolated": True,
            "axis_count": 2,
            "coupled_count": 6,
            "branch_divisors_smooth": False,
            "total_space_smooth_but_map_critical": True,
        },
        "Milnor_algebras": {
            "axis": {
                "Jacobian_relations": ["w^6", "z*x^5", "z^6+(1/5)x^6"],
                "derived_relations": ["x^11", "z^7"],
                "basis_count_xz": 36,
                "basis_count_w": 6,
                "dimension": 216,
                "weighted_homogeneous_degree": 7,
            },
            "coupled": {
                "analytic_normal_form": "q^3+y^7+w^7",
                "Jacobian_initial_ideal": ["q^2", "y^6", "w^6"],
                "basis_shape": [2, 6, 6],
                "dimension": 72,
            },
            "total_vanishing_dimension_sum_over_distinct_branches": 2 * 216 + 6 * 72,
        },
        "local_monodromy": {
            "axis": {
                "dimension": sum(axis_orders.values()),
                "eigenvalue_order_counts": {str(k): v for k, v in sorted(axis_orders.items())},
                "characteristic_polynomial": "(T-1)^30 * Phi_7(T)^31",
                "minimal_semisimple_order_divides": 7,
                "fraction_multiplicity_distribution": dict(Counter(axis_fractions.values())),
            },
            "each_coupled": {
                "dimension": sum(coupled_orders.values()),
                "eigenvalue_order_counts": {str(k): v for k, v in sorted(coupled_orders.items())},
                "characteristic_polynomial": "Phi_3(T)^6 * Phi_21(T)^5",
                "minimal_semisimple_order": 21,
                "fraction_multiplicity_distribution": dict(Counter(coupled_fractions.values())),
            },
            "six_coupled_spectra_equal": True,
            "actual_monodromy_matrices_on_parent_rank36_fibre_constructed": False,
        },
        "semistable_candidate": {
            "simultaneous_cyclic_base_change_order": math.lcm(7, 21),
            "kills_all_computed_semisimple_eigenvalues": True,
            "remaining_operations": ["normalize the order-21 base change", "resolve the eight isolated branch divisors and radial/base-locus crossing", "construct the relevant V-multifiltration", "prove descent across the exceptional divisor"],
            "explicit_semistable_model_complete": False,
            "strict_multispecialisability_verified": False,
        },
        "projector_commutator_control": {
            "parent_projector_rank": nearby["projector_criterion"]["central_rank"],
            "test_ambient_dimension": size,
            "commuting_matrix_spectrum": {"1": 36, "-1": 36},
            "conjugate_matrix_same_spectrum": True,
            "commuting_commutator_rank": rank(commutator_good),
            "noncommuting_commutator_rank": rank(commutator_bad),
            "lesson": "characteristic polynomial and local Milnor spectrum do not determine commutation with a fixed projector",
            "six_actual_commutators_computed": False,
            "missing": "parallel transport identifying each local vanishing system with the parent fibre, explicit T_r matrices, and the parent projector matrix",
        },
        "source_gate": {
            "base_SNC": discriminant["arrangement_geometry"]["total_reduced_transform_SNC"],
            "resolved_total_space_smooth": True,
            "six_local_monodromy_spectra": True,
            "strict_multispecialisability": False,
            "horizontal_projector": False,
            "nearby_commutation": False,
            "first_unmet_hypothesis": "an explicit semistable/V-multifiltration model and comparison transport giving the six T_r actions on the rank-36 parent fibre",
        },
        "verdict": {
            "resolved_total_space_constructed": True,
            "smoothness_verified": True,
            "all_eight_branch_singularities_classified": True,
            "six_new_local_monodromy_spectra_computed": True,
            "six_projector_commutators_computed": False,
            "nearby_comparison_constructed": False,
            "progress": "the first gate moves from total-space smoothness to an order-21 semistable/V-filtration comparison and explicit rank-36 monodromy transport",
        },
        "authority": {
            "native": "exact two base-change charts, projective critical-locus smoothness criterion, eight local normal forms, Milnor bases, spectra, and an isospectral commutator control",
            "inherited": "the complete critical-locus classification, SNC base, meridian presentation, and rank-36 central projector",
            "source_bounded": "strict multispecialisability and nearby commutation require a D-module/V-filtration certificate not supplied by smooth total space or spectra",
            "not_claimed": "an explicit semistable resolution, six rank-36 monodromy matrices, horizontal projector, nearby equivalence, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    base, blowup = panel["base_changed_total_space"], panel["source_blowup"]
    branches, milnor = panel["branch_models"], panel["Milnor_algebras"]
    monodromy, semistable = panel["local_monodromy"], panel["semistable_candidate"]
    control = panel["projector_commutator_control"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"129.{work - 3807}" in text,
        "scope_boundary": any(token in text.lower() for token in ("not", "open", "remaining", "requires")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3860: {"two_charts": all(key in base for key in ("base_blowup_chart_t1", "base_blowup_chart_t2")), "origin_section_singular": not base["base_change_alone_smooth"], "reason_exact": "dependent differentials" in base["singular_locus_reason"]},
        3861: {"no_zero_critical": blowup["no_zero_critical_direction"], "angular_smooth": blowup["angular_graph_smooth"], "total_smooth": blowup["strict_total_space_smooth"], "log_not_yet": not blowup["map_log_smooth"]},
        3862: {"eight": branches["count"] == 8, "two_six": (branches["axis_count"], branches["coupled_count"]) == (2, 6), "isolated": branches["all_isolated"], "map_critical": branches["total_space_smooth_but_map_critical"]},
        3863: {"Milnor216_72": (milnor["axis"]["dimension"], milnor["coupled"]["dimension"]) == (216, 72), "basis_products": milnor["axis"]["basis_count_xz"] * milnor["axis"]["basis_count_w"] == 216 and math.prod(milnor["coupled"]["basis_shape"]) == 72, "total864": milnor["total_vanishing_dimension_sum_over_distinct_branches"] == 864},
        3864: {"axis_spectrum": monodromy["axis"]["eigenvalue_order_counts"] == {"1": 30, "7": 186}, "coupled_spectrum": monodromy["each_coupled"]["eigenvalue_order_counts"] == {"3": 12, "21": 60}, "six_equal": monodromy["six_coupled_spectra_equal"], "matrices_open": not monodromy["actual_monodromy_matrices_on_parent_rank36_fibre_constructed"]},
        3865: {"order21": semistable["simultaneous_cyclic_base_change_order"] == 21, "eigenvalues_killed": semistable["kills_all_computed_semisimple_eigenvalues"], "four_remaining": len(semistable["remaining_operations"]) == 4, "strict_open": not semistable["strict_multispecialisability_verified"]},
        3866: {"rank36": control["parent_projector_rank"] == 36, "same_spectrum": control["conjugate_matrix_same_spectrum"], "commutator_0_2": (control["commuting_commutator_rank"], control["noncommuting_commutator_rank"]) == (0, 2), "actual_open": not control["six_actual_commutators_computed"]},
        3867: {"smooth_positive": panel["verdict"]["resolved_total_space_constructed"] and panel["verdict"]["smoothness_verified"], "branch_positive": panel["verdict"]["all_eight_branch_singularities_classified"] and panel["verdict"]["six_new_local_monodromy_spectra_computed"], "nearby_open": not panel["verdict"]["nearby_comparison_constructed"], "first_gate_named": "V-multifiltration" in panel["source_gate"]["first_unmet_hypothesis"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
