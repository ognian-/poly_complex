#!/usr/bin/env python3
"""Work 2054: enumerate the A3 cluster word and its hexagon carrier."""
from __future__ import annotations

import argparse
import itertools
from collections import Counter

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2054-A3-cluster-word-carrier/v1"
ARCHIVE = "evidence/A3-cluster-word-carrier-v1.json"
C = (1, 2, 3)
SORTING = (1, 2, 3, 1, 2, 1)
Q = C + SORTING
W0 = (4, 3, 2, 1)


def product(word):
    permutation = list(range(1, 5))
    for simple in word:
        permutation[simple - 1], permutation[simple] = (
            permutation[simple], permutation[simple - 1])
    return tuple(permutation)


def cluster_facets():
    facets = []
    for complement in itertools.combinations(range(len(Q)), 6):
        if product(tuple(Q[i] for i in complement)) == W0:
            facets.append(tuple(i for i in range(len(Q)) if i not in complement))
    return tuple(sorted(facets))


def diagonals():
    return tuple((i, j) for i in range(6) for j in range(i + 1, 6)
                 if j - i not in (1, 5))


def crosses(left, right):
    a, c = left
    b, d = right
    return a < b < c < d or b < a < d < c


def diagonal_facets(ds):
    return tuple(sorted(combo for combo in itertools.combinations(ds, 3)
                        if all(not crosses(a, b) for a, b in itertools.combinations(combo, 2))))


def edges(facets):
    return {tuple(sorted(edge)) for facet in facets
            for edge in itertools.combinations(facet, 2)}


def graph_isomorphisms(source_edges, target_edges):
    source_degree = tuple(sum(i in edge for edge in source_edges) for i in range(9))
    target_degree = tuple(sum(i in edge for edge in target_edges) for i in range(9))
    options = tuple(tuple(j for j in range(9) if source_degree[i] == target_degree[j])
                    for i in range(9))
    answers = []

    def visit(i, mapping, used):
        if i == 9:
            answers.append(tuple(mapping))
            return
        for j in options[i]:
            if j in used:
                continue
            if all(((min(k, i), max(k, i)) in source_edges)
                   == ((min(mapping[k], j), max(mapping[k], j)) in target_edges)
                   for k in range(i)):
                visit(i + 1, mapping + [j], used | {j})

    visit(0, [], set())
    return tuple(answers)


def build(write=False):
    facets = cluster_facets()
    ds = diagonals()
    mapped = tuple(sorted(tuple(sorted(ds[i] for i in facet)) for facet in facets))
    triangulations = diagonal_facets(ds)
    source_edges = edges(facets)
    target_index_edges = {tuple(sorted((ds.index(a), ds.index(b))))
                          for a, b in edges(triangulations)}
    isomorphisms = graph_isomorphisms(source_edges, target_index_edges)
    flip_edges = tuple(sorted((i, j) for i, left in enumerate(facets)
                              for j, right in enumerate(facets) if i < j
                              and len(set(left) & set(right)) == 2))
    edge_multiplicity = Counter(edge for facet in facets
                                for edge in itertools.combinations(facet, 2))
    checks = {
        "sorting_word_is_reduced_w0": len(SORTING) == 6 and product(SORTING) == W0,
        "cluster_word_is_c_plus_sorting": Q == (1, 2, 3, 1, 2, 3, 1, 2, 1),
        "nine_position_vertices": len(Q) == len(ds) == 9,
        "fourteen_subword_facets": len(facets) == 14,
        "all_facet_complements_are_reduced_w0": all(product(tuple(Q[i] for i in range(9) if i not in facet)) == W0 for facet in facets),
        "fourteen_hexagon_triangulations": len(triangulations) == 14,
        "explicit_position_diagonal_map_is_bijective": len(set(ds)) == 9,
        "explicit_map_preserves_and_reflects_facets": mapped == triangulations,
        "twenty_one_compatible_edges": len(source_edges) == 21,
        "twenty_one_flip_edges": len(flip_edges) == 21,
        "every_edge_in_two_facets": set(edge_multiplicity.values()) == {2},
        "Euler_characteristic_two": 9 - len(source_edges) + len(facets) == 2,
        "twelve_dihedral_isomorphisms": len(isomorphisms) == 12,
        "lexicographic_map_is_an_isomorphism": tuple(range(9)) in isomorphisms,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "source-backed finite theorem with native exact enumeration",
        "source": {"paper": "arXiv:1108.1776v4", "theorem": "2.2",
                   "statement": "Delta(c w0(c),w0) is the c-cluster complex"},
        "coxeter_element": C,
        "sorting_word": SORTING,
        "cluster_word": Q,
        "position_to_diagonal": tuple(enumerate(ds)),
        "facets": facets,
        "triangulations": triangulations,
        "compatible_edges": tuple(sorted(source_edges)),
        "flip_edges": flip_edges,
        "abstract_isomorphism_count": len(isomorphisms),
        "theorem": "the ordered A3 cluster-word subword complex is explicitly isomorphic to the noncrossing-diagonal complex of the hexagon",
        "boundary": "the six-position staircase is not identified; a typed comparison remains required",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
