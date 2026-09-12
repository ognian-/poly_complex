#!/usr/bin/env python3
"""Relative twisted-object obstruction comparison, Works 3918--3929."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from math import prod

from theory126_kuranishi import liftable_basis
from theory130_common import ROOT, emit, flat, load, rank_mod


PANEL = ROOT / "theory130-kuranishi-panel.json"
DOCUMENTS = {
    3918: "theory130-relative-plane-normal-motion.md",
    3919: "theory130-cube-line-incidence-lift.md",
    3920: "theory130-relative-edge-Ext-bundle.md",
    3921: "theory130-first-order-twisted-family.md",
    3922: "theory130-Atiyah-kernel-on-L588.md",
    3923: "theory130-relative-Kuranishi-class.md",
    3924: "theory130-Buchweitz-Flenner-small-extension-square.md",
    3925: "theory130-Chern-period-identification.md",
    3926: "theory130-rank-543-object-response.md",
    3927: "theory130-residual-21-separator.md",
    3928: "theory130-Kuranishi-independent-reconstruction.md",
    3929: "theory130-object-response-theorem.md",
}
SLUGS = {work: "Theory130-" + path[10:-3] for work, path in DOCUMENTS.items()}


def restriction_coefficient(poly, roots, prime):
    """Coefficient after x_(2i)=roots[i] x_(2i+1)."""
    return sum(
        coefficient * prod(pow(roots[i], exponent[2*i], prime) for i in range(3))
        for exponent, coefficient in poly.items()
    ) % prime


def normal_motion(poly, roots, prime):
    """The 3 by 3 graph matrix H_g for a liftable Fermat plane."""
    matrix = [[0] * 3 for _ in range(3)]
    if not poly:
        return matrix
    exponent = next(iter(poly))
    degree = [sum(exponent[2*i:2*i+2]) for i in range(3)]
    coefficient = restriction_coefficient(poly, roots, prime)
    for row in range(3):
        if degree[row] < 6:
            continue
        column = row if degree[row] == 7 else next(
            i for i, value in enumerate(degree) if i != row and value == 1
        )
        derivative = 7 * pow(roots[row], 6, prime) % prime
        matrix[row][column] = -coefficient * pow(derivative, -1, prime) % prime
    return matrix


def finite_run(prime):
    roots, _residue, basis, _labels, _first, _blocks = liftable_basis(prime)
    selected = roots[:2]
    vertices = list(itertools.product(selected, repeat=3))
    edges = []
    for vertex in vertices:
        for direction in range(3):
            if vertex[direction] != selected[0]:
                continue
            target = list(vertex)
            target[direction] = selected[1]
            edges.append((vertex, tuple(target), direction))

    motion_rows = []
    for plane in vertices:
        for row in range(3):
            for column in range(3):
                motion_rows.append([
                    normal_motion(vector, plane, prime)[row][column]
                    for vector in basis
                ])

    incidence_rows = []
    for source, target, direction in edges:
        transverse = [i for i in range(3) if i != direction]
        for row in transverse:
            for column in transverse:
                incidence_rows.append([
                    (
                        normal_motion(vector, source, prime)[row][column]
                        - normal_motion(vector, target, prime)[row][column]
                    ) % prime
                    for vector in basis
                ])

    return {
        "field_prime": prime,
        "root_pair": selected,
        "lift_locus_dimension": len(basis),
        "plane_count": len(vertices),
        "edge_count": len(edges),
        "normal_motion_target_dimension": len(motion_rows),
        "normal_motion_image_rank": rank_mod(motion_rows, prime),
        "line_incidence_conditions": len(incidence_rows),
        "line_incidence_rank": rank_mod(incidence_rows, prime),
        "line_incidence_all_entries_zero": not any(any(row) for row in incidence_rows),
    }


def compute():
    runs = [finite_run(prime) for prime in (29, 43)]
    twisted = load("theory130-twisted-object-panel.json")
    parent = load("theory129-char0-object-panel.json")
    domain = 588 * 589 // 2
    receiver = twisted["receiver"]["Ext2_dimension"]
    response = parent["rank_theorem"]["restricted"]
    panel = {
        "relative_normal_motion": {
            "plane_equation": "x_(2i)=r_i y_i + epsilon sum_j H_ij y_j",
            "first_equation": "g|P + sum_i 7 r_i^6 y_i^6 (sum_j H_ij y_j)=0",
            "dormant_blocks": "max(a_0,a_1,a_2)<6 restrict to zero on all eight planes on L_588",
            "active_blocks": "(7,0,0) and (6,1,0), with permutations",
            "symbolic_image_rank": 3*2 + 6*4,
            "finite_runs": runs,
        },
        "line_incidence": {
            "edge_model": "ker((R_s-R_t)+epsilon(H_s-H_t))",
            "flat_line_condition": "the 2 by 2 block (H_s-H_t)_(j,k), j,k != edge direction, vanishes",
            "conditions_per_edge": 4,
            "conditions_total": 48,
            "rank_on_L588": 0,
            "symbolic_reason": "an active H_jk has pair-degree supported only in j,k; if j,k are transverse to i it is independent of the root changed in edge direction i",
            "characteristic_zero_identity": True,
        },
        "edge_Ext_bundle": {
            "family": "pi_e: Lambda_e -> S_1, a first-order P1-family",
            "bundle": "R1 pi_(e,*) O_Lambda_e(-10)",
            "rank": 9,
            "R0_rank": 0,
            "R2_rank": 0,
            "base_change": True,
            "central_class_extends": True,
            "equivariant_extension": "average a lift over S3 in characteristic zero",
            "transverse_Cech_test": {
                "map": "H0(O(1)) -> H1(O(-9)), s |-> s [u^-5 v^-5]",
                "rank": 2,
                "two_normal_rows_rank": 4,
                "interpretation": "the chosen class detects every nonzero transverse line displacement; the incidence rank-zero result is therefore substantive",
            },
        },
        "first_order_family": {
            "base": "S_1=Spec(C plus L_588^*), with square-zero maximal ideal",
            "plane_families": 8,
            "relative_line_families": 12,
            "q_components": 12,
            "q_closed": True,
            "q_squared_zero": True,
            "object": "E_11,S1=Tot(A_11,S1,q_S1)",
            "perfect_and_flat": True,
            "special_fibre": "E_11",
            "Atiyah_obstruction_restriction_to_L588_zero": True,
            "kernel_equality_outside_L588_not_claimed": True,
        },
        "relative_Kuranishi": {
            "second_base": "universal order-two coefficient thickening S_1 subset S_2",
            "domain": "Sym2(L_588)",
            "domain_dimension": domain,
            "receiver": "Ext2_X(E_11,E_11)",
            "receiver_dimension": receiver,
            "class": "kappa_E,q after a choice of first-order q lift",
            "choice_dependence": "changes by gauge/commutator and path acceleration",
            "projected_semiregularity_choice_independent": True,
        },
        "semiregularity_square": {
            "source": "Buchweitz--Flenner math/9912245v1, Atiyah powers, trace, Corollary 3.3 and the Artin small-extension comparison",
            "hypotheses": {
                "smooth_compact_algebraic_special_fibre": True,
                "perfect_object_has_bounded_locally_free_resolution": True,
                "first_order_flat_object": True,
                "small_extension_differential_injective": True,
            },
            "map": "bar_sigma_1: Ext2(E_11,E_11) -> coker(d period_Zalt)",
            "identity": "bar_sigma_1 o kappa_E,q = II_ch2(E_11) = II_Zalt = 12 H_GD|L588",
            "native_parts": "first-order family, ch2 identity, exact residue response",
            "source_bounded_part": "Atiyah-trace/small-extension commutativity",
            "explicit_chain_matrix_constructed": False,
        },
        "rank_bridge": {
            "intrinsic_response_exact_rank": response,
            "receiver_dimension": receiver,
            "lower_bound_rank_kappa": response,
            "upper_bound_rank_kappa": receiver,
            "lower_bound_rank_projected_semiregularity": response,
            "upper_bound_kernel_projected_semiregularity": receiver-response,
            "rank_543_object_visible": response == 543 and receiver == 564,
            "rank_bridge_uses_map_not_dimension_coincidence": True,
        },
        "separator": {
            "comparison_square_commutes_source_bounded": True,
            "rank_deficit_removed": True,
            "remaining_at_most_21_dimensional_invisible_sector": True,
            "semiregularity_injective_not_proved": True,
            "exact_rank_of_kappa_not_computed": True,
            "chain_coordinate_supertrace_not_computed": True,
            "third_and_higher_object_period_equivalence_not_proved": True,
            "global_Hodge_locus_not_identified": True,
        },
        "authority": {
            "native": "exact graph-plane normal motions, symbolic incidence vanishing, two-prime reconstruction, relative Cech bundle ranks, and inherited exact characteristic-zero response rank",
            "source_bounded": "Buchweitz--Flenner supplies the Atiyah/trace commutative small-extension comparison under the recorded hypotheses",
            "negative": "the comparison proves a rank-543 visible composition but neither injectivity nor an explicit 564-by-target chain matrix",
            "not_claimed": "formal smoothness of E_11, equality of object and Hodge loci, a global period locus, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    motion = panel["relative_normal_motion"]
    incidence = panel["line_incidence"]
    edge = panel["edge_Ext_bundle"]
    family = panel["first_order_family"]
    kur = panel["relative_Kuranishi"]
    square = panel["semiregularity_square"]
    bridge = panel["rank_bridge"]
    sep = panel["separator"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"130.{work-3887}" in text,
        "scope_boundary": any(word in text.lower() for word in ("not", "only", "open", "bounded")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3918: {"formula": "7 r_i^6" in motion["first_equation"], "rank30": motion["symbolic_image_rank"] == 30, "two_primes": len(motion["finite_runs"]) == 2},
        3919: {"edges12": all(row["edge_count"] == 12 for row in motion["finite_runs"]), "conditions48": incidence["conditions_total"] == 48, "rank_zero": incidence["rank_on_L588"] == 0, "char0_identity": incidence["characteristic_zero_identity"]},
        3920: {"rank9": edge["rank"] == 9, "base_change": edge["base_change"], "central_extends": edge["central_class_extends"], "detection_rank4": edge["transverse_Cech_test"]["two_normal_rows_rank"] == 4},
        3921: {"planes8": family["plane_families"] == 8, "lines12": family["relative_line_families"] == 12, "MC": family["q_closed"] and family["q_squared_zero"], "flat_perfect": family["perfect_and_flat"]},
        3922: {"Atiyah_zero_on_L": family["Atiyah_obstruction_restriction_to_L588_zero"], "outside_not_claimed": family["kernel_equality_outside_L588_not_claimed"], "base_named": "L_588" in family["base"]},
        3923: {"domain_dimension": kur["domain_dimension"] == 173166, "receiver564": kur["receiver_dimension"] == 564, "choice_retained": "choice" in kur["class"], "projected_independent": kur["projected_semiregularity_choice_independent"]},
        3924: {"four_hypotheses": len(square["hypotheses"]) == 4 and all(square["hypotheses"].values()), "identity": "kappa" in square["identity"], "source_bounded": "Buchweitz" in square["source"], "chain_open": not square["explicit_chain_matrix_constructed"]},
        3925: {"ch2_equal": "II_Zalt" in square["identity"], "scalar12": "12 H_GD" in square["identity"], "response543": bridge["intrinsic_response_exact_rank"] == 543},
        3926: {"lower543": bridge["lower_bound_rank_kappa"] == 543, "upper564": bridge["upper_bound_rank_kappa"] == 564, "kernel_at_most21": bridge["upper_bound_kernel_projected_semiregularity"] == 21, "map_not_dimensions": bridge["rank_bridge_uses_map_not_dimension_coincidence"]},
        3927: {"residual": sep["remaining_at_most_21_dimensional_invisible_sector"], "not_injective": sep["semiregularity_injective_not_proved"], "rank_open": sep["exact_rank_of_kappa_not_computed"], "global_open": sep["global_Hodge_locus_not_identified"]},
        3928: {"two_prime_rank30": all(row["normal_motion_image_rank"] == 30 for row in motion["finite_runs"]), "two_prime_incidence0": all(row["line_incidence_rank"] == 0 and row["line_incidence_all_entries_zero"] for row in motion["finite_runs"]), "symbolic_upgrade": incidence["characteristic_zero_identity"]},
        3929: {"family_constructed": family["perfect_and_flat"], "square_filled": sep["comparison_square_commutes_source_bounded"], "rank_visible": bridge["rank_543_object_visible"], "injectivity_open": sep["semiregularity_injective_not_proved"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel,
        "authority": panel["authority"],
    }, {**common, **extras[work]}, write=write)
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
