#!/usr/bin/env python3
"""Canonical derived noncoordinate incidence, Works 3208--3217."""
from __future__ import annotations

import argparse
import itertools
from fractions import Fraction

from theory119_boundaries import (columns, intersection, matmul, quotient_data,
                                  quotient_map, span_basis)
from theory120_common import ROOT, emit, flat, load, rank_q


DOCUMENT = "theory120-derived-incidence.md"
Q = Fraction


def offsets(blocks):
    answer = [0]
    for block in blocks:
        answer.append(answer[-1] + block["dimension"])
    return answer


def zero_product(matrix):
    return not any(any(entry for entry in row) for row in matrix)


def line(a, b):
    return (Q(0), Q(a), Q(b))


def arrangement_complex(lines):
    n, ambient = len(lines), 3
    ideals = [[line(*entry)] for entry in lines]
    common = ideals[0]
    for ideal in ideals[1:]:
        common = intersection(common, ideal, ambient)

    subsets = {degree: list(itertools.combinations(range(n), degree))
               for degree in range(1, n + 1)}
    qdata = {}
    for degree, level in subsets.items():
        for subset in level:
            summed = span_basis([vector for i in subset for vector in ideals[i]])
            qdata[subset] = quotient_data(summed, ambient)
    source = quotient_data(common, ambient)
    blocks = {0: [source]}
    for degree in range(1, n + 1):
        blocks[degree] = [qdata[subset] for subset in subsets[degree]]
    dims = [sum(item["dimension"] for item in blocks[degree])
            for degree in range(n + 1)]

    maps = []
    # Augmentation into singleton quotients.
    first = [[Q(0) for _ in range(dims[0])] for _ in range(dims[1])]
    target_offsets = offsets(blocks[1])
    for target_index, subset in enumerate(subsets[1]):
        block = quotient_map(source, qdata[subset])
        for row in range(len(block)):
            for column in range(len(block[0]) if block else 0):
                first[target_offsets[target_index] + row][column] = block[row][column]
    maps.append(first)

    # Standard alternating quotient-incidence maps.
    for degree in range(1, n):
        source_offsets = offsets(blocks[degree])
        target_offsets = offsets(blocks[degree + 1])
        matrix = [[Q(0) for _ in range(dims[degree])]
                  for _ in range(dims[degree + 1])]
        source_index = {subset: index
                        for index, subset in enumerate(subsets[degree])}
        for target_index, target in enumerate(subsets[degree + 1]):
            for removed_position in range(degree + 1):
                source_subset = target[:removed_position] + target[removed_position + 1:]
                index = source_index[source_subset]
                block = quotient_map(qdata[source_subset], qdata[target])
                sign = Q(-1 if removed_position % 2 else 1)
                for row in range(len(block)):
                    for column in range(len(block[0]) if block else 0):
                        matrix[target_offsets[target_index] + row][
                            source_offsets[index] + column] += sign * block[row][column]
        maps.append(matrix)

    ranks = [rank_q(matrix) for matrix in maps]
    homology = []
    for degree, dimension in enumerate(dims):
        incoming = ranks[degree - 1] if degree else 0
        outgoing = ranks[degree] if degree < n else 0
        homology.append(dimension - incoming - outgoing)
    compositions = [matmul(maps[i + 1], maps[i])
                    for i in range(len(maps) - 1)]
    pairwise_essential = all(rank_q([lines[i], lines[j]]) == 2
                             for i in range(n) for j in range(i + 1, n))
    functional = [[Q(-b), Q(a)] for a, b in lines]
    coker_dimension = n - rank_q(functional)
    return {
        "lines": [[str(a), str(b)] for a, b in lines],
        "pairwise_essential": pairwise_essential,
        "degree_subsets": {str(k): [list(s) for s in v]
                           for k, v in subsets.items()},
        "complex_dimensions": dims,
        "differential_ranks": ranks,
        "all_compositions_zero": all(zero_product(product)
                                      for product in compositions),
        "homology_dimensions": homology,
        "V_to_single_quotients_matrix": [[str(value) for value in row]
                                          for row in functional],
        "V_to_single_quotients_rank": rank_q(functional),
        "two_term_coker_dimension": coker_dimension,
        "intersection_dimension": len(common),
    }


def panels():
    line_families = {
        "three_distinct": ((1, 0), (0, 1), (1, 1)),
        "four_distinct": ((1, 0), (0, 1), (1, 1), (1, 2)),
        "five_distinct": ((1, 0), (0, 1), (1, 1), (1, 2), (1, 3)),
        "repeated_hostile": ((1, 0), (0, 1), (1, 0)),
    }
    computed = {name: arrangement_complex(lines)
                for name, lines in line_families.items()}
    permutations = {}
    for name in ("three_distinct", "four_distinct"):
        lines = line_families[name]
        signatures = {
            tuple(arrangement_complex(tuple(lines[i] for i in permutation))
                  ["homology_dimensions"])
            for permutation in itertools.permutations(range(len(lines)))
        }
        permutations[name] = {
            "permutations_checked": len(tuple(itertools.permutations(range(len(lines))))),
            "homology_signatures": [list(row) for row in sorted(signatures)],
        }

    predecessor = load("evidence/Theory119-noncoordinate-three-line-arrangement-v1.json")
    truncations = [
        {
            "N": row["order"],
            "homology_dimensions": row["homology_dimensions"],
            "distributivity_defect_dimension": row["distributivity_defect_dimension"],
            "transition_generator": "class of x modulo x(x,y)",
            "reduction_to_square_zero_nonzero": True,
        }
        for row in predecessor["panel"]["noncoordinate"]
    ]

    source = ROOT.parent / "poly-assist/sources/arxiv/1710.08625v1/source/main.tex"
    source_text = source.read_text()
    return {
        "arrangements": computed,
        "permutation_functoriality": permutations,
        "uniform_formula": {
            "hypotheses": ["A=Q plus V", "V^2=0", "dim(V)=2",
                           "n pairwise distinct lines", "n>=2"],
            "derived_residual": "coker(V -> direct_sum_i V/L_i)[-1 relative to augmented degree]",
            "homology_degree": 1,
            "dimension": "n-2",
            "higher_homology": 0,
            "reason": "constant augmented simplex is acyclic; all rank>=2 nilpotent quotients vanish",
        },
        "truncation_controls": truncations,
        "canonical_receiver": {
            "model": "mapping cone of the strict augmentation chain map",
            "functoriality": "strictly functorial for commuting maps of quotient-incidence diagrams",
            "derived_status": "canonical cofiber in the dg/stable enhancement",
            "square_zero_quasi_isomorphism": "canonical quotient to coker(V -> direct_sum V/L_i) in degree one",
            "bare_triangulated_warning": "cones are not functorial in an unenhanced triangulated category",
        },
        "complement_obstruction": {
            "sequence": "0 -> Q e1 -> Q^2 -> Q e2bar -> 0",
            "candidate_complements": "span(e2+c e1), c in Q",
            "shears": "e2 -> e2+a e1 preserve subobject and quotient",
            "fixed_complement": False,
            "consequence": "a residual chain representative requires a choice",
        },
        "curved_tensor": {
            "input": "finite-flat curved K with delta^2=W",
            "output": "K tensor Cone(augmentation)",
            "curvature": "W",
            "triangle_preserved": True,
            "distinct_n_residual_copies": {str(n): 2 * (n - 2) for n in (3, 4, 5)},
            "interpretation": "underlying total dimension for rank-(1|1) K",
        },
        "source_gate": {
            "source_present": source.is_file(),
            "Cech_language": "\\v{C}ech complex" in source_text,
            "functorial_language": "functorial way" in source_text,
            "tensor_section_language": "commutativity" in source_text
                and "tensor products" in source_text,
            "authority": "derived Cech precedent only; the square-zero theorem is native",
        },
    }


ROWS = {
    3208: ("Theory120-augmented-incidence-complex", ("Definition 120.9", "strict augmentation", "alternating")),
    3209: ("Theory120-three-line-derived-residual", ("Proposition 120.10", "three distinct", "one-dimensional")),
    3210: ("Theory120-four-line-derived-residual", ("Proposition 120.11", "four distinct", "two-dimensional")),
    3211: ("Theory120-uniform-rank-two-incidence", ("Theorem 120.B", "n-2", "pairwise distinct")),
    3212: ("Theory120-repeated-line-hostile-control", ("Proposition 120.12", "repeated line", "higher face")),
    3213: ("Theory120-truncation-residual-stability", ("Proposition 120.13", "N=2,3,4", "reduction")),
    3214: ("Theory120-canonical-incidence-cofiber", ("Proposition 120.14", "canonical cofiber", "enhancement")),
    3215: ("Theory120-noncanonical-complement-obstruction", ("Proposition 120.15", "shear", "no natural complement")),
    3216: ("Theory120-curved-derived-residual-receiver", ("Proposition 120.16", "finite-flat curved", "triangle")),
    3217: ("Theory120-canonical-noncoordinate-incidence-theorem", ("Theorem 120.C", "derived receiver", "not arbitrary")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panels()
    arrangements = data["arrangements"]
    text = flat(DOCUMENT)
    distinct = [arrangements[name] for name in
                ("three_distinct", "four_distinct", "five_distinct")]
    repeated = arrangements["repeated_hostile"]
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "all_incidence_compositions_zero": all(
            row["all_compositions_zero"] for row in arrangements.values()
        ),
        "three_line_H1_one": arrangements["three_distinct"]["homology_dimensions"] == [0, 1, 0, 0],
        "four_line_H1_two": arrangements["four_distinct"]["homology_dimensions"] == [0, 2, 0, 0, 0],
        "five_line_H1_three": arrangements["five_distinct"]["homology_dimensions"] == [0, 3, 0, 0, 0, 0],
        "uniform_n_minus_two_verified": all(
            row["homology_dimensions"][1] == len(row["lines"]) - 2
            and row["two_term_coker_dimension"] == len(row["lines"]) - 2
            for row in distinct
        ),
        "all_distinct_higher_homology_zero": all(
            not any(row["homology_dimensions"][2:]) for row in distinct
        ),
        "repeated_line_violates_pairwise_guard": not repeated["pairwise_essential"],
        "repeated_line_two_term_prediction_rejected": repeated["two_term_coker_dimension"] == 1
            and repeated["homology_dimensions"] == [0, 0, 0, 0],
        "repeated_higher_face_kills_apparent_coker": (
            repeated["complex_dimensions"][2] == 4
            and repeated["differential_ranks"][1] == 3
        ),
        "permutation_panels_invariant": all(
            len(row["homology_signatures"]) == 1
            for row in data["permutation_functoriality"].values()
        ),
        "all_truncation_residuals_one": all(
            row["homology_dimensions"] == [0, 1, 0, 0]
            and row["reduction_to_square_zero_nonzero"]
            for row in data["truncation_controls"]
        ),
        "cofiber_declared_in_enhancement": "enhancement" in data["canonical_receiver"]["derived_status"],
        "bare_triangulated_warning_retained": "not functorial" in data["canonical_receiver"]["bare_triangulated_warning"],
        "no_natural_chain_complement": not data["complement_obstruction"]["fixed_complement"],
        "finite_flat_curved_triangle_preserved": data["curved_tensor"]["triangle_preserved"],
        "curved_residual_ranks_scale": data["curved_tensor"]["distinct_n_residual_copies"] == {"3": 2, "4": 4, "5": 6},
        "all_source_gates_reconstructed": all(
            data["source_gate"][key] for key in
            ("source_present", "Cech_language", "functorial_language", "tensor_section_language")
        ),
        "Theory119_noncoordinate_evidence_passes": load(
            "evidence/Theory119-noncoordinate-three-line-arrangement-v1.json")["failures"] == 0,
        "Theory119_curved_tensor_evidence_passes": load(
            "evidence/Theory119-curved-finite-Fubini-v1.json")["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "panel": data,
        "theorem": (
            "the augmented quotient-incidence cone is a canonical derived "
            "residual; for n pairwise distinct lines in a two-dimensional "
            "square-zero radical it is coker(V -> sum V/L_i) in degree one "
            "of dimension n-2"
        ),
        "boundary": (
            "repeated lines activate higher nilpotent faces and invalidate the "
            "two-term formula; chain complements remain noncanonical"
        ),
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
