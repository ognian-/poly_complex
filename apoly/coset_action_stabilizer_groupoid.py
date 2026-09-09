#!/usr/bin/env python3
"""Work 2222: exact S3 action groupoid on complete flags."""
from __future__ import annotations

import argparse
from itertools import permutations

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2222-coset-action-stabilizer-groupoid/v1"
ARCHIVE = "evidence/Coset-action-stabilizer-groupoid-v1.json"


def act(p, subset): return frozenset(p[i] for i in subset)
def compose(p, q): return tuple(p[q[i]] for i in range(3))


def build(write: bool = False):
    group = tuple(permutations(range(3)))
    identity = (0, 1, 2)
    vertices = {r: tuple(frozenset(s[:r]) for s in permutations(range(3))) for r in (1, 2)}
    vertices[3] = (frozenset(range(3)),)
    vertices = {r: tuple(sorted(set(v), key=lambda x: tuple(sorted(x)))) for r, v in vertices.items()}
    chambers = tuple((frozenset((p[0],)), frozenset(p[:2]), frozenset(p)) for p in group)
    standard = (frozenset((0,)), frozenset((0, 1)), frozenset(range(3)))
    stabilizers = {r: tuple(p for p in group if act(p, standard[r - 1]) == standard[r - 1]) for r in (1, 2, 3)}
    vertex_orbits = {r: {act(p, standard[r - 1]) for p in group} for r in (1, 2, 3)}
    chamber_orbit = {tuple(act(p, s) for s in standard) for p in group}
    action_law = all(act(compose(p, q), s) == act(p, act(q, s))
                     for p in group for q in group for s in vertices[1] + vertices[2] + vertices[3])
    checks = {
        "S3_group_has_six_elements": len(group) == 6,
        "action_identity_and_composition": action_law and all(act(identity, s) == s for r in vertices for s in vertices[r]),
        "one_vertex_orbit_per_type": all(vertex_orbits[r] == set(vertices[r]) for r in (1, 2, 3)),
        "one_complete_chamber_orbit": chamber_orbit == set(chambers),
        "stabilizer_orders_exact": tuple(len(stabilizers[r]) for r in (1, 2, 3)) == (2, 2, 6),
        "orbit_stabilizer_exact": all(len(vertex_orbits[r]) * len(stabilizers[r]) == len(group) for r in (1, 2, 3)),
        "full_vertex_has_nontrivial_isotropy": len(stabilizers[3]) == 6,
        "orbit_set_forgets_groupoid_loops": len(vertices[3]) == 1 and len(stabilizers[3]) > 1,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "exact Weyl-skeleton action groupoid, not the full tame action",
        "group_order": len(group), "chambers": len(chambers),
        "vertex_counts": {str(r): len(vertices[r]) for r in vertices},
        "stabilizer_orders": {str(r): len(stabilizers[r]) for r in stabilizers},
        "orbit_sizes": {str(r): len(vertex_orbits[r]) for r in vertex_orbits},
        "lesson": "residual data may require isotropy arrows, not only orbit points",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

