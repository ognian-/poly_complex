#!/usr/bin/env python3
"""Work 2235: exact link-girth controls for unit square complexes."""
from __future__ import annotations

import argparse
from collections import deque

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2235-square-link-curvature-controls/v1"
ARCHIVE = "evidence/Square-link-curvature-controls-v1.json"


def girth(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for a, b in edges: adjacency[a].add(b); adjacency[b].add(a)
    best = None
    for start in vertices:
        distance, parent = {start: 0}, {start: None}
        todo = deque((start,))
        while todo:
            v = todo.popleft()
            for w in adjacency[v]:
                if w not in distance:
                    distance[w], parent[w] = distance[v] + 1, v; todo.append(w)
                elif parent[v] != w:
                    length = distance[v] + distance[w] + 1
                    best = length if best is None else min(best, length)
    return best


def build(write: bool = False):
    links = {
        "tree": ((0, 1, 2, 3), ((0, 1), (1, 2), (1, 3))),
        "square": ((0, 1, 2, 3), ((0, 1), (1, 2), (2, 3), (3, 0))),
        "triangle": ((0, 1, 2), ((0, 1), (1, 2), (2, 0))),
    }
    girths = {name: girth(*data) for name, data in links.items()}
    passes = {name: g is None or g >= 4 for name, g in girths.items()}
    checks = {
        "tree_link_has_no_cycle": girths["tree"] is None,
        "square_link_girth_four": girths["square"] == 4,
        "triangle_link_girth_three": girths["triangle"] == 3,
        "tree_and_square_pass_local_threshold": passes["tree"] and passes["square"],
        "triangle_fails_local_threshold": not passes["triangle"],
        "three_cycle_length_below_2pi": 3 * 1 < 4,
        "four_cycle_length_equals_2pi": 4 * 1 == 4,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteUnitSquareLinkControls",
        "edge_length": "pi/2", "girths": girths, "local_pass": passes,
        "authority": "exact local link controls only",
        "not_inferred": ("simple connectivity", "global CAT(0)", "hyperbolicity"),
        "source_scope_retained": "orthogonal dimension four, algebraically closed characteristic zero",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

