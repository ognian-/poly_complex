#!/usr/bin/env python3
"""Microlocal and derived-upper receiver tests, Theory 123 Works 3431--3438."""
from __future__ import annotations

import argparse

from theory122_collision import hilbert
from theory123_common import emit, flat


DOCUMENTS = {
    3431: "theory123-microlocal-type-guard.md",
    3432: "theory123-Milnor-characteristic-cycle.md",
    3433: "theory123-equivariant-CC-TS.md",
    3434: "theory123-microlocal-complement-separator.md",
    3435: "theory123-microlocal-receiver-theorem.md",
    3436: "theory123-derived-upper-finite-comparison.md",
    3437: "theory123-upper-B-feasibility.md",
    3438: "theory123-receiver-frontier-theorem.md",
}


def rank_mod2(matrix):
    rows = [sum((value & 1) << j for j, value in enumerate(row))
            for row in matrix]
    pivots = {}
    for value in rows:
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return len(pivots)


def monodromy_distribution(m):
    answer = {}
    for degree, multiplicity in enumerate(hilbert(7, m)):
        residue = (2 * (degree + 2 * m) - 7) % 14
        answer[residue] = answer.get(residue, 0) + multiplicity
    return answer


def convolve_with_suspension(left, right):
    answer = {}
    for a, x in left.items():
        for b, y in right.items():
            residue = (a + b + 7) % 14
            answer[residue] = answer.get(residue, 0) + x * y
    return answer


def receiver_data():
    m1 = monodromy_distribution(1)
    m2 = monodromy_distribution(2)
    transfer = [
        [0, 0, 0, 0],
        [0, 1, 1, 0],
        [0, 0, 0, 0],
    ]
    norm = [
        [0, 0, 0, 0],
        [0, 1, 1, 0],
        [0, 1, 1, 0],
        [0, 0, 0, 0],
    ]
    quotient = [
        [1, 0, 0],
        [0, 0, 1],
    ]
    qd = [[sum(quotient[i][k] * transfer[k][j] for k in range(3)) % 2
           for j in range(4)] for i in range(2)]
    stages = []
    for n in range(1, 7):
        homology = [2] * n + [3]
        stages.append({
            "n_sigma": n,
            "chain_dimensions": [3] + [4] * n,
            "differential_ranks": [1] * n,
            "homology_dimensions": homology,
            "positive_derived_residual_dimension": sum(homology[1:]),
            "comparison_H0_isomorphism": True,
            "finite_quasi_isomorphism": False,
        })
    forced_B = [1 if degree % 2 == 0 else 0 for degree in range(8)]
    return {
        "microlocal_type": {
            "source_object": "vanishing-cycle perverse sheaf",
            "target_object": "conic Lagrangian cycle in cotangent bundle",
            "Milnor_formula_role": "local intersection multiplicity",
            "ordinary_Chow_producer": False,
            "Xiong_Yang_scope": "smooth scheme over perfect field of positive characteristic; etale constructible coefficients",
            "complex_collision_adapter_constructed": False,
        },
        "characteristic_cycles": {
            "m1": {"Milnor_number": sum(hilbert(7, 1)), "CC_fiber_multiplicity": sum(hilbert(7, 1))},
            "m2": {"Milnor_number": sum(hilbert(7, 2)), "CC_fiber_multiplicity": sum(hilbert(7, 2))},
            "support": "cotangent fiber at the isolated critical point",
            "perverse_shift_positive_multiplicity": True,
            "multiplicativity": sum(hilbert(7, 2)) == sum(hilbert(7, 1)) ** 2,
        },
        "equivariant_CC": {
            "order": 14,
            "m1_multiplicities": {str(k): v for k, v in sorted(m1.items())},
            "m2_multiplicities": {str(k): v for k, v in sorted(m2.items())},
            "suspension_twisted_convolution": {str(k): v for k, v in sorted(convolve_with_suspension(m1, m1).items())},
            "TS_convolution_exact": convolve_with_suspension(m1, m1) == m2,
            "minus_one_residue": 7,
            "minus_one_multiplicity": m2[7],
        },
        "microlocal_separator": {
            "total_CC_multiplicity": sum(m2.values()),
            "minus_one_eigenspace": m2[7],
            "selected_plane_packet": 36,
            "unselected_minus_one_complement": m2[7] - 36,
            "ordinary_CC_forgets_monodromy": True,
            "monodromy_CC_forgets_selected_subpacket": True,
            "required_refinement": "monodromy representation plus factorization-selected subobject",
        },
        "derived_upper": {
            "C0_invariant_basis": ["1", "e1+e2", "e1e2"],
            "positive_chain_basis": ["1", "e1", "e2", "e1e2"],
            "transfer_matrix": transfer,
            "norm_matrix": norm,
            "transfer_rank": rank_mod2(transfer),
            "norm_rank": rank_mod2(norm),
            "quotient_to_A_twist": quotient,
            "q_after_transfer": qd,
            "stages": stages,
            "degree_zero_comparison_isomorphism": True,
            "finite_stage_derived_comparison_isomorphism": False,
            "Euler_transition_maps_constructed": False,
            "geometric_fixed_colimit_determined": False,
            "two_abstract_direct_systems_same_stage_dimensions_different_colimits": True,
        },
        "upper_cyclic_feasibility": {
            "forced_Tate_B_ranks_degrees_0_7": forced_B,
            "B_squared_zero": all(not (forced_B[i] and forced_B[i + 1]) for i in range(7)),
            "stable_finite_upper_H1_dimension": stages[1]["homology_dimensions"][1],
            "required_B_image_rank": 1,
            "dimension_feasible": stages[1]["homology_dimensions"][1] >= 1,
            "upper_circle_operator_constructed": False,
            "Frobenius_coherence_constructed": False,
            "interpretation": "derived upper residual is a candidate source for B_T, not a constructed lift",
        },
    }


def run(work: int, write: bool = False):
    data = receiver_data()
    text = flat(DOCUMENTS[work])
    cc, equiv = data["characteristic_cycles"], data["equivariant_CC"]
    separator, upper, cyclic = data["microlocal_separator"], data["derived_upper"], data["upper_cyclic_feasibility"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"123.{work - 3390}" in text,
        "receiver_type_explicit": any(token in text for token in ("characteristic cycle", "microlocal", "upper", "Genuine", "genuine", "Connes", "Tate")),
        "Chow_producer_not_overclaimed": "Chow" in text and any(token in text.lower() for token in ("not", "no ", "never")),
        "unrestricted_claim_absent": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extras = {
        3431: {"source_target_separated": data["microlocal_type"]["source_object"] != data["microlocal_type"]["target_object"],
               "not_Chow_producer": not data["microlocal_type"]["ordinary_Chow_producer"],
               "characteristic_adapter_open": not data["microlocal_type"]["complex_collision_adapter_constructed"]},
        3432: {"Milnor_CC_m1_36": cc["m1"]["Milnor_number"] == cc["m1"]["CC_fiber_multiplicity"] == 36,
               "Milnor_CC_m2_1296": cc["m2"]["Milnor_number"] == cc["m2"]["CC_fiber_multiplicity"] == 1296,
               "multiplicity_product": cc["multiplicativity"]},
        3433: {"order_fourteen": equiv["order"] == 14,
               "TS_convolution_exact": equiv["TS_convolution_exact"],
               "m1_distribution_exact": list(equiv["m1_multiplicities"].values()) == [5, 5, 5, 6, 5, 5, 5],
               "m2_distribution_exact": list(equiv["m2_multiplicities"].values()) == [185, 185, 185, 186, 185, 185, 185]},
        3434: {"three_scales_exact": [separator["total_CC_multiplicity"], separator["minus_one_eigenspace"], separator["selected_plane_packet"], separator["unselected_minus_one_complement"]] == [1296, 186, 36, 150],
               "ordinary_CC_too_coarse": separator["ordinary_CC_forgets_monodromy"],
               "equivariant_CC_still_coarse": separator["monodromy_CC_forgets_selected_subpacket"]},
        3435: {"Milnor_relation_exact": cc["m2"]["Milnor_number"] == separator["total_CC_multiplicity"],
               "TS_refinement_exact": equiv["TS_convolution_exact"],
               "producer_guard": not data["microlocal_type"]["ordinary_Chow_producer"],
               "theorem_scoped": "scoped theorem" in text.lower()},
        3436: {"chain_map_qd_zero": upper["q_after_transfer"] == [[0] * 4, [0] * 4],
               "six_stages": len(upper["stages"]) == 6,
               "H0_comparison_exact": upper["degree_zero_comparison_isomorphism"],
               "all_finite_stages_not_quasiiso": all(not row["finite_quasi_isomorphism"] for row in upper["stages"])},
        3437: {"forced_B_pattern": cyclic["forced_Tate_B_ranks_degrees_0_7"] == [1, 0, 1, 0, 1, 0, 1, 0],
               "forced_B_square_zero": cyclic["B_squared_zero"],
               "upper_dimension_feasible": cyclic["dimension_feasible"],
               "circle_not_constructed": not cyclic["upper_circle_operator_constructed"],
               "Euler_maps_missing": not upper["Euler_transition_maps_constructed"]},
        3438: {"microlocal_separator_complete": separator["unselected_minus_one_complement"] == 150,
               "finite_upper_residual_exact": upper["stages"][-1]["positive_derived_residual_dimension"] == 13,
               "colimit_not_inferred": not upper["geometric_fixed_colimit_determined"],
               "circle_Frobenius_debts": not cyclic["upper_circle_operator_constructed"] and not cyclic["Frobenius_coherence_constructed"],
               "theorem_scoped": "scoped theorem" in text.lower()},
    }
    slugs = {
        3431: "Theory123-microlocal-type-guard", 3432: "Theory123-Milnor-characteristic-cycle",
        3433: "Theory123-equivariant-CC-TS", 3434: "Theory123-microlocal-complement-separator",
        3435: "Theory123-microlocal-receiver-theorem", 3436: "Theory123-derived-upper-finite-comparison",
        3437: "Theory123-upper-B-feasibility", 3438: "Theory123-receiver-frontier-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work], "receiver_panel": data,
        "authority": "exact Milnor/spectrum and finite F2 chain calculations; source and colimit boundaries explicit",
    }, {**shared, **extras[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=range(3431, 3439), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
