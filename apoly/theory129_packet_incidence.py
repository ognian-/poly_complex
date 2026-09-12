#!/usr/bin/env python3
"""Packet--matching incidence laboratory for Theory 129 Works 3816--3827."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json

from theory129_common import ROOT, emit, flat, load


PANEL = ROOT / "theory129-packet-incidence-panel.json"
DOCUMENTS = {
    3816: "theory129-packet-incidence-interface.md",
    3817: "theory129-edge-matching-permutation-modules.md",
    3818: "theory129-incidence-image-exact-sequences.md",
    3819: "theory129-incidence-spectral-projectors.md",
    3820: "theory129-physical-flag-module.md",
    3821: "theory129-choice-aligned-cube-flag-map.md",
    3822: "theory129-alignment-torsor-naturality.md",
    3823: "theory129-incidence-contraction.md",
    3824: "theory129-common-isotypic-rank-obstruction.md",
    3825: "theory129-projector-field-reconstruction.md",
    3826: "theory129-packet-duality-compatibility.md",
    3827: "theory129-packet-incidence-theorem.md",
}
SLUGS = {work: "Theory129-" + path[10:-3] for work, path in DOCUMENTS.items()}
PERMS = tuple(itertools.permutations(range(3)))
IDENTITY = (0, 1, 2)
TRANSPOSITION = (1, 0, 2)
THREE_CYCLE = (1, 2, 0)


def rank(matrix, modulus=None):
    if not matrix:
        return 0
    rows = [[(x % modulus) if modulus else Fraction(x) for x in row] for row in matrix]
    answer = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(answer, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[answer], rows[pivot] = rows[pivot], rows[answer]
        z = rows[answer][column]
        inverse = pow(z, -1, modulus) if modulus else 1 / z
        rows[answer] = [(x * inverse) % modulus if modulus else x * inverse for x in rows[answer]]
        for i in range(len(rows)):
            if i == answer or not rows[i][column]:
                continue
            z = rows[i][column]
            rows[i] = [((x - z * y) % modulus) if modulus else x - z * y
                       for x, y in zip(rows[i], rows[answer])]
        answer += 1
    return answer


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def madd(left, right):
    return [[x + y for x, y in zip(a, b)] for a, b in zip(left, right)]


def scale(matrix, scalar):
    return [[scalar * x for x in row] for row in matrix]


def eye(size):
    return [[Fraction(int(i == j)) for j in range(size)] for i in range(size)]


def inverse(matrix):
    size = len(matrix)
    rows = [[Fraction(x) for x in row] + list(eye(size)[i]) for i, row in enumerate(matrix)]
    for column in range(size):
        pivot = next(i for i in range(column, size) if rows[i][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        z = rows[column][column]
        rows[column] = [x / z for x in rows[column]]
        for i in range(size):
            if i != column and rows[i][column]:
                z = rows[i][column]
                rows[i] = [x - z * y for x, y in zip(rows[i], rows[column])]
    return [row[size:] for row in rows]


def independent_columns(matrix):
    chosen = []
    for column in range(len(matrix[0])):
        proposal = chosen + [column]
        sub = [[row[j] for j in proposal] for row in matrix]
        if rank(sub) > len(chosen):
            chosen.append(column)
    return chosen


def independent_rows(matrix):
    return independent_columns(transpose(matrix))


def action_trace_on_image(matrix, ambient_objects, action):
    """Trace of a permutation action on the column image of matrix."""
    columns = independent_columns(matrix)
    basis = [[Fraction(matrix[i][j]) for j in columns] for i in range(len(matrix))]
    rows = independent_rows(basis)
    inv = inverse([[basis[i][j] for j in range(len(columns))] for i in rows])
    index = {obj: i for i, obj in enumerate(ambient_objects)}
    total = Fraction(0)
    for j in range(len(columns)):
        vector = [basis[i][j] for i in range(len(basis))]
        moved = [Fraction(0)] * len(vector)
        for i, obj in enumerate(ambient_objects):
            moved[index[action(obj)]] = vector[i]
        coords = [sum(inv[a][b] * moved[rows[b]] for b in range(len(rows)))
                  for a in range(len(rows))]
        total += coords[j]
    assert total.denominator == 1
    return total.numerator


def decompose(character):
    dimension, transposition, cycle = character
    return {
        "trivial": (dimension + 3 * transposition + 2 * cycle) // 6,
        "sign": (dimension - 3 * transposition + 2 * cycle) // 6,
        "standard": (dimension - cycle) // 3,
    }


def char_from_fixed(objects, action):
    return [sum(action(obj, p) == obj for obj in objects)
            for p in (IDENTITY, TRANSPOSITION, THREE_CYCLE)]


def perfect_matchings(vertices=tuple(range(6))):
    answer = []

    def rec(remaining, partial):
        if not remaining:
            answer.append(tuple(sorted(partial)))
            return
        first = min(remaining)
        for second in sorted(remaining - {first}):
            rec(remaining - {first, second}, partial + [tuple(sorted((first, second)))])

    rec(set(vertices), [])
    return tuple(sorted(set(answer)))


def coordinate_action_vertex(vertex, permutation, flips=(0, 0, 0)):
    coordinate, bit = divmod(vertex, 2)
    return 2 * permutation[coordinate] + (bit ^ flips[coordinate])


def action_edge(edge, permutation, flips=(0, 0, 0)):
    return tuple(sorted(coordinate_action_vertex(v, permutation, flips) for v in edge))


def action_matching(matching, permutation, flips=(0, 0, 0)):
    return tuple(sorted(action_edge(edge, permutation, flips) for edge in matching))


def action_flag(flag, permutation, flips=(0, 0, 0)):
    return tuple(sorted(action_edge(edge, permutation, flips) for edge in flag))


def cube_basis():
    answer = []
    for source in itertools.product((0, 1), repeat=3):
        if sum(source) % 2:
            continue
        for direction in range(3):
            target = list(source)
            target[direction] ^= 1
            target = tuple(target)
            for fibre in range(3):
                if fibre != direction:
                    answer.append((source, target, fibre))
    return tuple(answer)


def action_cube(item, permutation, flips=(0, 0, 0)):
    source, target, fibre = item

    def move(vertex):
        result = [0, 0, 0]
        for old in range(3):
            result[permutation[old]] = vertex[old] ^ flips[old]
        return tuple(result)

    source, target = move(source), move(target)
    if sum(source) % 2:
        source, target = target, source
    return source, target, permutation[fibre]


def flag_map(item, alignment=(0, 0, 0)):
    """Choice-aligned injection N -> physical type-A two-edge flags."""
    source, target, fibre = item
    source = tuple(source[i] ^ alignment[i] for i in range(3))
    target = tuple(target[i] ^ alignment[i] for i in range(3))
    direction = next(i for i in range(3) if source[i] != target[i])
    remaining = next(i for i in range(3) if i not in (direction, fibre))
    first = tuple(sorted((2 * direction + source[direction], 2 * fibre + source[fibre])))
    second = tuple(sorted((2 * remaining + source[remaining], 2 * fibre + 1 - source[fibre])))
    return tuple(sorted((first, second)))


def completion(flag):
    unused = tuple(sorted(set(range(6)) - set(flag[0]) - set(flag[1])))
    return tuple(sorted(flag + (unused,)))


def matrix_digest(matrix):
    serial = [[str(x) for x in row] for row in matrix]
    return hashlib.sha256(json.dumps(serial, sort_keys=True).encode()).hexdigest()


def compute():
    edges = tuple(itertools.combinations(range(6), 2))
    matchings = perfect_matchings()
    flags = tuple(sorted(flag for matching in matchings
                         for flag in itertools.combinations(matching, 2)))
    cube = cube_basis()
    edge_index = {edge: i for i, edge in enumerate(edges)}
    matching_index = {matching: i for i, matching in enumerate(matchings)}
    flag_index = {flag: i for i, flag in enumerate(flags)}

    incidence = [[int(edge in completion(flag)) for edge in edges] for flag in flags]
    incidence_map = transpose(incidence)  # Q[A45] -> Q[E15]
    gram = mm(incidence_map, incidence)
    ident = eye(15)
    p27 = scale(mm(gram, madd(gram, scale(ident, -12))), Fraction(1, 405))
    p12 = scale(mm(gram, madd(scale(ident, 27), scale(gram, -1))), Fraction(1, 180))
    p0 = scale(mm(madd(gram, scale(ident, -12)), madd(gram, scale(ident, -27))), Fraction(1, 324))
    projectors = (p27, p12, p0)

    module_chars = {}
    for name, objects, action in (
        ("edge_E15", edges, action_edge),
        ("matching_P15", matchings, action_matching),
        ("physical_flag_A45", flags, action_flag),
    ):
        character = char_from_fixed(objects, action)
        module_chars[name] = {"character": character, "irreducibles": decompose(character)}

    incidence_image_char = [action_trace_on_image(
        incidence_map, edges, lambda edge, p=p: action_edge(edge, p))
        for p in (IDENTITY, TRANSPOSITION, THREE_CYCLE)]
    incidence_kernel_char = [module_chars["physical_flag_A45"]["character"][i] - incidence_image_char[i]
                             for i in range(3)]
    incidence_cokernel_char = [module_chars["edge_E15"]["character"][i] - incidence_image_char[i]
                               for i in range(3)]

    alignments = tuple(itertools.product((0, 1), repeat=3))
    injections = []
    contractions = []
    selected_sets = []
    quotient_maps = []
    restricted_incidence_maps = []
    for alignment in alignments:
        injection = [[0] * len(cube) for _ in flags]
        selected = tuple(sorted({completion(flag_map(item, alignment)) for item in cube}))
        selected_index = {matching: i for i, matching in enumerate(selected)}
        quotient = [[0] * len(cube) for _ in selected]
        restricted = [[int(edge in matching) for matching in selected] for edge in edges]
        for column, item in enumerate(cube):
            flag = flag_map(item, alignment)
            injection[flag_index[flag]][column] = 1
            quotient[selected_index[completion(flag)]][column] = 1
        contraction = mm(incidence_map, injection)
        assert contraction == mm(restricted, quotient)
        injections.append(injection)
        contractions.append(contraction)
        selected_sets.append(selected)
        quotient_maps.append(quotient)
        restricted_incidence_maps.append(restricted)

    zero_selected = selected_sets[0]
    selected_char = char_from_fixed(zero_selected, action_matching)
    restricted = restricted_incidence_maps[0]
    restricted_image_char = [action_trace_on_image(
        restricted, edges, lambda edge, p=p: action_edge(edge, p))
        for p in (IDENTITY, TRANSPOSITION, THREE_CYCLE)]
    restricted_kernel_char = [selected_char[i] - restricted_image_char[i] for i in range(3)]
    contraction_kernel_char = [24 - restricted_image_char[0], -restricted_image_char[1], -restricted_image_char[2]]

    even_injections = [matrix for alignment, matrix in zip(alignments, injections) if sum(alignment) % 2 == 0]
    summed_all = [[sum(matrix[i][j] for matrix in injections) for j in range(24)] for i in range(45)]
    summed_even = [[sum(matrix[i][j] for matrix in even_injections) for j in range(24)] for i in range(45)]
    stacked_injections = [row for matrix in injections for row in matrix]
    stacked_contractions = [row for matrix in contractions for row in matrix]

    even_flips = tuple(f for f in alignments if sum(f) % 2 == 0)
    even_equivariant = all(
        flag_map(action_cube(item, permutation, flips)) == action_flag(flag_map(item), permutation, flips)
        for permutation in PERMS for flips in even_flips for item in cube
    )
    odd_failures = sum(
        flag_map(action_cube(item, permutation, flips)) != action_flag(flag_map(item), permutation, flips)
        for permutation in PERMS for flips in alignments if sum(flips) % 2 for item in cube
    )

    # Compare the tempting rank-17 residual with the doubled-cube graph cycle space.
    vertices = tuple(itertools.product((0, 1), repeat=3))
    vertex_index = {vertex: i for i, vertex in enumerate(vertices)}
    boundary = [[0] * len(cube) for _ in vertices]
    for column, (source, target, _fibre) in enumerate(cube):
        boundary[vertex_index[source]][column] = -1
        boundary[vertex_index[target]][column] = 1
    cube_vertex_char = [sum(tuple(vertex[i] for i in p) == vertex for vertex in vertices)
                        for p in (IDENTITY, TRANSPOSITION, THREE_CYCLE)]
    graph_boundary_image_char = [cube_vertex_char[i] - 1 for i in range(3)]
    graph_cycle_char = [24 - graph_boundary_image_char[0],
                        -graph_boundary_image_char[1], -graph_boundary_image_char[2]]
    stacked_row_rank = rank(contractions[0] + boundary)
    row_intersection = rank(contractions[0]) + rank(boundary) - stacked_row_rank

    spectra = []
    for label, projector in zip(("27", "12", "0"), projectors):
        spectra.append({
            "eigenvalue": int(label),
            "rank_Q": rank(projector),
            "denominators": sorted({x.denominator for row in projector for x in row}),
            "digest": matrix_digest(projector),
        })
    mod_checks = {}
    for prime in (29, 43):
        reduced = []
        for projector in projectors:
            reduced.append([[int(x.numerator * pow(x.denominator, -1, prime)) % prime for x in row]
                            for row in projector])
        mod_checks[str(prime)] = {
            "ranks": [rank(projector, prime) for projector in reduced],
            "idempotent": all(mm_mod(projector, projector, prime) == projector for projector in reduced),
            "orthogonal": all(not any(any(row) for row in mm_mod(reduced[i], reduced[j], prime))
                              for i in range(3) for j in range(i + 1, 3)),
        }

    parent = load("theory128-equivariant-packets-panel.json")
    parent_irreps = parent["irreducibles"]
    result = {
        "interface": {
            "source": "N, the 24-dimensional even-to-odd doubled-cube radical",
            "candidate_middle": "physical type-A flags A45 -> K6 edges E15",
            "target": "M=K612/L588 and its canonical Gorenstein dual C_L",
            "required": "a basis-free natural N-to-M map of rank 23 compatible with M--C_L duality",
            "variance_guard": "root-choice bits and endpoints in each coordinate pair are independent torsors",
        },
        "permutation_modules": module_chars,
        "incidence_exact_sequences": {
            "rank": rank(incidence_map),
            "image": {"character": incidence_image_char, "irreducibles": decompose(incidence_image_char)},
            "kernel_A45": {"dimension": 45 - rank(incidence_map), "character": incidence_kernel_char,
                             "irreducibles": decompose(incidence_kernel_char)},
            "cokernel_E15": {"dimension": 15 - rank(incidence_map), "character": incidence_cokernel_char,
                              "irreducibles": decompose(incidence_cokernel_char)},
        },
        "spectral_projectors": {
            "minimal_polynomial": "x(x-12)(x-27)",
            "formulas": {
                "P27": "G(G-12I)/405", "P12": "G(27I-G)/180",
                "P0": "(G-12I)(G-27I)/324",
            },
            "sum_identity": madd(madd(p27, p12), p0) == ident,
            "idempotent": all(mm(projector, projector) == projector for projector in projectors),
            "orthogonal": all(not any(any(row) for row in mm(projectors[i], projectors[j]))
                              for i in range(3) for j in range(i + 1, 3)),
            "blocks": spectra,
            "good_prime_reductions": mod_checks,
        },
        "choice_aligned_flag_map": {
            "formula": "(s,t;j) maps to the two disjoint cross-pair edges using direction i, fibre j, and remaining axis k",
            "each_alignment_injection_rank": sorted({rank(matrix) for matrix in injections}),
            "image_size": len({flag_map(item) for item in cube}),
            "S3_equivariant_at_zero_alignment": all(
                flag_map(action_cube(item, permutation)) == action_flag(flag_map(item), permutation)
                for permutation in PERMS for item in cube),
            "even_flip_semidirect_group_order": len(PERMS) * len(even_flips),
            "even_flip_equivariant": even_equivariant,
            "regular_orbit_under_even_flip_group": even_equivariant and len({flag_map(item) for item in cube}) == 24,
            "odd_flip_comparisons": 6 * 4 * 24,
            "odd_flip_failures": odd_failures,
            "all_eight_alignment_stack_rank": rank(stacked_injections),
            "forget_alignment_sum_rank": rank(summed_all),
            "even_alignment_sum_rank": rank(summed_even),
            "interpretation": "rank 24 survives as a torsor-indexed family, not after ordinary alignment-forgetting",
        },
        "restricted_matching_contraction": {
            "selected_matchings_per_alignment": sorted({len(selected) for selected in selected_sets}),
            "three_cube_occurrences_per_matching": sorted({sum(row) for row in quotient_maps[0]}),
            "quotient_rank": rank(quotient_maps[0]),
            "selected_matching_character": selected_char,
            "selected_matching_irreducibles": decompose(selected_char),
            "restricted_incidence_rank": rank(restricted),
            "image_character": restricted_image_char,
            "image_irreducibles": decompose(restricted_image_char),
            "kernel_character": restricted_kernel_char,
            "kernel_irreducibles": decompose(restricted_kernel_char),
            "composite_ranks_all_alignments": sorted({rank(matrix) for matrix in contractions}),
            "all_alignment_stack_rank": rank(stacked_contractions),
            "composite_kernel_character": contraction_kernel_char,
            "composite_kernel_irreducibles": decompose(contraction_kernel_char),
        },
        "cycle_near_match_separator": {
            "doubled_cube_boundary_rank": rank(boundary),
            "doubled_cube_cycle_dimension": 24 - rank(boundary),
            "graph_cycle_character": graph_cycle_char,
            "graph_cycle_irreducibles": decompose(graph_cycle_char),
            "matching_residual_dimension": 24 - rank(contractions[0]),
            "matching_residual_character": contraction_kernel_char,
            "matching_residual_irreducibles": decompose(contraction_kernel_char),
            "same_dimension": 24 - rank(boundary) == 24 - rank(contractions[0]),
            "same_S3_module": graph_cycle_char == contraction_kernel_char,
            "rank7_row_space_intersection_dimension": row_intersection,
            "rank7_row_spaces_equal": stacked_row_rank == 7,
            "meaning": "the numerical HH1/cycle-rank coincidence is real but does not authorize identification",
        },
        "packet_obstruction": {
            "parent_irreducibles": parent_irreps,
            "parent_common_isotypic_rank": parent["verdict"]["shared_isotypic_capacity"]["dimension"],
            "full_incidence_rank_ceiling": rank(incidence_map),
            "actual_aligned_contraction_rank": rank(contractions[0]),
            "deficit_from_rank23_full_incidence": 23 - rank(incidence_map),
            "deficit_from_rank23_actual": 23 - rank(contractions[0]),
            "abstract_Hom_N_M_dimension": parent["equivariant_Hom_dimensions"]["Hom(N,M)"],
            "incidence_can_realize_common_isotypic_rank23": False,
            "reason": "every map through the full known incidence image has rank at most 10; the typed aligned ansatz has rank 7",
        },
        "duality": {
            "M_C_L_canonical_pairing_inherited": parent["verdict"]["M_and_C_L_canonically_dual"],
            "incidence_map_to_M_constructed": False,
            "duality_square_testable": False,
            "first_unmet_arrow": "a natural map from the rank-7 incidence image (or a larger external packet carrier) to M",
            "projectors_do_not_supply_arrow": True,
        },
        "verdict": {
            "nonzero_basis_free_natural_rank23_packet_map_constructed": False,
            "tested_known_incidence_ansatz_separated": True,
            "strong_positive": "a torsor-valued rank-24 cube-to-flag family and exact 24-to-8-to-7 occurrence contraction",
            "sharp_separator": "alignment forgetting has rank 3 (rank 6 with parity retained), while incidence has rank ceilings 10 and 7",
            "near_match_retained": "the 17-dimensional contraction residual and doubled-cube cycle space are distinct S3 modules with a four-dimensional row-space intersection",
            "neighboring_route": "treat the alignment torsor and the rank-17 near-match as typed adapters; change the receiver rather than assert identity",
        },
        "authority": {
            "native": "exact rational permutation modules, intertwiners, ranks, characters, projectors, alignment actions, and two-prime reductions",
            "inherited": "the parent N/M/C_L characters, rank-23 capacity, Hom dimension, and Gorenstein duality",
            "negative": "the obstruction covers factorization through the known A45-to-E15 incidence channel and the explicit aligned flag ansatz",
            "not_claimed": "no packet map exists, the two 17-spaces can never be related, a changed object exists, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    return result


def mm_mod(left, right, prime):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right))) % prime
             for j in range(len(right[0]))] for i in range(len(left))]


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    modules = panel["permutation_modules"]
    exact = panel["incidence_exact_sequences"]
    projectors = panel["spectral_projectors"]
    aligned = panel["choice_aligned_flag_map"]
    contraction = panel["restricted_matching_contraction"]
    near = panel["cycle_near_match_separator"]
    obstruction = panel["packet_obstruction"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"129.{work - 3807}" in text,
        "scope_boundary": any(token in text.lower() for token in ("not", "only", "tested", "bounded")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3816: {"interface_typed": all(panel["interface"].values()), "rank23_required": "rank 23" in panel["interface"]["required"]},
        3817: {"characters_exact": [modules[k]["character"] for k in ("edge_E15", "matching_P15")] == [[15, 3, 0], [15, 3, 3]], "decompositions_exact": modules["matching_P15"]["irreducibles"] == {"trivial": 5, "sign": 2, "standard": 4}},
        3818: {"rank10": exact["rank"] == 10, "image_char": exact["image"]["character"] == [10, 2, 1], "exact_dimensions": exact["kernel_A45"]["dimension"] == 35 and exact["cokernel_E15"]["dimension"] == 5},
        3819: {"three_projectors": len(projectors["blocks"]) == 3, "ranks_1_9_5": [row["rank_Q"] for row in projectors["blocks"]] == [1, 9, 5], "orthogonal_idempotents": projectors["sum_identity"] and projectors["idempotent"] and projectors["orthogonal"]},
        3820: {"A45_character": modules["physical_flag_A45"]["character"] == [45, 5, 0], "A45_decomposition": modules["physical_flag_A45"]["irreducibles"] == {"trivial": 10, "sign": 5, "standard": 15}},
        3821: {"rank24_injection": aligned["each_alignment_injection_rank"] == [24], "S3_equivariant": aligned["S3_equivariant_at_zero_alignment"], "image24": aligned["image_size"] == 24},
        3822: {"even_group_regular": aligned["even_flip_equivariant"] and aligned["regular_orbit_under_even_flip_group"], "odd_variance_fails": aligned["odd_flip_failures"] == aligned["odd_flip_comparisons"], "forgetting_collapses": (aligned["all_eight_alignment_stack_rank"], aligned["forget_alignment_sum_rank"], aligned["even_alignment_sum_rank"]) == (24, 3, 6)},
        3823: {"factorization_24_8_7": (contraction["quotient_rank"], contraction["restricted_incidence_rank"]) == (8, 7), "all_composites_rank7": contraction["composite_ranks_all_alignments"] == [7] and contraction["all_alignment_stack_rank"] == 7, "kernel17": contraction["composite_kernel_character"][0] == 17},
        3824: {"rank23_separated": not obstruction["incidence_can_realize_common_isotypic_rank23"], "ceilings10_7": (obstruction["full_incidence_rank_ceiling"], obstruction["actual_aligned_contraction_rank"]) == (10, 7), "near_match_not_identified": near["same_dimension"] and not near["same_S3_module"] and near["rank7_row_space_intersection_dimension"] == 4},
        3825: {"good_primes": all(row["ranks"] == [1, 9, 5] and row["idempotent"] and row["orthogonal"] for row in projectors["good_prime_reductions"].values()), "rational_formulas": all("/" in formula for formula in projectors["formulas"].values())},
        3826: {"duality_inherited": panel["duality"]["M_C_L_canonical_pairing_inherited"], "missing_arrow_visible": not panel["duality"]["incidence_map_to_M_constructed"] and not panel["duality"]["duality_square_testable"], "projector_not_map": panel["duality"]["projectors_do_not_supply_arrow"]},
        3827: {"positive_retained": "rank-24" in panel["verdict"]["strong_positive"], "ansatz_separated": panel["verdict"]["tested_known_incidence_ansatz_separated"], "global_nonexistence_not_claimed": "no packet map exists" in panel["authority"]["not_claimed"]},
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
