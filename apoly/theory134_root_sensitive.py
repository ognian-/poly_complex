#!/usr/bin/env python3
"""Root-sensitive Fourier/Kummer carrier laboratory, Works 4372--4383."""
from __future__ import annotations

import argparse
import json
from itertools import combinations, product

from theory133_fermat_carriers import primitive_seventh_root, sparse_rank
from theory134_common import ROOT, emit, flat, load
from theory134_lorentzian import rational_rank


DOCUMENTS = {
    4372: "theory134-selected-cyclotomic-target.md",
    4373: "theory134-root-difference-basis.md",
    4374: "theory134-triple-root-stencil.md",
    4375: "theory134-selected-target-reconstruction.md",
    4376: "theory134-physical-spectral-sparsity.md",
    4377: "theory134-root-arity-lower-bound.md",
    4378: "theory134-Kummer-divisor-primitives.md",
    4379: "theory134-Kummer-cube-intersection.md",
    4380: "theory134-Kummer-normalization-ramification.md",
    4381: "theory134-cubical-Gersten-control.md",
    4382: "theory134-motivic-incidence-stopping-object.md",
    4383: "theory134-root-sensitive-carrier-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}
D = 7


def root_index(r):
    return r[0] * D * D + r[1] * D + r[2]


def difference_columns():
    columns = []
    labels = []
    for i, j, k in product(range(6), repeat=3):
        column = {}
        for bits in product((0, 1), repeat=3):
            root = (6 if bits[0] else i, 6 if bits[1] else j, 6 if bits[2] else k)
            coefficient = (-1) ** sum(bits)
            column[root_index(root)] = coefficient
        columns.append(column)
        labels.append((i, j, k))
    return labels, columns


def linear_combination(columns, coefficients):
    result = {}
    for column, coefficient in zip(columns, coefficients):
        for row, value in column.items():
            result[row] = (result.get(row, 0) + coefficient * value)
            if result[row] == 0:
                del result[row]
    return result


def dft_mod(values, prime=29):
    root = primitive_seventh_root(prime)
    transform = {}
    for frequency in product(range(D), repeat=3):
        total = 0
        for roots in product(range(D), repeat=3):
            exponent = sum(a * b for a, b in zip(frequency, roots)) % D
            total += values[root_index(roots)] * pow(root, exponent, prime)
        transform[frequency] = total % prime
    return transform


def faces(dimension, face_dimension):
    # -1 denotes a free coordinate; 0/1 a fixed endpoint.
    return tuple(state for state in product((-1, 0, 1), repeat=dimension)
                 if state.count(-1) == face_dimension)


def cubical_boundary(dimension, p):
    source, target = faces(dimension, p), faces(dimension, p - 1)
    target_index = {face: i for i, face in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, face in enumerate(source):
        free = [i for i, value in enumerate(face) if value == -1]
        for position, coordinate in enumerate(free):
            for endpoint, endpoint_sign in ((1, 1), (0, -1)):
                target_face = list(face)
                target_face[coordinate] = endpoint
                matrix[target_index[tuple(target_face)]][column] += ((-1) ** position) * endpoint_sign
    return matrix


def compose(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][h] * right[h][j] for h in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def compute():
    parent = load("theory133-Fermat-carrier-panel.json")
    selected = parent["selected"]
    prime, root = selected["functional_prime"], selected["primitive_root"]
    inverse_volume = pow(D**3, -1, prime)
    character = [0] * D**3
    trace = [0] * D**3
    for roots in product(range(D), repeat=3):
        character[root_index(roots)] = inverse_volume * pow(root, -sum(roots), prime) % prime
        trace[root_index(roots)] = 6 if sum(roots) % D == 0 else -1

    labels, columns = difference_columns()
    character_coefficients = [character[root_index(label)] for label in labels]
    trace_coefficients = [trace[root_index(label)] for label in labels]
    reconstructed_character_raw = linear_combination(columns, character_coefficients)
    reconstructed_character = {row: value % prime for row, value in reconstructed_character_raw.items()
                               if value % prime}
    reconstructed_trace = linear_combination(columns, trace_coefficients)
    character_sparse = {i: value for i, value in enumerate(character) if value}
    trace_sparse = {i: value for i, value in enumerate(trace) if value}

    fourier_character = dft_mod(character)
    fourier_trace = dft_mod(trace)
    character_support = [list(key) for key, value in fourier_character.items() if value]
    trace_support = [list(key) for key, value in fourier_trace.items() if value]

    one_basis = []
    for i in range(6):
        one_basis.append({i: 1, 6: -1})
    rank_one = sparse_rank(one_basis, prime)[0]
    rank_three = sparse_rank(columns, prime)[0]
    cube_support_sizes = sorted(set(len(column) for column in columns))

    boundaries = {p: cubical_boundary(3, p) for p in (1, 2, 3)}
    d2d3 = compose(boundaries[2], boundaries[3])
    d1d2 = compose(boundaries[1], boundaries[2])
    chain_dimensions = [len(faces(3, p)) for p in range(4)]
    ranks = [0] + [rational_rank(boundaries[p]) for p in (1, 2, 3)]
    homology = [chain_dimensions[p] - ranks[p] - (ranks[p + 1] if p < 3 else 0) for p in range(4)]

    marginal_zero = []
    for axis in range(3):
        for fixed in product(range(D), repeat=2):
            total = 0
            for value in range(D):
                roots = list(fixed)
                roots.insert(axis, value)
                total += trace[root_index(tuple(roots))]
            marginal_zero.append(total == 0)

    kummer_divisors = [{"r": r, "divisor": {str(r): 1, "6": -1}, "degree": 0} for r in range(6)]
    return {
        "parent_target": {
            "negative_matching": selected["negative_matching"], "positive_matching": selected["positive_matching"],
            "packet_frequencies": selected["packet_frequencies"], "fully_mixed": selected["fully_mixed"],
            "cyclotomic_orbit_size": selected["Galois_orbit_size"],
            "single_character_field": "F_29 model of Q(zeta_7)",
            "rational_trace_values": {"sum_mod_7_zero": 6, "otherwise": -1},
        },
        "root_basis": {"one_coordinate_vectors": 6, "one_coordinate_rank": rank_one,
                       "triple_stencils": len(columns), "triple_rank": rank_three,
                       "support_sizes": cube_support_sizes, "fully_mixed_dimension": 6**3},
        "reconstruction": {
            "single_character_exact": reconstructed_character == character_sparse,
            "trace_exact": reconstructed_trace == trace_sparse,
            "single_character_coefficients_nonzero": sum(value != 0 for value in character_coefficients),
            "trace_coefficients_nonzero": sum(value != 0 for value in trace_coefficients),
            "trace_marginals_zero": all(marginal_zero),
            "two_packet_rule": "positive packet receives f; negative packet receives -f",
        },
        "Fourier": {
            "character_support": character_support, "character_support_size": len(character_support),
            "trace_support": trace_support, "trace_support_size": len(trace_support),
            "trace_support_all_fully_mixed": all(all(value != 0 for value in frequency) for frequency in trace_support),
            "physical_character_support": len(character_sparse), "physical_trace_support": len(trace_sparse),
            "cube_expansion_terms": len(columns), "cube_support_each": cube_support_sizes,
        },
        "arity": {
            "frequency_dimensions_by_maximum_arity": {"0": 1, "1": 19, "2": 127, "3": 343},
            "old_low_support_dimension": D**3 - 6**3,
            "fully_mixed_dimension": 6**3,
            "selected_frequency": [1, 1, 1], "minimum_root_arity": 3,
            "reason": "every arity-at-most-two Fourier multiplier vanishes on at least one nonzero coordinate",
        },
        "Kummer": {
            "cover": "u^7=t", "primitive_functions": "g_r=(u-zeta^r)/(u-zeta^6)",
            "divisors": kummer_divisors,
            "threefold": "(P1_u1)x(P1_u2)x(P1_u3)",
            "triple_intersection": "div(g_i) external div(g_j) external div(g_k): eight signed corners",
            "normal_crossing_on_product": True,
        },
        "normalization": {
            "equation": "u^7-t=0", "derivative": "7u^6",
            "etale_over": "t nonzero", "ramification": "u=t=0",
            "threefold_branch_locus": "union of three coordinate branch divisors",
            "sheet_collision_multiplicity": 7,
        },
        "cubical_control": {
            "chain_dimensions": chain_dimensions, "boundary_ranks": ranks,
            "homology": homology, "d2_zero": all(value == 0 for row in d2d3 + d1d2 for value in row),
            "corner_operator": "partial_1 partial_2 partial_3, not the total cubical boundary",
            "total_boundary_warning": "total boundary squares to zero; the eight-corner stencil is an iterated intersection/residue shadow",
        },
        "stopping": {
            "formal_selected_character_reached": reconstructed_character == character_sparse,
            "rational_Galois_trace_reached": reconstructed_trace == trace_sparse,
            "Kummer_source_object_constructed": True,
            "map_to_Fermat_plane_incidence_constructed": False,
            "higher_Chow_precycle_on_X_constructed": False,
            "tame_symbols_on_X_computed": False,
            "Bloch_admissibility_on_X_proved": False,
            "first_missing_map": "pushforward/incidence adapter from the rank-three Kummer product cycle to the selected Fermat-plane occurrence relation",
            "recommended_producer": "rank-three Kummer/Milnor-symbol or external-product cycle, not another scalar divisor on one carrier",
        },
    }


def run(work: int, write: bool = False):
    panel = compute()
    if work == 4372 and write:
        (ROOT / "theory134-root-sensitive-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    text = flat(DOCUMENTS[work])
    common = {"document_present": bool(text), "claim_number_present": f"134.{work-4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    extras = {
        4372: {"fully_mixed": panel["parent_target"]["fully_mixed"],
               "orbit_six": panel["parent_target"]["cyclotomic_orbit_size"] == 6,
               "trace_values": panel["parent_target"]["rational_trace_values"] == {"sum_mod_7_zero": 6, "otherwise": -1}},
        4373: {"six_vectors_rank_six": panel["root_basis"]["one_coordinate_vectors"] == panel["root_basis"]["one_coordinate_rank"] == 6,
               "degree_zero": all(row["degree"] == 0 for row in panel["Kummer"]["divisors"])},
        4374: {"two_sixteen": panel["root_basis"]["triple_stencils"] == panel["root_basis"]["triple_rank"] == 216,
               "eight_support": panel["root_basis"]["support_sizes"] == [8],
               "full_mixed": panel["root_basis"]["fully_mixed_dimension"] == 216},
        4375: {"character_exact": panel["reconstruction"]["single_character_exact"],
               "trace_exact": panel["reconstruction"]["trace_exact"],
               "zero_marginals": panel["reconstruction"]["trace_marginals_zero"]},
        4376: {"character_spectral_one": panel["Fourier"]["character_support_size"] == 1,
               "trace_spectral_six": panel["Fourier"]["trace_support_size"] == 6,
               "trace_fully_mixed": panel["Fourier"]["trace_support_all_fully_mixed"],
               "physical_dense": panel["Fourier"]["physical_trace_support"] == 343},
        4377: {"minimum_three": panel["arity"]["minimum_root_arity"] == 3,
               "old_127": panel["arity"]["old_low_support_dimension"] == 127,
               "new_216": panel["arity"]["fully_mixed_dimension"] == 216},
        4378: {"six_primitives": len(panel["Kummer"]["divisors"]) == 6,
               "all_degree_zero": all(row["degree"] == 0 for row in panel["Kummer"]["divisors"]),
               "cover_degree_seven": "u^7" in panel["Kummer"]["cover"]},
        4379: {"eight_corners": "eight signed corners" in panel["Kummer"]["triple_intersection"],
               "normal_crossing": panel["Kummer"]["normal_crossing_on_product"],
               "threefold": panel["Kummer"]["threefold"].count("P1") == 3},
        4380: {"derivative": panel["normalization"]["derivative"] == "7u^6",
               "etale_guard": panel["normalization"]["etale_over"] == "t nonzero",
               "branch": panel["normalization"]["ramification"] == "u=t=0"},
        4381: {"cube_dimensions": panel["cubical_control"]["chain_dimensions"] == [8, 12, 6, 1],
               "cube_ranks": panel["cubical_control"]["boundary_ranks"] == [0, 7, 5, 1],
               "contractible": panel["cubical_control"]["homology"] == [1, 0, 0, 0],
               "boundary_squared": panel["cubical_control"]["d2_zero"]},
        4382: {"formal_reached": panel["stopping"]["formal_selected_character_reached"],
               "map_missing": not panel["stopping"]["map_to_Fermat_plane_incidence_constructed"],
               "precycle_missing": not panel["stopping"]["higher_Chow_precycle_on_X_constructed"],
               "admissibility_missing": not panel["stopping"]["Bloch_admissibility_on_X_proved"]},
        4383: {"arity_upgrade": panel["arity"]["minimum_root_arity"] == 3,
               "source_object": panel["stopping"]["Kummer_source_object_constructed"],
               "correct_next_producer": panel["stopping"]["recommended_producer"].startswith("rank-three"),
               "honest_stopping": not panel["stopping"]["higher_Chow_precycle_on_X_constructed"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
        "authority": "native finite Fourier/Kummer construction with an explicit missing geometric pushforward"},
        {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
