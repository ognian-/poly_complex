#!/usr/bin/env python3
"""Work 2221: homology of the finite three-variable flag window."""
from __future__ import annotations

import argparse
from collections import Counter, deque
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_labs import finite_flag_complex_3

IDENTIFIER = "Coh_poly/work2221-finite-coset-dimension-three/v1"
ARCHIVE = "evidence/Finite-coset-dimension-three-v1.json"


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    r = 0
    for c in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None: continue
        a[r], a[pivot] = a[pivot], a[r]
        lead = a[r][c]
        a[r] = [x / lead for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                q = a[i][c]
                a[i] = [x - q * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def build(write: bool = False):
    k = finite_flag_complex_3()
    vertices = tuple((r, c) for r in (1, 2, 3) for c in k["vertices"][r])
    edges, triangles = k["edges"], k["triangles"]
    vi, ei = {v: i for i, v in enumerate(vertices)}, {e: i for i, e in enumerate(edges)}
    b1 = [[0] * len(edges) for _ in vertices]
    for j, (a, b) in enumerate(edges):
        b1[vi[a]][j], b1[vi[b]][j] = -1, 1
    b2 = [[0] * len(triangles) for _ in edges]
    multiplicity = Counter()
    for j, t in enumerate(triangles):
        for a, b, sign in ((t[1], t[2], 1), (t[0], t[2], -1), (t[0], t[1], 1)):
            e = tuple(sorted((a, b), key=lambda v: v[0]))
            b2[ei[e]][j] = sign
            multiplicity[e] += 1
    boundary_square_zero = all(
        sum(b1[i][e] * b2[e][t] for e in range(len(edges))) == 0
        for i in range(len(vertices)) for t in range(len(triangles))
    )
    r1, r2 = rank(b1), rank(b2)
    betti = (len(vertices) - r1, len(edges) - r1 - r2, len(triangles) - r2)
    checks = {
        "f_vector_exact": (len(vertices), len(edges), len(triangles)) == (39, 92, 54),
        "Euler_characteristic_one": len(vertices) - len(edges) + len(triangles) == 1,
        "boundary_squared_zero": boundary_square_zero,
        "boundary_ranks_exact": (r1, r2) == (38, 54),
        "rationally_acyclic": betti == (1, 0, 0),
        "all_triangles_have_types_123": all(tuple(v[0] for v in t) == (1, 2, 3) for t in triangles),
        "boundary_edges_retained": sum(n == 1 for n in multiplicity.values()) == 28,
        "nonmanifold_three_triangle_edges_retained": sum(n == 3 for n in multiplicity.values()) == 6,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "exact rational homology of one finite window only",
        "f_vector": (len(vertices), len(edges), len(triangles)),
        "boundary_ranks": (r1, r2), "rational_betti": betti,
        "edge_triangle_multiplicities": dict(sorted(Counter(multiplicity.values()).items())),
        "global_claims_not_inferred": ("simple connectivity", "collapsibility", "contractibility"),
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

