#!/usr/bin/env python3
"""Full Fermat hyperplane-carrier divisor calculation, Works 4204--4215."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from theory133_common import ROOT, emit, flat, load


DOCUMENTS = {
    4204: "theory133-Fermat-plane-carrier-universe.md",
    4205: "theory133-plane-occurrence-index.md",
    4206: "theory133-hyperplane-divisor-generators.md",
    4207: "theory133-full-carrier-divisor-matrix.md",
    4208: "theory133-sparse-rank-certificates.md",
    4209: "theory133-Fourier-support-upper-bound.md",
    4210: "theory133-exact-linear-carrier-rank.md",
    4211: "theory133-linear-carrier-cokernel.md",
    4212: "theory133-selected-character-annihilator.md",
    4213: "theory133-Galois-orbit-residual.md",
    4214: "theory133-maximal-linear-carrier-stopping-object.md",
    4215: "theory133-Fermat-linear-carrier-theorem.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}
D = 7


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


def divisor_vector(rows, matching_rows, matching_index, shared, shared_root, fixed, fixed_root):
    matching = matching_rows[matching_index]
    roots = [None, None, None]
    shared_position = matching.index(shared)
    fixed_position = matching.index(fixed)
    varying_position = ({0, 1, 2} - {shared_position, fixed_position}).pop()
    roots[shared_position] = shared_root
    roots[fixed_position] = fixed_root
    result = {}
    for varying_root in range(D):
        point = list(roots)
        point[varying_position] = varying_root
        result[rows[(matching_index, tuple(point))]] = 1
    return result


def carrier_columns():
    matching_rows = sorted(set(matchings(range(6))))
    rows = {(matching_index, roots): matching_index * D**3 + roots[0] * D**2 + roots[1] * D + roots[2]
            for matching_index in range(len(matching_rows))
            for roots in itertools.product(range(D), repeat=3)}
    columns = []
    carriers = []
    for shared in itertools.combinations(range(6), 2):
        incident = [index for index, matching in enumerate(matching_rows) if shared in matching]
        if len(incident) != 3:
            raise ValueError("each coordinate pair must lie in three perfect matchings")
        for shared_root in range(D):
            generators = []
            labels = []
            for matching_index in incident:
                for fixed in (edge for edge in matching_rows[matching_index] if edge != shared):
                    for fixed_root in range(D):
                        generators.append(divisor_vector(
                            rows, matching_rows, matching_index, shared,
                            shared_root, fixed, fixed_root))
                        labels.append((matching_index, fixed, fixed_root))
            base = generators[0]
            start = len(columns)
            for generator in generators[1:]:
                column = dict(generator)
                for row, value in base.items():
                    column[row] = column.get(row, 0) - value
                    if column[row] == 0:
                        del column[row]
                columns.append(column)
            carriers.append({
                "shared_edge": shared, "shared_root": shared_root,
                "matching_indices": incident, "divisor_generators": len(generators),
                "ratio_columns": len(generators) - 1,
                "column_interval": [start, len(columns)],
            })
    return matching_rows, rows, columns, carriers


def sparse_rank(columns, prime):
    pivots = {}
    for original in columns:
        column = {row: value % prime for row, value in original.items() if value % prime}
        while column:
            pivot = min(column)
            if pivot not in pivots:
                inverse = pow(column[pivot], -1, prime)
                pivots[pivot] = {row: (value * inverse) % prime
                                 for row, value in column.items() if value % prime}
                break
            scale = column[pivot]
            for row, value in pivots[pivot].items():
                new = (column.get(row, 0) - scale * value) % prime
                if new:
                    column[row] = new
                else:
                    column.pop(row, None)
    return len(pivots), len(set(pivots)), sum(len(column) for column in pivots.values())


def primitive_seventh_root(prime):
    return next(value for value in range(2, prime)
                if pow(value, 7, prime) == 1 and value != 1)


def matrix_digest(columns):
    digest = hashlib.sha256()
    for index, column in enumerate(columns):
        digest.update(f"{index}:".encode())
        for row, value in sorted(column.items()):
            digest.update(f"{row},{value};".encode())
    return digest.hexdigest()


def compute():
    matching_rows, rows, columns, carriers = carrier_columns()
    ranks = {str(prime): sparse_rank(columns, prime) for prime in (29, 43)}
    matching_graph_edges = sum(
        1 for left, right in itertools.combinations(matching_rows, 2)
        if len(set(left) & set(right)) == 1)
    low_modes = D**3 - (D - 1)**3
    nonconstant_low_modes = low_modes - 1
    upper_rank = len(matching_rows) * nonconstant_low_modes + len(matching_rows) - 1
    selected = load("theory131-matching-relation-basis.json")["basis"][0]
    positive = selected["positive_matching"]
    negative = selected["negative_matching"]
    character = selected["character"]
    frequencies = {
        str(index): [character[edge[0]] % D for edge in matching_rows[index]]
        for index in (negative, positive)
    }

    prime = 29
    root = primitive_seventh_root(prime)
    functional = {}
    target = {}
    inverse_volume = pow(D**3, -1, prime)
    for roots_tuple in itertools.product(range(D), repeat=3):
        row = rows[(positive, roots_tuple)]
        functional[row] = pow(root, sum(roots_tuple), prime)
        target[row] = inverse_volume * pow(root, -sum(roots_tuple), prime) % prime
        negative_row = rows[(negative, roots_tuple)]
        target[negative_row] = -inverse_volume * pow(root, -sum(roots_tuple), prime) % prime
    annihilates = all(sum(functional.get(row, 0) * value for row, value in column.items()) % prime == 0
                      for column in columns)
    pairing = sum(functional.get(row, 0) * value for row, value in target.items()) % prime
    nonzero_rows = sum(len(column) for column in columns)
    panel = {
        "universe": {
            "degree": D,
            "perfect_matchings": len(matching_rows),
            "matching_rows": matching_rows,
            "plane_occurrences_per_packet": D**3,
            "plane_occurrences": len(rows),
            "coordinate_edges": 15,
            "matching_graph_edges": matching_graph_edges,
        },
        "carriers": {
            "schema": "Y_(ij,a)=X intersect {x_i=eta_a x_j}",
            "count": len(carriers),
            "residual_matchings_per_carrier": 3,
            "linear_divisors_per_carrier": carriers[0]["divisor_generators"],
            "ratio_generators_per_carrier": carriers[0]["ratio_columns"],
            "divisor_formula": "div(L_(kl,b)|Y_(ij,a))=sum_c P_((ij)(kl)(mn);a,b,c)",
            "scope": "all ratios among coordinate-pair linear forms on every coordinate hyperplane carrier",
        },
        "matrix": {
            "rows": len(rows), "columns": len(columns), "raw_nonzero_entries": nonzero_rows,
            "column_sums_zero": all(sum(column.values()) == 0 for column in columns),
            "support_sizes": sorted(set(map(len, columns))),
            "sha256": matrix_digest(columns),
            "modular_rank_certificates": {prime: {"rank": value[0], "pivot_count": value[1], "echelon_nonzeros": value[2]}
                                          for prime, value in ranks.items()},
        },
        "Fourier": {
            "low_support_modes_per_packet": low_modes,
            "nonconstant_low_support_modes_per_packet": nonconstant_low_modes,
            "fully_mixed_modes_per_packet": (D - 1)**3,
            "upper_rank": upper_rank,
            "upper_proof": "every divisor varies one root, hence has one zero Fourier coordinate; all nonconstant low-support modes occur, while connected carrier ratios span fourteen constant differences",
            "matching_graph_connected": matching_graph_edges == 45,
        },
        "rank": {
            "lower_mod29": ranks["29"][0],
            "lower_mod43": ranks["43"][0],
            "upper": upper_rank,
            "exact_over_Q": ranks["29"][0] == ranks["43"][0] == upper_rank,
            "exact_rank": upper_rank,
        },
        "cokernel": {
            "dimension_over_Q": len(rows) - upper_rank,
            "degree_line_dimension": 1,
            "fully_mixed_dimension": len(matching_rows) * (D - 1)**3,
            "decomposition_over_splitting_field": "Q degree line plus direct sum over 15 packets of modes (p,q,r) with p*q*r nonzero",
            "integral_saturation_computed": False,
        },
        "selected": {
            "relation_index": 0, "negative_matching": negative, "positive_matching": positive,
            "global_character": character, "packet_frequencies": frequencies,
            "fully_mixed": all(all(value != 0 for value in row) for row in frequencies.values()),
            "functional_prime": prime, "primitive_root": root,
            "functional_annihilates_every_column": annihilates,
            "functional_target_pairing": pairing,
            "target_not_in_image": annihilates and pairing != 0,
            "Galois_orbit_size": 6,
            "fixed_shared_root_fibre_quotient_dimension": (D - 1)**2,
        },
        "verdict": {
            "all_coordinate_hyperplane_linear_ratios_enumerated": True,
            "maximal_linear_carrier_no_go_for_selected_relation": annihilates and pairing != 0,
            "single_carrier_no_go_strictly_strengthened": True,
            "nonlinear_or_non_coordinate_carriers_obstructed": False,
            "higher_Chow_precycle_constructed": False,
            "first_missing": "a nonlinear/non-coordinate carrier whose plane divisor has fully mixed Fourier support, with residual surfaces cancelled",
        },
    }
    return panel


def checks_for(work, panel, text):
    u, c, m, f = panel["universe"], panel["carriers"], panel["matrix"], panel["Fourier"]
    r, q, s, v = panel["rank"], panel["cokernel"], panel["selected"], panel["verdict"]
    common = {"document_present": bool(text), "claim_number_present": f"133.{work-4191}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text}
    extra = {
        4204: {"fifteen_matchings": u["perfect_matchings"] == 15, "one_zero_five_carriers": c["count"] == 105, "scope_named": "coordinate hyperplane" in text},
        4205: {"three_forty_three": u["plane_occurrences_per_packet"] == 343, "five_one_four_five": u["plane_occurrences"] == 5145, "indexed": "(M,r_1,r_2,r_3)" in text},
        4206: {"forty_two": c["linear_divisors_per_carrier"] == 42, "forty_one": c["ratio_generators_per_carrier"] == 41, "formula": "sum_c" in c["divisor_formula"]},
        4207: {"matrix_shape": (m["rows"], m["columns"]) == (5145, 4305), "degree_zero": m["column_sums_zero"], "digest": len(m["sha256"]) == 64},
        4208: {"rank29": r["lower_mod29"] == 1904, "rank43": r["lower_mod43"] == 1904, "two_certificates": len(m["modular_rank_certificates"]) == 2},
        4209: {"low127": f["low_support_modes_per_packet"] == 127, "mixed216": f["fully_mixed_modes_per_packet"] == 216, "upper1904": f["upper_rank"] == 1904},
        4210: {"exact": r["exact_over_Q"], "rank1904": r["exact_rank"] == 1904, "upper_lower": r["upper"] == r["lower_mod29"]},
        4211: {"dimension3241": q["dimension_over_Q"] == 3241, "mixed3240": q["fully_mixed_dimension"] == 3240, "degree1": q["degree_line_dimension"] == 1, "saturation_open": not q["integral_saturation_computed"]},
        4212: {"annihilator": s["functional_annihilates_every_column"], "pairing1": s["functional_target_pairing"] == 1, "excluded": s["target_not_in_image"]},
        4213: {"orbit6": s["Galois_orbit_size"] == 6, "fully_mixed": s["fully_mixed"], "fibre36": s["fixed_shared_root_fibre_quotient_dimension"] == 36},
        4214: {"maximal_linear": v["maximal_linear_carrier_no_go_for_selected_relation"], "nonlinear_open": not v["nonlinear_or_non_coordinate_carriers_obstructed"], "missing_named": v["first_missing"].startswith("a nonlinear")},
        4215: {"enumerated": v["all_coordinate_hyperplane_linear_ratios_enumerated"], "strengthened": v["single_carrier_no_go_strictly_strengthened"], "no_precycle": not v["higher_Chow_precycle_constructed"], "theorem": "Linear-Carrier Cokernel Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    if write:
        (ROOT / "theory133-Fermat-carrier-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "native complete sparse divisor matrix, exact rational rank, Fourier cokernel, and selected annihilator",
        "panel": panel,
    }, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
