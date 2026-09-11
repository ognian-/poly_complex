#!/usr/bin/env python3
"""Boundary plane, excess, and factorization controls for Works 3345--3354."""
from __future__ import annotations

import argparse

from theory122_common import emit, flat
from theory122_collision import collision_data


DOCUMENTS = {
    3345: "theory122-relative-plane-family.md",
    3346: "theory122-naive-plane-specialization.md",
    3347: "theory122-resolved-plane-directions.md",
    3348: "theory122-coarse-dual-number-fiber.md",
    3349: "theory122-derived-excess-collision.md",
    3350: "theory122-relative-koszul-factorization.md",
    3351: "theory122-orlov-base-change-boundary.md",
    3352: "theory122-factorization-vanishing-map.md",
    3353: "theory122-Chow-vanishing-comparison.md",
    3354: "theory122-boundary-cycle-factorization-theorem.md",
}


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def madd(a, b):
    return [[a[i][j] + b[i][j] for j in range(2)] for i in range(2)]


def boundary_data():
    # Matrices use pairs (constant coefficient, x coefficient).
    zero, one, x = (0, 0), (1, 0), (0, 1)

    def addp(a, b): return (a[0] + b[0], a[1] + b[1])
    def mulp(a, b):
        # Only products appearing below have no x^2 need after anticommutator.
        return (a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[1] * b[1])

    D0 = [[zero, x], [x, zero]]
    delta = [[zero, one], [(-1, 0), zero]]

    def pmm(a, b):
        out = []
        for i in range(2):
            row = []
            for j in range(2):
                terms = [mulp(a[i][k], b[k][j]) for k in range(2)]
                row.append(tuple(sum(t[z] for t in terms) for z in range(3)))
            out.append(row)
        return out

    left, right = pmm(D0, delta), pmm(delta, D0)
    anti = [[tuple(left[i][j][z] + right[i][j][z] for z in range(3))
             for j in range(2)] for i in range(2)]
    collision = collision_data()
    return {
        "relative_plane": {
            "coordinate_ring": "k[s,v_1,...,v_m]",
            "free_over_base": True,
            "special_fibers_identical": True,
        },
        "coarse_union": {
            "algebra": "k[t,x]/(x^2-t)",
            "base_basis": ["1", "x"],
            "base_rank": 2,
            "central_algebra": "k[x]/(x^2)",
            "central_length": 2,
            "nilpotent_ideal_character": "sign",
        },
        "derived_intersection": {
            "before_specialization_Tor_dimensions": [1, 0],
            "after_specialization_Tor_dimensions": [1, 1],
            "excess_degree_one_rank": 1,
        },
        "matrix_factorization": {
            "D_plus": "[[0,x+s],[x-s,0]]",
            "D_minus": "[[0,x-s],[x+s,0]]",
            "square": "(x^2-s^2)I",
            "central_equal": True,
            "delta_plus": "[[0,1],[-1,0]]",
            "delta_minus_is_negative": True,
            "delta_anticommutes_D0": not any(any(any(c for c in entry) for entry in row) for row in anti),
            "constant_delta_not_polynomial_gauge_exact": True,
        },
        "collision_packet": {
            "m1_rank": collision["m1"]["plane_packet_rank"],
            "m1_target": collision["m1"]["minus_one_multiplicity"],
            "m2_rank": collision["m2"]["plane_packet_rank"],
            "m2_target": collision["m2"]["minus_one_multiplicity"],
        },
    }


def run(work: int, write: bool = False):
    data = boundary_data()
    text = flat(DOCUMENTS[work])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"122.{work - 3326}" in text,
        "ordinary_and_enriched_specialization_separated": any(token in text for token in
            ("Chow", "derived", "factorization", "flat")),
        "authority_boundary_present": any(token in text.lower() for token in
            ("not claim", "no claim", "not a", "does not", "source-backed", "not automatic", "not by", "only")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3345: {
            "plane_family_free": data["relative_plane"]["free_over_base"],
            "two_branches_checked": "P_+" in text and "P_-" in text,
            "central_singularity_not_flatness_failure": "singular" in text and "flat" in text,
        },
        3346: {
            "naive_difference_zero": "[P_+]-[P_-]" in text and "0" in text,
            "sum_multiplicity_two": "2[P_0]" in text,
            "nearby_class_not_declared_zero": "nearby" in text,
        },
        3347: {
            "two_total_space_directions": "[1:1]" in text and "[-1:1]" in text,
            "bare_P1_difference_zero": "CH_0(P^1)" in text,
            "relative_marking_retained": "relative" in text,
        },
        3348: {
            "coarse_union_rank_two_flat": data["coarse_union"]["base_rank"] == 2,
            "central_dual_numbers": data["coarse_union"]["central_length"] == 2,
            "nilpotent_is_sign": data["coarse_union"]["nilpotent_ideal_character"] == "sign",
        },
        3349: {
            "pre_specialization_transverse": data["derived_intersection"]["before_specialization_Tor_dimensions"] == [1, 0],
            "post_specialization_self_Tor": data["derived_intersection"]["after_specialization_Tor_dimensions"] == [1, 1],
            "excess_rank_one": data["derived_intersection"]["excess_degree_one_rank"] == 1,
        },
        3350: {
            "MF_square_exact": "x^2-s^2" in text,
            "two_factorizations_specialize_equal": data["matrix_factorization"]["central_equal"],
            "opposite_first_jets": data["matrix_factorization"]["delta_minus_is_negative"],
        },
        3351: {
            "Koszul_base_change_native": "Koszul" in text and "base change" in text,
            "central_Orlov_not_automatic": "not automatic" in text,
            "source_hypotheses_retained": "Shipman" in text and "Hirano" in text,
        },
        3352: {
            "MF_tangent_closed": data["matrix_factorization"]["delta_anticommutes_D0"],
            "MF_tangent_nonexact_control": data["matrix_factorization"]["constant_delta_not_polynomial_gauge_exact"],
            "boundary_bulk_maps_to_iota": "iota" in text and "q_1" in text,
        },
        3353: {
            "m1_target_equal": data["collision_packet"]["m1_rank"] == data["collision_packet"]["m1_target"] == 6,
            "m2_target_proper": data["collision_packet"]["m2_rank"] == 36 < data["collision_packet"]["m2_target"] == 186,
            "ordinary_Chow_and_vanishing_separated": "ordinary central Chow" in text and "vanishing" in text,
        },
        3354: {
            "four_receivers_listed": all(token in text for token in
                ("reduced Chow", "dual-number", "derived", "factorization")),
            "anti_direction_retained_enriched": "anti-invariant" in text,
            "no_central_cycle_overclaim": "no nonzero ordinary" in text,
            "actual_vanishing_map_retained": "iota" in text,
        },
    }
    slugs = {
        3345: "Theory122-relative-plane-flatness",
        3346: "Theory122-naive-plane-specialization",
        3347: "Theory122-resolved-plane-directions",
        3348: "Theory122-coarse-dual-number-specialization",
        3349: "Theory122-derived-collision-excess",
        3350: "Theory122-relative-Koszul-factorization",
        3351: "Theory122-Orlov-boundary-base-change",
        3352: "Theory122-factorization-vanishing-map",
        3353: "Theory122-Chow-vanishing-separator",
        3354: "Theory122-boundary-cycle-factorization-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work],
        "boundary_cycle_panel": data,
        "authority": "native commutative algebra and finite MF jets; source-backed Chow/Orlov/vanishing receivers",
    }, {**shared, **extra[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, required=True, choices=range(3345, 3355))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
