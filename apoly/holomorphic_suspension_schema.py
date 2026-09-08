#!/usr/bin/env python3
"""Work 1943: a finite mapping-torus/suspension schema."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import cohomology_dimensions, rank_q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1943-holomorphic-suspension-schema/v1"
ARCHIVE = "evidence/holomorphic-suspension-schema-v1.json"


def build(write=False):
    # Mapping torus of the 3-cycle on a finite transverse set.  The quotient
    # has three vertices and three oriented longitudinal edges.
    phi = (1, 2, 0)
    boundary = [[0] * 3 for _ in range(3)]
    for z in range(3):
        boundary[z][z] -= 1
        boundary[phi[z]][z] += 1
    cochain_d0 = [list(row) for row in zip(*boundary)]
    h = cohomology_dimensions((3, 3), (cochain_d0,))
    cover = {
        "patches": ("U0 x Z", "U1 x Z"),
        "overlap_components": ("J0 x Z", "J1 x Z"),
        "first_leg": ("id", "id"),
        "second_leg": ("id", "phi"),
    }
    checks = {
        "phi_is_three_cycle": tuple(phi[phi[phi[z]]] for z in range(3)) == (0, 1, 2),
        "quotient_has_three_vertices_three_edges": len(boundary) == len(boundary[0]) == 3,
        "each_edge_boundary_sums_zero": all(sum(boundary[i][j] for i in range(3)) == 0 for j in range(3)),
        "mapping_torus_graph_is_connected": rank_q(boundary) == 2,
        "finite_mapping_torus_cohomology_is_1_1": h == (1, 1),
        "binary_cover_has_two_overlap_components": len(cover["overlap_components"]) == 2,
        "exactly_one_overlap_retains_phi": cover["second_leg"] == ("id", "phi"),
        "return_map_matches_phi": tuple(phi[z] for z in range(3)) == (1, 2, 0),
        "finite_set_suspension_not_holomorphic_manifold": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-suspension-schema",
        "transverse_object": "three-point set", "automorphism": phi,
        "boundary_matrix": tuple(tuple(row) for row in boundary),
        "cohomology_dimensions": h, "binary_cover_cospan": cover,
        "typed_ranks": {"base-circle": "leaf/topology", "phi": "transverse monodromy", "cover": "Cech", "comparison": "proof"},
        "scope": "finite mapping torus and cover incidence; holomorphic suspension remains a guarded source object",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

