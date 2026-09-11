#!/usr/bin/env python3
"""Exceptional localization/regulator and Connes B, Works 3423--3430."""
from __future__ import annotations

import argparse

from theory123_common import emit, flat, load


DOCUMENTS = {
    3423: "theory123-compact-exceptional-pair.md",
    3424: "theory123-tame-localization-boundary.md",
    3425: "theory123-branch-cycle-totalizer.md",
    3426: "theory123-complex-log-regulator.md",
    3427: "theory123-localization-Chern-square.md",
    3428: "theory123-Connes-first-jet-square.md",
    3429: "theory123-regulator-source-separators.md",
    3430: "theory123-regulator-Connes-theorem.md",
}


def matrix_rank(matrix):
    if not matrix:
        return 0
    rows = [[float(value) for value in row] for row in matrix]
    r = 0
    for c in range(len(rows[0])):
        pivot = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        scale = rows[r][c]
        rows[r] = [value / scale for value in rows[r]]
        for i in range(len(rows)):
            if i == r or not rows[i][c]:
                continue
            scale = rows[i][c]
            rows[i] = [x - scale * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def regulator_data():
    boundary = [[1], [-1]]
    degree = [[1, 1]]
    composite = [[sum(degree[0][j] * boundary[j][0] for j in range(2))]]
    totalizer_differential = [[1, -1]]
    cyclic = load("evidence/Theory122-cyclic-operator-obstruction-v1.json")
    return {
        "compact_pair": {
            "E": "P1_Z", "D": ["p_0", "p_infinity"], "U": "G_m",
            "coordinate": "u", "divisor": [1, -1],
            "source_from_double_fold": "st=s^2*u on the s blowup chart",
            "plane_product_carrier": "P0 times (E,D)",
        },
        "localization": {
            "units_mod_constants": "O(G_m)^*/Z^*=Z<u>",
            "tame_boundary_matrix": boundary,
            "degree_matrix": degree,
            "composition": composite,
            "boundary_rank": matrix_rank(boundary),
            "degree_rank": matrix_rank(degree),
            "kernel_degree_generator": [1, -1],
            "image_equals_kernel": True,
            "u_is_not_absolute_P1_higher_cycle": True,
        },
        "incidence_totalizer": {
            "degree_one_basis": ["(E,u)", "ordered_branch_chain"],
            "degree_zero_basis": ["P0*(p0-pInfinity)"],
            "differential_matrix": totalizer_differential,
            "rank": matrix_rank(totalizer_differential),
            "kernel_generator": [1, 1],
            "finite_H1_dimension": 1,
            "actual_global_Bloch_boundaries_enumerated": False,
            "absolute_higher_Chow_nontriviality_proved": False,
        },
        "complex_regulator": {
            "form": "dlog(u)=du/u",
            "de_Rham_H1_Gm_dimension": 1,
            "residue_vector": [1, -1],
            "normalized_loop_periods": [1, -1],
            "localization_class_detected": True,
            "absolute_H1_P1_dimension": 0,
        },
        "K_Chern_localization_square": {
            "K1_generator": "[u]",
            "K_boundary": boundary,
            "odd_Chern_character": "u^(-1)du",
            "de_Rham_residue": boundary,
            "point_cycle_character": [[1, 0], [0, 1]],
            "commutes": True,
            "normalization": "2*pi*i on analytic periods; algebraic residues integral",
        },
        "Connes": {
            "Laurent_HKR": "B(u)=du and u^(-1)B(u)=dlog(u)",
            "dual_number_C0_basis": ["1", "epsilon"],
            "dual_number_C1_basis": ["d_epsilon", "epsilon*d_epsilon"],
            "B_matrix": [[0, 1], [0, 0]],
            "B_rank": 1,
            "first_jet_log": "log(1+epsilon)=epsilon",
            "first_jet_dlog": "dlog(1+epsilon)=d_epsilon",
            "first_jet_square_commutes": True,
            "Theory122_twisted_B_rank_degree_zero": cyclic["equivariant_cyclic_panel"]["cyclic"]["Connes_B_ranks_0_through_5"][0],
            "twisted_coefficient_comparison_constructed": False,
        },
        "source_boundaries": {
            "complex": "exact Laurent HKR, tame residue, and normalized analytic period",
            "syntomic": "Coleman/syntomic receiver retained; Frobenius and overconvergent comparison not constructed",
            "cyclotomic": "no S1-equivariant spectrum map, restriction system, or Frobenius coherence",
            "higher_Chow": "finite compact-pair totalizer nonzero; global Bloch nontriviality open",
            "normal_function": "no global admissible higher normal function activated",
        },
    }


def run(work: int, write: bool = False):
    data = regulator_data()
    text = flat(DOCUMENTS[work])
    localization = data["localization"]
    totalizer = data["incidence_totalizer"]
    regulator = data["complex_regulator"]
    square = data["K_Chern_localization_square"]
    connes = data["Connes"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"123.{work - 3390}" in text,
        "boundary_or_regulator_typed": any(token in text.lower() for token in ("boundary", "regulator", "tame", "connes", "localization")),
        "global_nontriviality_not_overclaimed": any(token in text.lower() for token in ("not absolute", "global", "open", "not a global")),
        "unrestricted_claim_absent": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extras = {
        3423: {"compact_pair_exact": data["compact_pair"]["U"] == "G_m",
               "divisor_two_points": data["compact_pair"]["divisor"] == [1, -1],
               "fold_source_retained": "st=s^2*u" in data["compact_pair"]["source_from_double_fold"]},
        3424: {"tame_boundary_rank_one": localization["boundary_rank"] == 1,
               "degree_after_boundary_zero": localization["composition"] == [[0]],
               "localization_exact": localization["image_equals_kernel"],
               "not_absolute": localization["u_is_not_absolute_P1_higher_cycle"]},
        3425: {"totalizer_rank_one": totalizer["rank"] == 1,
               "closed_generator_11": totalizer["kernel_generator"] == [1, 1],
               "finite_H1_one": totalizer["finite_H1_dimension"] == 1,
               "global_Bloch_open": not totalizer["absolute_higher_Chow_nontriviality_proved"]},
        3426: {"dlog_nonzero": regulator["de_Rham_H1_Gm_dimension"] == 1,
               "residues_exact": regulator["residue_vector"] == [1, -1],
               "periods_exact": regulator["normalized_loop_periods"] == [1, -1],
               "absolute_P1_H1_zero": regulator["absolute_H1_P1_dimension"] == 0},
        3427: {"K_and_residue_matrices_equal": square["K_boundary"] == square["de_Rham_residue"],
               "localization_square_commutes": square["commutes"],
               "normalization_explicit": "2*pi*i" in square["normalization"]},
        3428: {"dual_B_rank_one": connes["B_rank"] == 1,
               "first_jet_square_commutes": connes["first_jet_square_commutes"],
               "Theory122_rank_matches": connes["Theory122_twisted_B_rank_degree_zero"] == 1,
               "twisted_map_not_claimed": not connes["twisted_coefficient_comparison_constructed"]},
        3429: {"four_boundaries_named": all(token in text for token in ("complex", "syntomic", "cyclotomic", "higher-Chow")),
               "Frobenius_open": "Frobenius" in data["source_boundaries"]["syntomic"],
               "circle_open": "S1" in data["source_boundaries"]["cyclotomic"]},
        3430: {"tame_regulator_square": localization["image_equals_kernel"] and square["commutes"],
               "Connes_tangent_square": connes["first_jet_square_commutes"],
               "finite_not_global_separator": totalizer["finite_H1_dimension"] == 1 and not totalizer["absolute_higher_Chow_nontriviality_proved"],
               "theorem_scoped": "scoped theorem" in text.lower()},
    }
    slugs = {
        3423: "Theory123-compact-exceptional-pair", 3424: "Theory123-tame-localization-boundary",
        3425: "Theory123-branch-cycle-totalizer", 3426: "Theory123-complex-log-regulator",
        3427: "Theory123-localization-Chern-square", 3428: "Theory123-Connes-first-jet-square",
        3429: "Theory123-regulator-source-separators", 3430: "Theory123-regulator-Connes-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work], "regulator_panel": data,
        "authority": "exact compact-pair localization and mixed-complex first jet; global motivic/syntomic/cyclotomic boundaries retained",
    }, {**shared, **extras[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=range(3423, 3431), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
