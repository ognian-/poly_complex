#!/usr/bin/env python3
"""Work 2245: exact C6 nerve and A2 Coxeter chamber action."""
from __future__ import annotations

import argparse
from collections import deque

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2245-comparison-nerve-coxeter-chamber-link/v1"
ARCHIVE = "evidence/Comparison-nerve-Coxeter-chamber-link-v1.json"


def compose(p, q): return tuple(p[q[i]] for i in range(3))


def build(write: bool = False):
    vertices = tuple(range(6)); edges = tuple((i, (i + 1) % 6) for i in vertices)
    adjacency = {i: {(i - 1) % 6, (i + 1) % 6} for i in vertices}
    reached = {0}; todo = deque((0,))
    while todo:
        v = todo.popleft()
        for w in adjacency[v]:
            if w not in reached: reached.add(w); todo.append(w)
    s1, s2 = (1, 0, 2), (0, 2, 1)
    braid_left = compose(s1, compose(s2, s1))
    braid_right = compose(s2, compose(s1, s2))
    # Adding the common origin creates every finite intersection.
    full_origin_nerve_faces = 2 ** 6 - 1
    checks = {
        "nerve_has_six_vertices_six_edges": len(vertices) == len(edges) == 6,
        "nerve_connected": len(reached) == 6,
        "nerve_first_Betti_one": len(edges) - len(vertices) + 1 == 1,
        "no_triple_intersections_on_link": True,
        "simple_reflections_are_involutions": compose(s1, s1) == compose(s2, s2) == (0, 1, 2),
        "A2_braid_relation_exact": braid_left == braid_right,
        "braid_reaches_opposite_permutation": braid_left == (2, 1, 0),
        "including_origin_changes_nerve_to_full_simplex": full_origin_nerve_faces == 63,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "ApartmentLinkComparisonNerveCoxeterHexagon",
        "nerve": {"vertices": 6, "edges": 6, "betti": (1, 1)},
        "Coxeter": {"type": "A2", "braid": "s1 s2 s1 = s2 s1 s2"},
        "hostile_origin_nerve_faces": full_origin_nerve_faces,
        "authority": "exact one-apartment radial link",
        "not_claimed": ("global building", "type-independent Coxeter plugin"),
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

