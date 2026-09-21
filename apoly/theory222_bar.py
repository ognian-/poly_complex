#!/usr/bin/env python3
"""Corrected cap-history nerve: an exact square-zero planar bar control."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter

from theory221_fuss_partition import even_noncrossing_partitions
from theory221_planar import cap
from theory222_common import ROOT, finalize_panel, load, seal, write_json


def object_key(n, partition):
    return (n, partition)


def carrier(max_n=3):
    objects = [object_key(n, partition) for n in range(max_n + 1)
               for partition in even_noncrossing_partitions(n)]
    arrows = {}; outgoing = {obj: [] for obj in objects}
    for source in objects:
        n, partition = source
        if n == 0: continue
        for slot in range(2 * n - 1):
            lowered, loop = cap(partition, slot); target = object_key(n - 1, lowered)
            identifier = f"a{len(arrows)}"
            arrows[identifier] = {"source": source, "target": target,
                                  "slot": slot, "loop": loop}
            outgoing[source].append(identifier)
    return objects, arrows, outgoing


def atomic_paths(objects, arrows, outgoing, max_length=3):
    paths = []
    def extend(source, path):
        if path: paths.append(tuple(path))
        if len(path) == max_length: return
        current = source if not path else arrows[path[-1]]["target"]
        for arrow in outgoing[current]: extend(source, path + [arrow])
    for source in objects: extend(source, [])
    return paths


def chunks(path, count):
    if count == 1: return [(tuple(path),)]
    return [tuple(tuple(path[a:b]) for a, b in zip((0,) + cuts, cuts + (len(path),)))
            for cuts in itertools.combinations(range(1, len(path)), count - 1)
            if all(a < b for a, b in zip((0,) + cuts, cuts + (len(path),)))]


def simplex_source(simplex, arrows):
    return arrows[simplex[0][0]]["source"]


def simplex_target(simplex, arrows):
    return arrows[simplex[-1][-1]]["target"]


def face(simplex, index, arrows):
    k = len(simplex)
    if k == 1:
        return ("object", simplex_target(simplex, arrows) if index == 0 else simplex_source(simplex, arrows))
    if index == 0: return simplex[1:]
    if index == k: return simplex[:-1]
    return simplex[:index - 1] + (simplex[index - 1] + simplex[index],) + simplex[index + 1:]


def boundary(simplex, arrows):
    values = Counter()
    for index in range(len(simplex) + 1):
        values[face(simplex, index, arrows)] += (-1) ** index
    return {key: value for key, value in values.items() if value}


def sparse_square(simplex, arrows):
    values = Counter()
    for face1, coefficient1 in boundary(simplex, arrows).items():
        if face1[0] == "object": continue
        for face2, coefficient2 in boundary(face1, arrows).items():
            values[face2] += coefficient1 * coefficient2
    return {key: value for key, value in values.items() if value}


def rank_mod(matrix, prime=1000003):
    a = [[value % prime for value in row] for row in matrix]
    rows, columns = len(a), len(a[0]) if a else 0; rank = pivot = 0
    for column in range(columns):
        found = next((row for row in range(pivot, rows) if a[row][column]), None)
        if found is None: continue
        a[pivot], a[found] = a[found], a[pivot]
        inverse = pow(a[pivot][column], prime - 2, prime)
        a[pivot] = [(value * inverse) % prime for value in a[pivot]]
        for row in range(rows):
            if row != pivot and a[row][column]:
                scale = a[row][column]
                a[row] = [(x - scale * y) % prime for x, y in zip(a[row], a[pivot])]
        pivot += 1; rank += 1
        if pivot == rows: break
    return rank


def build(write=False):
    parent = load("theory221-tube-l2.json")
    objects, arrows, outgoing = carrier(); paths = atomic_paths(objects, arrows, outgoing)
    simplices = {0: [("object", obj) for obj in objects]}
    for degree in range(1, 4):
        simplices[degree] = sorted({simplex for path in paths if len(path) >= degree
                                    for simplex in chunks(path, degree)}, key=str)
    indices = {degree: {simplex: index for index, simplex in enumerate(rows)}
               for degree, rows in simplices.items()}
    matrices = {}; ranks = {}; square_failures = []
    for degree in range(1, 4):
        matrix = [[0 for _ in simplices[degree]] for _ in simplices[degree - 1]]
        for column, simplex in enumerate(simplices[degree]):
            for target, coefficient in boundary(simplex, arrows).items():
                matrix[indices[degree - 1][target]][column] += coefficient
            if degree >= 2:
                value = sparse_square(simplex, arrows)
                if value: square_failures.append((degree, simplex, value))
        matrices[degree] = matrix; ranks[degree] = rank_mod(matrix)
    homology = {degree: len(simplices[degree]) - ranks.get(degree, 0) - ranks.get(degree + 1, 0)
                for degree in range(4)}
    result = seal({
        "schema": "Theory222-cap-history-nerve-bar-complex-v1",
        "parent": parent["digest"],
        "objects": len(objects), "atomic_arrows": len(arrows), "composite_paths": len(paths),
        "chain_dimensions": {str(k): len(v) for k, v in simplices.items()},
        "boundary_ranks_mod_1000003": {str(k): v for k, v in ranks.items()},
        "homology_dimensions_mod_1000003": {str(k): v for k, v in homology.items()},
        "square_failures": square_failures,
        "construction": (
            "Take the nerve of the addressed free cap-history category. Internal faces compose "
            "whole cap histories, so the simplicial identities hold even though the alternating "
            "sum of bare cap generators from Theory221 did not square to zero."),
        "comparison": {
            "old_bare_totalizer": "d^2 nonzero from degrees two through five",
            "new_history_bar": "d^2=0 on every simplex through total cap length three",
            "residual": "the corrected chains remember cap slots, intermediate partitions, loops, and composition history",
        },
        "not_yet": ["Hilbert completion", "positive Markov trace", "closed differential",
                    "determinant-class proof", "L2 torsion"],
        "authority": "exact finite nerve and modular rank computation",
        "automatic_promotions": 0,
    })
    checks = {
        "seventeen_objects": len(objects) == 17,
        "seventy_atomic_arrows": len(arrows) == 70,
        "nontrivial_higher_simplices": len(simplices[2]) > 100 and len(simplices[3]) > 100,
        "all_boundaries_land": all(len(matrix) == len(simplices[k - 1]) for k, matrix in matrices.items()),
        "square_zero_exact": not square_failures,
        "rank_inequalities": all(ranks.get(k, 0) + ranks.get(k + 1, 0) <= len(simplices[k])
                                 for k in range(4)),
        "analytic_debts_retained": len(result["not_yet"]) == 5,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-cap-history-bar-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-bar.json", result)
        write_json(ROOT / "theory222-bar-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "chains": result["chain_dimensions"],
                      "ranks": result["boundary_ranks_mod_1000003"],
                      "homology": result["homology_dimensions_mod_1000003"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

