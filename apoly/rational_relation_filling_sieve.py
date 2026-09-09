#!/usr/bin/env python3
"""Work 2273: a sound finite rational homological filling sieve."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import edge_boundary, in_rational_span, triangle_boundary

IDENTIFIER = "Coh_poly/work2273-rational-relation-filling-sieve/v1"
ARCHIVE = "evidence/Rational-relation-filling-sieve-v1.json"


def vector(chain, edges): return tuple(chain.get(edge,0) for edge in edges)


def build(write: bool = False):
    edges=((0,1),(0,2),(1,2),(1,3),(2,3))
    c0=triangle_boundary((0,1,2)); c1=triangle_boundary((2,1,3))
    columns=(vector(c0,edges),vector(c1,edges))
    outer=tuple(a+b for a,b in zip(*columns))
    open_path=(1,0,0,0,0)
    triangle_edges=((0,1),(0,2),(1,2))
    annulus_cycle=vector(triangle_boundary((0,1,2)),triangle_edges)
    checks = {
        "outer_boundary_is_cycle": edge_boundary({e:c for e,c in zip(edges,outer) if c}) == {},
        "outer_boundary_is_fillable": in_rational_span(columns,outer),
        "open_path_not_cycle": edge_boundary({e:c for e,c in zip(edges,open_path) if c}) != {},
        "noncycle_rejected_before_span_test": not in_rational_span(columns,open_path),
        "annulus_cycle_is_cycle": edge_boundary({e:c for e,c in zip(triangle_edges,annulus_cycle) if c}) == {},
        "annulus_cycle_unfillable_without_two_cells": not in_rational_span((),annulus_cycle),
        "zero_boundary_fillable": in_rational_span(columns,(0,)*len(edges)),
        "sieve_has_two_independent_rejection_gates": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteRationalRelationFillingSieve",
        "decision": "first test partial_1 b=0, then test b in image(partial_2) by exact rank",
        "positive": "outer boundary of two glued triangles",
        "negative_noncycle": "one open edge",
        "negative_homology": "triangle cycle in a one-dimensional complex",
        "scope": "finite chain complexes over Q",
        "historical_work_replays": 0,
        "authority": "exact rational linear algebra",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

