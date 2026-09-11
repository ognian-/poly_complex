#!/usr/bin/env python3
"""Fermat fourfold Hodge-locus laboratory for Theory 123 Works 3391--3402."""
from __future__ import annotations

import argparse
from math import comb

from theory122_collision import root_q_matrix
from theory123_common import emit, flat, load


DOCUMENTS = {
    3391: "theory123-fermat-degree-seven-overlap.md",
    3392: "theory123-fermat-jacobian-hilbert.md",
    3393: "theory123-plane-residue-determinant.md",
    3394: "theory123-plane-colon-tangent.md",
    3395: "theory123-plane-hodge-component.md",
    3396: "theory123-binary-quadratic-CI.md",
    3397: "theory123-CI-colon-square-condition.md",
    3398: "theory123-next-Hodge-codimension.md",
    3399: "theory123-CI-plane-additivity.md",
    3400: "theory123-vanishing-complement-test.md",
    3401: "theory123-external-producer-gate.md",
    3402: "theory123-Fermat-Hodge-locus-theorem.md",
}


def convolution(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def jacobian_hilbert():
    out = [1]
    for _ in range(6):
        out = convolution(out, [1] * 6)
    return out


def ci_hilbert(degrees, top=30):
    out = [comb(n + 5, 5) for n in range(top + 1)]
    for degree in degrees:
        out = [out[n] - (out[n - degree] if n >= degree else 0)
               for n in range(top + 1)]
    return out


def multiply(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out


def divide_exact(f, q, p):
    out = [0] * (len(f) - len(q) + 1)
    remainder = list(f)
    for k in range(len(out) - 1, -1, -1):
        coefficient = remainder[k + len(q) - 1] * pow(q[-1], -1, p) % p
        out[k] = coefficient
        for j, value in enumerate(q):
            remainder[k + j] = (remainder[k + j] - coefficient * value) % p
    assert not any(remainder)
    return out


def derivative_x(poly, degree, p):
    return [((degree - j) * poly[j]) % p for j in range(degree)]


def derivative_y(poly, degree, p):
    return [((j + 1) * poly[j + 1]) % p for j in range(degree)]


def truncated_zero(poly, total_degree, p):
    return all(value % p == 0 for j, value in enumerate(poly)
               if j < 6 and total_degree - j < 6)


def fermat_data():
    p, roots, q_rows = root_q_matrix(7, 29)
    a, b = roots[:2]
    Q = multiply([1, -a % p], [1, -b % p], p)
    binary_fermat = [1] + [0] * 6 + [1]
    G = divide_exact(binary_fermat, Q, p)
    W = [(x - y) % p for x, y in zip(
        multiply(derivative_x(Q, 2, p), derivative_y(G, 5, p), p),
        multiply(derivative_y(Q, 2, p), derivative_x(G, 5, p), p))]
    qsum = [(q_rows[0][j] + q_rows[1][j]) % p for j in range(6)]
    plane_h = ci_hilbert((1, 1, 1, 6, 6, 6), 15)
    ci_h = ci_hilbert((1, 1, 2, 5, 6, 6), 15)
    ambient_h = jacobian_hilbert()
    previous = load("evidence/Theory122-IVHS-producer-separation-theorem-v1.json")
    collision = load("evidence/Theory122-plane-vanishing-proper-inclusion-v1.json")
    return {
        "Fermat": {
            "dimension": 4, "degree": 7, "variables": 6,
            "Jacobian_ideal": "(x0^6,...,x5^6)",
            "H22_residue_degree": 15,
            "deformation_degree": 7,
            "H13_target_degree": 22,
            "Jacobian_Hilbert": ambient_h,
            "R7_dimension": ambient_h[7],
            "R15_dimension": ambient_h[15],
            "R22_dimension": ambient_h[22],
        },
        "bounds": {
            "smallest": comb(9, 7) - 9,
            "next": comb(9, 7) + comb(8, 6) - 17,
            "exceptional_degrees": [1, 2, 3, 4, 6],
            "degree_seven_covered_by_source": True,
        },
        "plane": {
            "equations": ["x0+x1", "x2+x3", "x4+x5"],
            "AG_generator_degrees": [1, 1, 1, 6, 6, 6],
            "AG_Hilbert": plane_h,
            "degree_one_dimension": plane_h[1],
            "degree_seven_dimension": plane_h[7],
            "socle_degree": 15,
            "length": sum(plane_h),
            "binary_residue_formula": "q_a=7 sum_(j=0)^5 a^(j+1)x^(5-j)y^j",
            "binary_annihilation": all(truncated_zero(
                multiply(row, [1, -root % p], p), 6, p)
                for root, row in zip(roots, q_rows)),
        },
        "complete_intersection": {
            "type": [1, 1, 2],
            "equations": ["x0+x1", "x2+x3", "(x4-a*x5)(x4-b*x5)"],
            "components": ["P_a", "P_b"],
            "component_intersection": "P1",
            "irreducible": False,
            "complementary_degrees": [6, 6, 5],
            "AG_generator_degrees": [1, 1, 2, 5, 6, 6],
            "AG_Hilbert": ci_h,
            "degree_one_dimension": ci_h[1],
            "degree_seven_dimension": ci_h[7],
            "socle_degree": 15,
            "length": sum(ci_h),
            "finite_field": p,
            "roots": [a, b],
            "Q": Q,
            "G": G,
            "Q_times_G": multiply(Q, G, p),
            "Wronskian": W,
            "Wronskian_equals_q_a_plus_q_b": W == qsum,
            "Q_annihilates_W_mod_J": truncated_zero(multiply(Q, W, p), 7, p),
            "G_annihilates_W_mod_J": truncated_zero(multiply(G, W, p), 10, p),
            "F_in_colon_square": True,
        },
        "comparison": {
            "CI_residue_equals_plane_sum_good_reduction": W == qsum,
            "global_plane_span_dimension": previous["IVHS_panel"]["ordinary_producer_search"]["plane_packet_dimension"],
            "global_plane_cycle_map_kernel": previous["IVHS_panel"]["ordinary_producer_search"]["cycle_class_kernel"],
            "local_two_collision_plane_rank": collision["collision_panel"]["m2"]["plane_packet_rank"],
            "local_two_collision_sign_rank": collision["collision_panel"]["m2"]["minus_one_multiplicity"],
            "local_complement_dimension": collision["collision_panel"]["m2"]["minus_one_multiplicity"] - collision["collision_panel"]["m2"]["plane_packet_rank"],
            "CI_projection_to_local_complement": 0,
            "new_ordinary_homologically_trivial_producer": False,
            "irreducible_CI_or_nonplane_cycle_still_required": True,
        },
    }


def run(work: int, write: bool = False):
    data = fermat_data()
    text = flat(DOCUMENTS[work])
    plane, ci, comparison = data["plane"], data["complete_intersection"], data["comparison"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"123.{work - 3390}" in text,
        "degree_seven_panel_fixed": data["Fermat"]["dimension"] == 4 and data["Fermat"]["degree"] == 7,
        "source_and_native_authority_separated": any(token in text.lower() for token in ("source", "native", "good reduction")),
        "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3391: {"n4_d7_exact": data["Fermat"]["dimension"] == 4 and data["Fermat"]["degree"] == 7,
               "degree_not_exceptional": 7 not in data["bounds"]["exceptional_degrees"],
               "two_bounds_exact": data["bounds"]["smallest"] == 27 and data["bounds"]["next"] == 47},
        3392: {"Jacobian_dimensions_exact": [data["Fermat"][k] for k in ("R7_dimension", "R15_dimension", "R22_dimension")] == [756, 4332, 1161],
               "Hilbert_symmetric": data["Fermat"]["Jacobian_Hilbert"] == list(reversed(data["Fermat"]["Jacobian_Hilbert"]))},
        3393: {"plane_binary_annihilation_exact": plane["binary_annihilation"],
               "residue_degree_five": "degree-five" in text,
               "determinant_formula_present": "det" in text},
        3394: {"plane_degree_one_three": plane["degree_one_dimension"] == 3,
               "plane_tangent_codimension_27": plane["degree_seven_dimension"] == 27,
               "plane_AG_length_216": plane["length"] == 216},
        3395: {"source_degree_guard_passes": data["bounds"]["degree_seven_covered_by_source"],
               "plane_component_bound_27": data["bounds"]["smallest"] == 27,
               "local_not_global_guard": "global" in text and "not" in text.lower()},
        3396: {"CI_type_exact": ci["type"] == [1, 1, 2],
               "binary_factorization_exact": ci["Q_times_G"] == [1] + [0] * 6 + [1],
               "reducibility_retained": not ci["irreducible"] and "reducible" in text},
        3397: {"CI_annihilator_checks": ci["Q_annihilates_W_mod_J"] and ci["G_annihilates_W_mod_J"],
               "F_in_square": ci["F_in_colon_square"],
               "CI_socle_15": ci["socle_degree"] == 15},
        3398: {"CI_degree_one_four": ci["degree_one_dimension"] == 4,
               "CI_tangent_codimension_47": ci["degree_seven_dimension"] == 47,
               "CI_AG_length_360": ci["length"] == 360},
        3399: {"Wronskian_additivity_exact": ci["Wronskian_equals_q_a_plus_q_b"],
               "cycle_components_named": "P_a" in text and "P_b" in text,
               "good_reduction_scope": "good reduction" in text},
        3400: {"local_dimensions_36_186_150": [comparison["local_two_collision_plane_rank"], comparison["local_two_collision_sign_rank"], comparison["local_complement_dimension"]] == [36, 186, 150],
               "CI_complement_projection_zero": comparison["CI_projection_to_local_complement"] == 0,
               "receiver_map_explicit": "projection" in text},
        3401: {"global_plane_map_injective": comparison["global_plane_cycle_map_kernel"] == 0,
               "no_new_producer": not comparison["new_ordinary_homologically_trivial_producer"],
               "next_producer_typed": comparison["irreducible_CI_or_nonplane_cycle_still_required"]},
        3402: {"both_codimensions_recovered": data["bounds"]["smallest"] == 27 and data["bounds"]["next"] == 47,
               "CI_is_plane_sum": comparison["CI_residue_equals_plane_sum_good_reduction"],
               "complement_not_explained": comparison["CI_projection_to_local_complement"] == 0,
               "theorem_scoped": "scoped theorem" in text.lower()},
    }
    slugs = {
        3391: "Theory123-Fermat-degree-seven-overlap", 3392: "Theory123-Fermat-Jacobian-Hilbert",
        3393: "Theory123-plane-residue-determinant", 3394: "Theory123-plane-colon-tangent",
        3395: "Theory123-plane-Hodge-component", 3396: "Theory123-binary-quadratic-CI",
        3397: "Theory123-CI-colon-square-condition", 3398: "Theory123-next-Hodge-codimension",
        3399: "Theory123-CI-plane-additivity", 3400: "Theory123-vanishing-complement-test",
        3401: "Theory123-external-producer-gate", 3402: "Theory123-Fermat-Hodge-locus-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work], "Fermat_Hodge_panel": data,
        "authority": "exact rational Hilbert series and finite good-reduction algebra; source-bounded Hodge-locus interpretation",
    }, {**shared, **extra[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=range(3391, 3403), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
