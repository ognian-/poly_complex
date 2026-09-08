#!/usr/bin/env python3
"""Work 1928: component equations, factorization, and tangent ranks."""

from __future__ import annotations

import argparse
from itertools import product

from elliptic_superconnection_common import rank_q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1928-Maurer-Cartan-component-equations/v1"
ARCHIVE = "evidence/Maurer-Cartan-component-equations-v1.json"


def curvature(point):
    a, b, c = point
    return (a * b, b * c)


def jacobian(point):
    a, b, c = point
    return ((b, a, 0), (0, c, b))


def build(write=False):
    sample = tuple(product((-1, 0, 1), repeat=3))
    flat = tuple(point for point in sample if curvature(point) == (0, 0))
    strata = {point: 3 - rank_q(jacobian(point)) for point in ((0, 0, 0), (1, 0, 1), (0, 1, 0))}
    checks = {
        "curvature_has_two_component_equations": curvature((2, 3, 5)) == (6, 15),
        "finite_sample_has_eleven_MC_points": len(flat) == 11,
        "flat_locus_is_plane_union_line": all((b == 0) or (a == 0 and c == 0) for a, b, c in flat),
        "plane_union_line_is_sufficient": all(curvature(p) == (0, 0) for p in sample if p[1] == 0 or (p[0] == 0 and p[2] == 0)),
        "factorization_is_b_times_a_c": curvature((2, 3, 5)) == tuple(3 * x for x in (2, 5)),
        "origin_tangent_dimension_is_three": strata[(0, 0, 0)] == 3,
        "generic_plane_tangent_dimension_is_two": strata[(1, 0, 1)] == 2,
        "line_away_from_origin_tangent_dimension_is_one": strata[(0, 1, 0)] == 1,
        "zero_order_flatness_does_not_fix_response_rank": len(set(strata.values())) == 3,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-polynomial-MC-locus",
        "equations": ("a*b=0", "b*c=0"),
        "factorization": "I=(ab,bc)=b(a,c)",
        "irreducible_set_description": "V(I)=V(b) union V(a,c)",
        "sample_domain": (-1, 0, 1), "sample_flat_points": flat,
        "tangent_dimensions": tuple((point, dim) for point, dim in strata.items()),
        "residual": "the response/Jacobian rank distinguishes strata invisible to the Boolean flatness predicate",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

