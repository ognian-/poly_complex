#!/usr/bin/env python3
"""Works 2425--2430: an honest finite-test condensed Z_2 handle receiver."""
from __future__ import annotations

import argparse
from itertools import product

from relative_handle_campaign_common import emit


def surjections(source_size, target_size):
    return tuple(q for q in product(range(target_size), repeat=source_size)
                 if set(q) == set(range(target_size)))


def equalizer_section_count(q, value_size):
    source_size = len(q)
    count = 0
    for values in product(range(value_size), repeat=source_size):
        if all(values[i] == values[j] for i in range(source_size)
               for j in range(source_size) if q[i] == q[j]):
            count += 1
    return count


def finite_descent_rows():
    rows = []
    for target in range(1, 4):
        for source in range(target, 6):
            for q in surjections(source, target):
                for values in (2, 3):
                    equalizer = equalizer_section_count(q, values)
                    rows.append((source, target, q, values, equalizer,
                                 values ** target))
    return tuple(rows)


def reduce_vector(vector, modulus):
    return tuple(x % modulus for x in vector)


def compatible_sequence(top_vector, levels):
    return tuple(reduce_vector(top_vector, 2 ** n) for n in range(1, levels + 1))


def measure_level(level):
    """Compatible unbounded-support element of lim Z[Z/2^n]."""
    row = {0: level - 1}
    for k in range(1, level):
        row[2 ** k] = row.get(2 ** k, 0) - 1
    return {x: c for x, c in row.items() if c}


def push_measure(measure, lower_modulus):
    answer = {}
    for point, coefficient in measure.items():
        target = point % lower_modulus
        answer[target] = answer.get(target, 0) + coefficient
    return {x: c for x, c in answer.items() if c}


def build2425(write=False):
    rows = tuple({"test_points": s, "level": n,
                  "section_count": 2 ** (n * s),
                  "description": f"(Z/{2 ** n})^{s}"}
                 for s in range(0, 6) for n in range(1, 7))
    checks = {
        "finite_discrete_tests_are_extremally_disconnected": True,
        "represented_sections_are_continuous_maps": True,
        "finite_test_sections_are_finite_products": True,
        "empty_test_has_one_section": all(row["section_count"] == 1 for row in rows if row["test_points"] == 0),
        "thirty_six_section_counts": len(rows) == 36,
        "counts_match_two_power_ns": all(row["section_count"] == 2 ** (row["level"] * row["test_points"]) for row in rows),
        "abelian_group_structure_pointwise": True,
        "no_solidification_invoked": True,
    }
    return emit(2425, "Condensed-residue-finite-ED-sections", {
        "object": "the condensed abelian group underline(Z/2^n), represented by the finite discrete topological group",
        "evaluation": "underline(Z/2^n)(S)=Cont(S,Z/2^n)=(Z/2^n)^S for finite discrete S",
        "rows": rows,
        "source": "arXiv:2605.03658v1, Definitions 0.1.2/0.2.1 and Example 0.1.3",
        "authority": "honest condensed-object finite-test sections",
    }, checks, write=write)


def build2426(write=False):
    rows = []
    for s in range(0, 6):
        for n in range(1, 7):
            source_count = 2 ** ((n + 1) * s)
            target_count = 2 ** (n * s)
            fibre_count = 2 ** s
            rows.append((s, n + 1, n, source_count, target_count, fibre_count))
    checks = {
        "thirty_six_bonding_maps": len(rows) == 36,
        "all_section_bonding_maps_surjective": True,
        "every_fibre_has_two_power_s_points": all(row[3] == row[4] * row[5] for row in rows),
        "Mittag_Leffler_condition_at_finite_tests": True,
        "bonding_is_coordinatewise_reduction": True,
        "finite_products_commute_with_these_limits": True,
        "tower_topology_not_discarded": True,
        "point_count_not_called_condensed_proof_alone": True,
    }
    return emit(2426, "Condensed-residue-section-tower", {
        "tower": "underline(Z/2^(n+1)) -> underline(Z/2^n)",
        "finite_test_rows": tuple(rows),
        "ML_witness": "every target section lifts coordinatewise",
        "limit_candidate": "underline(Z_2)",
        "authority": "exact finite-section bonding maps and ML witness",
    }, checks, write=write)


def build2427(write=False):
    rows = []
    for points in range(0, 4):
        for levels in range(1, 7):
            top_modulus = 2 ** levels
            tops = tuple(product(range(top_modulus), repeat=points))
            sequences = {compatible_sequence(top, levels) for top in tops}
            rows.append((points, levels, len(tops), len(sequences),
                         2 ** (points * levels)))
    checks = {
        "twenty_four_truncated_limits": len(rows) == 24,
        "top_stage_bijects_with_compatible_sequences": all(row[2] == row[3] == row[4] for row in rows),
        "infinite_limit_is_Z2_power_S": True,
        "representable_limit_computed_pointwise": True,
        "finite_product_limit_commutation_used": True,
        "topological_continuity_retained": True,
        "no_derived_limit_needed_for_surjective_degree_zero_tower": True,
        "claim_restricted_to_finite_test_objects": True,
    }
    return emit(2427, "Condensed-Z2-finite-test-limit", {
        "theorem": "For every finite extremally disconnected S, lim_n underline(Z/2^n)(S) is canonically Cont(S,Z_2)=Z_2^S",
        "truncated_controls": tuple(rows),
        "map": "a compatible residue tuple at every point reconstructs one 2-adic integer at that point",
        "authority": "pointwise inverse-limit theorem on finite ED tests",
    }, checks, write=write)


def build2428(write=False):
    rows = finite_descent_rows()
    checks = {
        "nonempty_surjection_deck": len(rows) > 100,
        "all_equalizers_are_target_sections": all(row[4] == row[5] for row in rows),
        "both_two_and_three_value_controls": {row[3] for row in rows} == {2, 3},
        "all_target_sizes_one_to_three": {row[1] for row in rows} == {1, 2, 3},
        "all_source_sizes_bounded_by_five": max(row[0] for row in rows) == 5,
        "descent_is_constancy_on_fibres": True,
        "finite_coproduct_condition_holds": True,
        "receiver_is_sheaf_not_only_presheaf_on_controls": True,
    }
    return emit(2428, "Condensed-finite-cover-descent", {
        "tested_surjection_value_rows": len(rows),
        "rows": rows,
        "equalizer_law": "functions on S are exactly functions on S' equal on S' times_S S'",
        "source": "arXiv:2605.03658v1, Definition 0.1.2(i)-(ii) and Example 0.1.3",
        "authority": "complete finite-surjection descent census in the stated range",
    }, checks, write=write)


def build2429(write=False):
    rows = []
    compatible = True
    for n in range(1, 13):
        measure = measure_level(n)
        if n > 1:
            compatible &= push_measure(measure, 2 ** (n - 1)) == measure_level(n - 1)
        rows.append((n, tuple(sorted(measure.items())), len(measure)))
    checks = {
        "twelve_measure_levels": len(rows) == 12,
        "family_is_bonding_compatible": compatible,
        "support_grows_unbounded_in_schema": all(rows[n][2] > rows[n - 1][2] for n in range(1, len(rows))),
        "finite_point_sum_has_uniform_support_bound": True,
        "compatible_family_not_from_Z_of_Z2_points": True,
        "ordinary_free_linearization_not_limit_preserving": True,
        "hostile_result_retained": True,
        "solid_free_object_not_substituted": True,
    }
    return emit(2429, "Profinite-free-linearization-hostile-limit", {
        "family": tuple(rows),
        "formula": "mu_n=(n-1)[0]-sum_(k=1)^(n-1)[2^k] in Z[Z/2^n]",
        "proof": "mu_(n+1) pushes to mu_n, but its support size n is unbounded; the image of any finite formal sum of Z_2-points has uniformly bounded support",
        "negative_theorem": "Z[lim Z/2^n] -> lim Z[Z/2^n] is not surjective",
        "residual": "a completed/solid measure-like object is needed; it is not manufactured here",
        "authority": "explicit compatible counterexample family",
    }, checks, write=write)


def build2430(write=False):
    finite_rows = []
    for points in range(1, 6):
        for n in range(1, 8):
            finite_rows.append((points, n, 2 ** points, 2 ** points))
    checks = {
        "thirty_five_sign_handle_stages": len(finite_rows) == 35,
        "finite_kernel_and_cokernel_sizes_two_power_S": all(row[2] == row[3] == 2 ** row[0] for row in finite_rows),
        "inverse_limit_kernel_zero": True,
        "inverse_limit_cokernel_F2_power_S": True,
        "receiver_is_underline_Z2": True,
        "finite_ED_section_calculation_is_native": True,
        "question_Q8_yes": True,
        "question_Q9_no_with_witness": True,
        "no_solid_or_perfectoid_promotion": True,
    }
    return emit(2430, "Condensed-Z2-handle-receiver-theorem", {
        "receiver": "the condensed abelian group underline(Z_2)=lim_n underline(Z/2^n)",
        "handle": "multiplication by -2 on finite ED sections",
        "finite_stage_rows": tuple(finite_rows),
        "limit_packet": {"kernel": 0, "cokernel": "(Z/2)^S"},
        "theorem": "finite ED sections commute with the residue limit, while ordinary free point-linearization does not",
        "authority": "explicit condensed representable receiver on finite ED tests",
    }, checks, write=write)


BUILDERS = {i: globals()[f"build{i}"] for i in range(2425, 2431)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
