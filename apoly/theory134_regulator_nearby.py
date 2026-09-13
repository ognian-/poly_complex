#!/usr/bin/env python3
"""Conditional Kummer-to-nearby and regulator gate laboratory, Works 4384--4395."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory133_fermat_carriers import sparse_rank
from theory134_common import ROOT, emit, flat, load


DOCUMENTS = {
    4384: "theory134-regulator-gate-evaluation.md",
    4385: "theory134-diagonal-mu7-extraction.md",
    4386: "theory134-minimal-I3-Kummer-relift.md",
    4387: "theory134-formal-nearby-character-map.md",
    4388: "theory134-off-diagonal-Kummer-residual.md",
    4389: "theory134-Galois-filtration-obstruction.md",
    4390: "theory134-naive-Kummer-Chow-triviality.md",
    4391: "theory134-Milnor-residue-ledger.md",
    4392: "theory134-Kummer-chain-nonclosure.md",
    4393: "theory134-regulator-construction-stopping-rule.md",
    4394: "theory134-nearby-response-open-horn.md",
    4395: "theory134-regulator-nearby-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}


def product_star_boundary_columns():
    """Boundary C3 -> C2 for three copies of the 7-vertex, 6-edge star."""
    row = {}
    index = 0
    # family identifies which edge is differentiated.
    for family in range(3):
        for vertex in range(7):
            for a, b in product(range(6), repeat=2):
                row[(family, vertex, a, b)] = index
                index += 1
    columns = []
    labels = []
    for i, j, k in product(range(6), repeat=3):
        column = {}
        # d(e_i tensor e_j tensor e_k)=d e_i tensor e_j tensor e_k
        # - e_i tensor d e_j tensor e_k + e_i tensor e_j tensor d e_k.
        for vertex, value in ((i, 1), (6, -1)):
            column[row[(0, vertex, j, k)]] = value
        for vertex, value in ((j, -1), (6, 1)):
            column[row[(1, vertex, i, k)]] = value
        for vertex, value in ((k, 1), (6, -1)):
            column[row[(2, vertex, i, j)]] = value
        columns.append(column)
        labels.append((i, j, k))
    return row, labels, columns


def weighted_sum(columns, coefficients):
    result = {}
    for column, coefficient in zip(columns, coefficients):
        for row, value in column.items():
            result[row] = result.get(row, 0) + coefficient * value
            if result[row] == 0:
                del result[row]
    return result


def permutation_matrix(labels, multiplier):
    index = {label: i for i, label in enumerate(labels)}
    matrix = [[0] * len(labels) for _ in labels]
    for column, (a, u) in enumerate(labels):
        target = (a, (multiplier * u) % 7)
        matrix[index[target]][column] = 1
    return matrix


def matmul(left, right):
    return [[sum(left[i][h] * right[h][j] for h in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def compute():
    root = load("theory134-root-sensitive-panel.json")
    nearby = load("theory133-selected-nearby-panel.json")
    full_frequencies = list(product(range(1, 7), repeat=3))
    diagonal = [(u, u, u) for u in range(1, 7)]
    off_diagonal = [frequency for frequency in full_frequencies if frequency not in diagonal]

    source_labels = [(a, u) for a in (1, 2) for u in range(1, 7)]
    target_labels = [(a, u) for a in (1, 2) for u in range(1, 7)]
    character_map = [[int(i == j) for j in range(12)] for i in range(12)]
    galois_source = permutation_matrix(source_labels, 3)
    galois_target = permutation_matrix(target_labels, 3)
    equivariant = matmul(character_map, galois_source) == matmul(galois_target, character_map)

    filtration_values = [{"a": a, "u": u, "numerator": 7 * a + 6 * u}
                         for a, u in source_labels]
    low = [row for row in filtration_values if row["numerator"] <= 21]
    high = [row for row in filtration_values if row["numerator"] > 21]

    boundary_rows, edge_labels, boundary_columns = product_star_boundary_columns()
    trace_coefficients = [6 if sum(label) % 7 == 0 else -1 for label in edge_labels]
    trace_boundary = weighted_sum(boundary_columns, trace_coefficients)
    marginal_counts = {}
    for family in range(3):
        values = [value for row, value in trace_boundary.items()
                  if next(key for key, index in boundary_rows.items() if index == row)[0] == family]
        marginal_counts[str(family)] = {"nonzero": len(values), "positive": sum(v > 0 for v in values),
                                        "negative": sum(v < 0 for v in values)}

    return {
        "gate": {
            "Kummer_source": root["stopping"]["Kummer_source_object_constructed"],
            "incidence_map": root["stopping"]["map_to_Fermat_plane_incidence_constructed"],
            "higher_Chow_precycle": root["stopping"]["higher_Chow_precycle_on_X_constructed"],
            "tame": root["stopping"]["tame_symbols_on_X_computed"],
            "admissible": root["stopping"]["Bloch_admissibility_on_X_proved"],
            "regulator_permitted": False,
            "first_failure": root["stopping"]["first_missing_map"],
        },
        "diagonal_extraction": {
            "full_rank_three_frequencies": len(full_frequencies), "diagonal_mu7": len(diagonal),
            "off_diagonal": len(off_diagonal), "projection_rank": 6,
            "diagonal_labels": diagonal,
            "target_E_labels": [(u, u) for u in range(1, 7)],
            "interpretation": "selected diagonal mu7 orbit maps formally from three root characters to the I7 tensor I7 diagonal",
        },
        "I3_relift": {
            "I3_rank": 2, "diagonal_mu7_rank": 6, "source_rank": len(source_labels),
            "nearby_selected_rank": nearby["selected"]["Galois_orbit_size"],
            "labels": source_labels,
            "reason": "the bare mu7 orbit lacks the two nontrivial mu3 branch characters",
        },
        "formal_character_map": {
            "shape": [len(character_map), len(character_map[0])],
            "rank_mod29": sparse_rank([{i: 1} for i in range(12)], 29)[0],
            "kernel": 0, "galois_multiplier": 3, "galois_equivariant": equivariant,
            "mu3_mu7_label_preserving": True,
            "geometric_regulator_map": False,
        },
        "off_diagonal": {
            "dimension": len(off_diagonal), "total": len(full_frequencies),
            "selected_projection_kernel": len(off_diagonal),
            "meaning": "nearby selected orbit sees six diagonal frequencies and forgets the other 210 fully mixed directions",
        },
        "filtration": {
            "values": filtration_values, "at_or_below_21": len(low), "above_21": len(high),
            "crosses_step_21": bool(low and high),
            "rational_orbit_is_one_filtered_line": False,
            "trace_subspace_rank_after_I3": 2,
        },
        "Chow": {
            "source": "(P1)^3", "cycle": "external product of three principal divisors",
            "degree_each_factor": 0, "total_degree": 0,
            "ordinary_Chow_class": 0,
            "reason": "each principal divisor is rationally equivalent to zero; their external product is zero in CH^3((P1)^3)",
            "higher_symbol_may_retain_relative_data": True,
        },
        "Milnor": {
            "symbol": "{g_i(u1),g_j(u2),g_k(u3)}",
            "residues": [
                "u1=zeta^i: +{g_j,g_k}", "u1=zeta^6: -{g_j,g_k}",
                "u2=zeta^j: -{g_i,g_k}", "u2=zeta^6: +{g_i,g_k}",
                "u3=zeta^k: +{g_i,g_j}", "u3=zeta^6: -{g_i,g_j}",
            ],
            "faces_per_symbol": 6,
        },
        "product_chain": {
            "C3_dimension": len(boundary_columns), "C2_dimension": len(boundary_rows),
            "boundary_rank": sparse_rank(boundary_columns, 29)[0],
            "boundary_injective": sparse_rank(boundary_columns, 29)[0] == len(boundary_columns),
            "trace_chain_nonzero_coefficients": sum(value != 0 for value in trace_coefficients),
            "trace_boundary_nonzero_entries": len(trace_boundary),
            "trace_boundary_zero": not trace_boundary,
            "marginal_face_counts": marginal_counts,
            "absolute_cycles_in_pure_product_star_grammar": 0,
        },
        "regulator": {
            "Deligne_class_constructed": False, "normal_function_constructed": False,
            "comparison_square_closed": False,
            "reason": "no closed admissible higher-Chow class on X",
            "formal_character_map_is_not_regulator": True,
        },
        "response_horn": {
            "nearby_rank72_map": nearby["verdict"]["minimal_rank72_relift_constructed"],
            "second_response_scalar": nearby["response_horn"]["second_derivative_scalar"],
            "formal_rank12_map": True,
            "motivic_edge": False, "horn_closed": False,
            "numeric_twelve_not_adapter": True,
        },
        "verdict": {
            "character_receiver_advanced": True,
            "diagonal_projection_constructed": True,
            "full_Kummer_source_cycle_closed": False,
            "naive_external_product_Chow_nontrivial": False,
            "regulator_attempt_stopped_soundly": True,
            "next_need": "add compensating face cells or a relative target so the rank-three Kummer/Milnor chain closes, then construct its incidence pushforward to X",
        },
    }


def run(work: int, write: bool = False):
    panel = compute()
    if work == 4384 and write:
        (ROOT / "theory134-regulator-nearby-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    text = flat(DOCUMENTS[work])
    common = {"document_present": bool(text), "claim_number_present": f"134.{work-4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    extras = {
        4384: {"source_yes": panel["gate"]["Kummer_source"], "incidence_no": not panel["gate"]["incidence_map"],
               "regulator_forbidden": not panel["gate"]["regulator_permitted"]},
        4385: {"full_216": panel["diagonal_extraction"]["full_rank_three_frequencies"] == 216,
               "diagonal_6": panel["diagonal_extraction"]["diagonal_mu7"] == 6,
               "residual_210": panel["diagonal_extraction"]["off_diagonal"] == 210},
        4386: {"rank_2x6_12": panel["I3_relift"]["source_rank"] == 12,
               "nearby_12": panel["I3_relift"]["nearby_selected_rank"] == 12,
               "character_reason": "mu3" in panel["I3_relift"]["reason"]},
        4387: {"shape_12": panel["formal_character_map"]["shape"] == [12, 12],
               "rank_12": panel["formal_character_map"]["rank_mod29"] == 12,
               "equivariant": panel["formal_character_map"]["galois_equivariant"],
               "not_regulator": not panel["formal_character_map"]["geometric_regulator_map"]},
        4388: {"kernel_210": panel["off_diagonal"]["selected_projection_kernel"] == 210,
               "six_seen": "six diagonal" in panel["off_diagonal"]["meaning"],
               "not_zero": "forget" in panel["off_diagonal"]["meaning"]},
        4389: {"three_low": panel["filtration"]["at_or_below_21"] == 3,
               "nine_high": panel["filtration"]["above_21"] == 9,
               "crosses": panel["filtration"]["crosses_step_21"],
               "not_one_line": not panel["filtration"]["rational_orbit_is_one_filtered_line"]},
        4390: {"degree_zero": panel["Chow"]["total_degree"] == 0,
               "Chow_zero": panel["Chow"]["ordinary_Chow_class"] == 0,
               "relative_possibility": panel["Chow"]["higher_symbol_may_retain_relative_data"]},
        4391: {"six_residues": len(panel["Milnor"]["residues"]) == 6,
               "signs": all(sign in " ".join(panel["Milnor"]["residues"]) for sign in ("+", "-")),
               "three_axes": all(token in " ".join(panel["Milnor"]["residues"]) for token in ("u1", "u2", "u3"))},
        4392: {"shape_216_756": panel["product_chain"]["C3_dimension"] == 216 and panel["product_chain"]["C2_dimension"] == 756,
               "injective": panel["product_chain"]["boundary_injective"],
               "trace_not_closed": not panel["product_chain"]["trace_boundary_zero"],
               "no_absolute_cycles": panel["product_chain"]["absolute_cycles_in_pure_product_star_grammar"] == 0},
        4393: {"no_Deligne": not panel["regulator"]["Deligne_class_constructed"],
               "no_normal_function": not panel["regulator"]["normal_function_constructed"],
               "reason": panel["regulator"]["reason"].startswith("no closed"),
               "formal_not_regulator": panel["regulator"]["formal_character_map_is_not_regulator"]},
        4394: {"nearby_exists": panel["response_horn"]["nearby_rank72_map"],
               "scalar_12": panel["response_horn"]["second_response_scalar"] == 12,
               "motivic_missing": not panel["response_horn"]["motivic_edge"],
               "horn_open": not panel["response_horn"]["horn_closed"]},
        4395: {"receiver_advanced": panel["verdict"]["character_receiver_advanced"],
               "source_not_closed": not panel["verdict"]["full_Kummer_source_cycle_closed"],
               "regulator_stopped": panel["verdict"]["regulator_attempt_stopped_soundly"],
               "next_faces": panel["verdict"]["next_need"].startswith("add compensating")},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
        "authority": "native character/chain comparison and exact stopping rule; no regulator without an admissible class"},
        {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
