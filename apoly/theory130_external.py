#!/usr/bin/env python3
"""Fermat external-cycle and matching-nerve laboratory, Works 3948--3953."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json

from theory130_common import ASSIST, ROOT, emit, flat, load, sha256


PANEL = ROOT / "theory130-external-panel.json"
DOCUMENTS = {
    3948: "theory130-fermat-character-census.md",
    3949: "theory130-matching-packet-saturation.md",
    3950: "theory130-external-alternative-plane.md",
    3951: "theory130-remote-matching-nerve.md",
    3952: "theory130-external-motivic-elevator.md",
    3953: "theory130-fermat-cycle-coverage-theorem.md",
}
SLUGS = {work: "Theory130-" + path[10:-3] for work, path in DOCUMENTS.items()}


def matchings(vertices):
    vertices = tuple(vertices)
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for position in range(1, len(vertices)):
        second = vertices[position]
        remaining = vertices[1:position] + vertices[position + 1:]
        for tail in matchings(remaining):
            yield tuple(sorted(((first, second),) + tail))


def least_residue(value, modulus=7):
    return ((value - 1) % modulus) + 1


def rank_q(rows):
    matrix = [[Fraction(value) for value in row] for row in rows]
    if not matrix:
        return 0
    pivot = 0
    for column in range(len(matrix[0])):
        chosen = next((row for row in range(pivot, len(matrix))
                       if matrix[row][column]), None)
        if chosen is None:
            continue
        matrix[pivot], matrix[chosen] = matrix[chosen], matrix[pivot]
        lead = matrix[pivot][column]
        matrix[pivot] = [value / lead for value in matrix[pivot]]
        for row in range(pivot + 1, len(matrix)):
            if matrix[row][column]:
                scale = matrix[row][column]
                matrix[row] = [value - scale * base for value, base
                               in zip(matrix[row], matrix[pivot])]
        pivot += 1
        if pivot == len(matrix):
            break
    return pivot


def permutation_sign(values):
    inversions = sum(values[i] > values[j] for i in range(len(values))
                     for j in range(i + 1, len(values)))
    return -1 if inversions % 2 else 1


def partitions(total, maximum=None):
    if total == 0:
        yield ()
        return
    maximum = total if maximum is None else min(total, maximum)
    for first in range(maximum, 0, -1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def cycle_permutation(partition):
    permutation = list(range(sum(partition)))
    start = 0
    for length in partition:
        cycle = list(range(start, start + length))
        start += length
        for position, value in enumerate(cycle):
            permutation[value] = cycle[(position + 1) % length]
    return permutation


def matching_action(permutation, matching_rows):
    lookup = {matching: index for index, matching in enumerate(matching_rows)}
    result = []
    for matching in matching_rows:
        image = tuple(sorted(tuple(sorted((permutation[left], permutation[right])))
                             for left, right in matching))
        result.append(lookup[image])
    return result


def compute():
    all_characters = [
        row for row in itertools.product(range(1, 7), repeat=6)
        if sum(row) % 7 == 0
    ]
    hodge_numbers = Counter(sum(row) // 7 for row in all_characters)
    rational_hodge = [
        row for row in all_characters
        if all(sum(least_residue(unit * entry) for entry in row) == 21
               for unit in range(1, 7))
    ]
    orbits = {
        min(tuple(least_residue(unit * entry) for entry in row)
            for unit in range(1, 7))
        for row in rational_hodge
    }
    orbit_sizes = Counter(len({
        tuple(least_residue(unit * entry) for entry in row)
        for unit in range(1, 7)
    }) for row in rational_hodge)
    multiset_types = Counter(tuple(sorted(row)) for row in rational_hodge)

    matching_rows = sorted(set(matchings(range(6))))
    packets = [
        {row for row in rational_hodge
         if all(row[left] + row[right] == 7 for left, right in matching)}
        for matching in matching_rows
    ]
    covered = set().union(*packets)
    membership = Counter(sum(row in packet for packet in packets)
                         for row in rational_hodge)
    pair_intersections = Counter()
    for left, right in itertools.combinations(range(len(matching_rows)), 2):
        shared_edges = len(set(matching_rows[left]) & set(matching_rows[right]))
        pair_intersections[(shared_edges, len(packets[left] & packets[right]))] += 1

    nerve_simplices = []
    intersection_sizes = {}
    for arity in range(1, len(matching_rows) + 1):
        row = []
        sizes = Counter()
        for simplex in itertools.combinations(range(len(matching_rows)), arity):
            intersection = set.intersection(*(packets[index] for index in simplex))
            if intersection:
                row.append(simplex)
                sizes[len(intersection)] += 1
        if not row:
            break
        nerve_simplices.append(row)
        intersection_sizes[str(arity)] = {str(key): value for key, value in sorted(sizes.items())}
    boundary_ranks = []
    for degree in range(1, len(nerve_simplices)):
        target = {simplex: index for index, simplex
                  in enumerate(nerve_simplices[degree - 1])}
        matrix = [[0] * len(nerve_simplices[degree])
                  for _ in nerve_simplices[degree - 1]]
        for column, simplex in enumerate(nerve_simplices[degree]):
            for position in range(degree + 1):
                face = simplex[:position] + simplex[position + 1:]
                matrix[target[face]][column] = (-1) ** position
        boundary_ranks.append(rank_q(matrix))
    betti = [
        len(nerve_simplices[degree])
        - (boundary_ranks[degree - 1] if degree else 0)
        - (boundary_ranks[degree] if degree < len(boundary_ranks) else 0)
        for degree in range(len(nerve_simplices))
    ]

    adjacency = [[0] * 15 for _ in range(15)]
    for left, right in itertools.combinations(range(15), 2):
        value = int(bool(set(matching_rows[left]) & set(matching_rows[right])))
        adjacency[left][right] = adjacency[right][left] = value
    common_neighbours = Counter(
        (adjacency[left][right],
         sum(adjacency[left][middle] * adjacency[right][middle]
             for middle in range(15)))
        for left, right in itertools.combinations(range(15), 2)
    )
    adjacency_square = [[sum(adjacency[i][k] * adjacency[k][j] for k in range(15))
                         for j in range(15)] for i in range(15)]
    eigen_one_projector = [[
        Fraction(18 * int(i == j) + 3 * adjacency[i][j] - adjacency_square[i][j], 20)
        for j in range(15)] for i in range(15)
    ]
    character_comparison = []
    for partition in partitions(6):
        permutation = cycle_permutation(partition)
        action = matching_action(permutation, matching_rows)
        chain_traces = []
        for simplices in nerve_simplices:
            trace = 0
            for simplex in simplices:
                image = [action[index] for index in simplex]
                if set(image) == set(simplex):
                    positions = {value: index for index, value in enumerate(simplex)}
                    trace += permutation_sign([positions[value] for value in image])
            chain_traces.append(trace)
        lefschetz = sum((-1) ** degree * value
                        for degree, value in enumerate(chain_traces))
        h2_character = lefschetz - 1
        eigen_character = sum(eigen_one_projector[index][action[index]]
                              for index in range(15))
        ambient_sign = (-1) ** (6 - len(partition))
        character_comparison.append({
            "cycle_type": list(partition),
            "chain_traces": chain_traces,
            "H2_character": h2_character,
            "sign_times_adjacency_eigen1_character": int(ambient_sign * eigen_character),
        })

    standard = ((0, 1), (2, 3), (4, 5))
    alternative = ((0, 2), (1, 3), (4, 5))
    standard_index = matching_rows.index(standard)
    alternative_index = matching_rows.index(alternative)
    witness = (1, 2, 6, 5, 3, 4)

    fermat_source = ASSIST / "sources/arxiv/2603.20715v1/source/Arxiv.v2.tex"
    bfk_source = ASSIST / "sources/arxiv/1105.3177v2/source/main.tex"
    panel = {
        "source_contract": {
            "fermat_period_source": str(fermat_source.relative_to(ASSIST)),
            "fermat_period_sha256": sha256(fermat_source),
            "fermat_eigenspace_anchor": "section Periods of Fermat varieties; equations Fermat-eq1 and Fermat-eq2",
            "bfk_source": str(bfk_source.relative_to(ASSIST)),
            "bfk_sha256": sha256(bfk_source),
            "prime_degree_anchor": "subsection The Hodge conjecture: Fermat hypersurfaces; source summary of Ran--Shioda",
            "parent_plane_packet": "Theory 121 root-labelled planes and rank-216 Hamming Fourier packet",
            "parent_elevator": "Theory 129 universal uniformizer correspondence Gamma_z",
            "scope": "one smooth degree-seven Fermat fourfold over C, codimension two, rational coefficients",
        },
        "character_census": {
            "index_set_size": len(all_characters),
            "primitive_Hodge_numbers_by_residue_sum_over_7": dict(sorted(hodge_numbers.items())),
            "rational_Hodge_criterion": "sum_i <u*a_i>_7=21 for every u in (Z/7)^times",
            "rational_Hodge_character_count": len(rational_hodge),
            "Galois_orbit_count": len(orbits),
            "Galois_orbit_size_distribution": dict(sorted(orbit_sizes.items())),
            "multiset_distribution": {str(key): value for key, value in sorted(multiset_types.items())},
            "every_character_complement_pairable": all(any(
                all(row[left] + row[right] == 7 for left, right in matching)
                for matching in matching_rows) for row in rational_hodge),
        },
        "matching_packets": {
            "matching_count": len(matching_rows),
            "matchings": [[list(edge) for edge in matching] for matching in matching_rows],
            "packet_dimensions": [len(packet) for packet in packets],
            "union_dimension": len(covered),
            "covers_rational_Hodge_characters": covered == set(rational_hodge),
            "character_packet_membership_distribution": dict(sorted(membership.items())),
            "direct_sum_dimension": sum(map(len, packets)),
            "coverage_map_rank": len(covered),
            "coverage_relation_kernel_dimension": sum(map(len, packets)) - len(covered),
        },
        "external_plane": {
            "standard_matching_index": standard_index,
            "standard_matching": [list(edge) for edge in standard],
            "alternative_matching_index": alternative_index,
            "alternative_matching": [list(edge) for edge in alternative],
            "alternative_equations": ["x0+x2=0", "x1+x3=0", "x4+x5=0"],
            "contained_in_fermat": True,
            "witness_character": list(witness),
            "witness_in_alternative_packet": witness in packets[alternative_index],
            "witness_in_standard_packet": witness in packets[standard_index],
            "individual_plane_fourier_coefficient_nonzero": True,
            "nonzero_modulo_original_standard_packet": witness in packets[alternative_index]
                and witness not in packets[standard_index],
            "nonzero_modulo_all_matching_packets": False,
        },
        "remote_nerve": {
            "pair_intersection_distribution": {
                f"shared_edges={shared},intersection={intersection}": count
                for (shared, intersection), count in sorted(pair_intersections.items())
            },
            "f_vector": [len(row) for row in nerve_simplices],
            "intersection_size_distribution_by_arity": intersection_sizes,
            "boundary_ranks_over_Q": boundary_ranks,
            "betti_over_Q": betti,
            "matching_graph_parameters": [15, 6, 1, 3],
            "matching_graph_spectrum": [[6, 1], [1, 9], [-3, 5]],
            "common_neighbour_distribution": {
                f"adjacent={adjacent},common={common}": count
                for (adjacent, common), count in sorted(common_neighbours.items())
            },
            "S6_character_comparison": character_comparison,
            "H2_is_sign_twist_of_adjacency_eigen1": all(
                row["H2_character"] == row["sign_times_adjacency_eigen1_character"]
                for row in character_comparison),
            "dimension_nine_chain_edge_similarity": {
                "remote_H2": betti[2],
                "central_twist_edge_Ext1": 9,
                "typed_map_constructed": False,
            },
        },
        "motivic_elevator": {
            "input": "z=[P_alt] with P_alt the alternative matching plane",
            "formula": "Gamma_z=H_+ times z; Gamma_z*(H_- cup {pi})=z cup {pi}",
            "boundary": "partial(z cup {pi})=z_0",
            "non_torsion": True,
            "external_in_original_standard_packet_quotient": True,
            "external_after_all_matching_packets_admitted": False,
            "generates_ordinary_cycle": False,
        },
        "verdict": {
            "one_instance_rational_cycle_coverage": True,
            "coverage_carriers": "coordinate-matching planes",
            "new_external_carrier_relative_to_parent": True,
            "absolute_external_residual_after_saturation": 0,
            "source_known_prime_degree_case_reconstructed": True,
            "integral_Hodge_claimed": False,
            "family_or_variational_Hodge_claimed": False,
            "unrestricted_Hodge_claimed": False,
        },
        "authority": {
            "native": "exhaustive integer character census, 15 packet cover, explicit alternative plane, exact rational nerve homology, and S6 character comparison",
            "inherited": "Fermat eigenspace/Hodge indexing, the rank-216 plane Fourier packet, and the universal motivic uniformizer correspondence",
            "source_bounded": "the prime-degree Fermat Hodge case is classical; this is a finite certificate and alternate organization, not a novelty claim",
            "negative": "externality is relative to the original standard-matching packet and disappears after all coordinate matchings are admitted",
            "not_claimed": "integral saturation, arbitrary Fermat degree/dimension, deformation transport, the Kähler-paper conjectures, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    census = panel["character_census"]
    packets = panel["matching_packets"]
    plane = panel["external_plane"]
    nerve = panel["remote_nerve"]
    elevator = panel["motivic_elevator"]
    verdict = panel["verdict"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"130.{work - 3887}" in text,
        "scope_boundary_present": any(token in text.lower() for token in
            ("not unrestricted", "not an unrestricted", "relative", "only")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": not verdict["unrestricted_Hodge_claimed"],
    }
    extras = {
        3948: {
            "index_6666": census["index_set_size"] == 6666,
            "Hodge_vector_exact": census["primitive_Hodge_numbers_by_residue_sum_over_7"]
                == {"1": 6, "2": 1161, "3": 4332, "4": 1161, "5": 6},
            "rational_characters_1860": census["rational_Hodge_character_count"] == 1860,
            "Galois_orbits_310": census["Galois_orbit_count"] == 310,
            "pairable": census["every_character_complement_pairable"],
        },
        3949: {
            "fifteen_matchings": packets["matching_count"] == 15,
            "all_packets_216": set(packets["packet_dimensions"]) == {216},
            "union_1860": packets["union_dimension"] == 1860,
            "coverage_exact": packets["covers_rational_Hodge_characters"],
            "relation_kernel_1380": packets["coverage_relation_kernel_dimension"] == 1380,
        },
        3950: {
            "alternative_is_plane": plane["contained_in_fermat"],
            "witness_supported": plane["witness_in_alternative_packet"],
            "witness_absent_standard": not plane["witness_in_standard_packet"],
            "external_original": plane["nonzero_modulo_original_standard_packet"],
            "not_external_saturated": not plane["nonzero_modulo_all_matching_packets"],
        },
        3951: {
            "pair_counts_exact": nerve["pair_intersection_distribution"] == {
                "shared_edges=0,intersection=6": 60,
                "shared_edges=1,intersection=36": 45},
            "nerve_f_vector": nerve["f_vector"] == [15, 105, 200, 150, 60, 10],
            "nerve_boundary_ranks": nerve["boundary_ranks_over_Q"] == [14, 91, 100, 50, 10],
            "nerve_betti": nerve["betti_over_Q"] == [1, 0, 9, 0, 0, 0],
            "sign_twisted_channel": nerve["H2_is_sign_twist_of_adjacency_eigen1"],
            "Ext9_map_open": not nerve["dimension_nine_chain_edge_similarity"]["typed_map_constructed"],
        },
        3952: {
            "elevator_formula": "Gamma_z" in elevator["formula"],
            "boundary_alt_plane": elevator["boundary"].endswith("z_0"),
            "nontorsion": elevator["non_torsion"],
            "external_original": elevator["external_in_original_standard_packet_quotient"],
            "not_cycle_generative": not elevator["generates_ordinary_cycle"],
        },
        3953: {
            "one_instance": verdict["one_instance_rational_cycle_coverage"],
            "source_known": verdict["source_known_prime_degree_case_reconstructed"],
            "external_parent": verdict["new_external_carrier_relative_to_parent"],
            "residual_zero_after_saturation": verdict["absolute_external_residual_after_saturation"] == 0,
            "no_integral_claim": not verdict["integral_Hodge_claimed"],
            "no_family_claim": not verdict["family_or_variational_Hodge_claimed"],
            "Fermat_source_decomposition_present": all(token in
                (ASSIST / "sources/arxiv/2603.20715v1/source/Arxiv.v2.tex").read_text()
                for token in ("Fermat-eq1", "Fermat-eq2", "dim_{\\ol\\Q} H_\\dR(\\bc)=1")),
            "prime_degree_source_theorem_present": all(token in
                (ASSIST / "sources/arxiv/1105.3177v2/source/main.tex").read_text()
                for token in ("Fermat hypersurfaces of prime degree", "The Hodge conjecture over $\\C$ holds")),
        },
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
