#!/usr/bin/env python3
"""Work 2220: a finite two-variable partial-coordinate tree."""
from __future__ import annotations

import argparse
from collections import deque
from itertools import permutations

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import add, affine_class, power, scale, variables

IDENTIFIER = "Coh_poly/work2220-finite-coset-dimension-two/v1"
ARCHIVE = "evidence/Finite-coset-dimension-two-v1.json"


def graph():
    x, y = variables(2)
    maps = (
        ("id", (x, y)),
        ("x+y2", (add(x, power(y, 2)), y)),
        ("x-y2", (add(x, scale(-1, power(y, 2))), y)),
        ("y+x2", (x, add(y, power(x, 2)))),
        ("y-x2", (x, add(y, scale(-1, power(x, 2))))),
    )
    edges = set()
    for _, mapping in maps:
        for order in permutations(range(2)):
            v1 = (1, affine_class((mapping[order[0]],)))
            v2 = (2, affine_class((mapping[order[0]], mapping[order[1]])))
            edges.add((v1, v2))
    adjacency = {}
    for a, b in edges:
        adjacency.setdefault(a, set()).add(b)
        adjacency.setdefault(b, set()).add(a)
    return maps, edges, adjacency


def distances(adjacency, source):
    out = {source: 0}
    todo = deque((source,))
    while todo:
        v = todo.popleft()
        for w in adjacency[v]:
            if w not in out:
                out[w] = out[v] + 1
                todo.append(w)
    return out


def build(write: bool = False):
    maps, edges, adjacency = graph()
    components = []
    unseen = set(adjacency)
    while unseen:
        reached = set(distances(adjacency, next(iter(unseen))))
        components.append(reached)
        unseen -= reached
    diameter = max(max(distances(adjacency, v).values()) for v in adjacency)
    leaves = tuple(v for v, neighbors in adjacency.items() if len(neighbors) == 1)
    checks = {
        "five_coordinate_systems_and_two_orders": len(maps) == 5 and len(edges) == 10,
        "eleven_quotiented_vertices": len(adjacency) == 11,
        "incidence_is_bipartite_by_type": all(a[0] == 1 and b[0] == 2 for a, b in edges),
        "finite_window_connected": len(components) == 1,
        "Euler_tree_identity": len(edges) == len(adjacency) - 1,
        "unique_paths_follow_from_connected_acyclic": len(components) == 1
            and len(edges) == len(adjacency) - 1,
        "window_has_boundary_leaves": len(leaves) == 4,
        "nontrivial_diameter": diameter >= 4,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "exact finite positive control, not a proof of the global Bass--Serre theorem",
        "vertices": len(adjacency), "edges": len(edges),
        "components": len(components), "leaves": len(leaves), "diameter": diameter,
        "source_comparison": "the full C_2 is a Bass--Serre tree",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

