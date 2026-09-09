#!/usr/bin/env python3
"""Work 2271: glue two oriented relation disks along a common edge."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import chain_add, edge_boundary, triangle_boundary

IDENTIFIER = "Coh_poly/work2271-overlapping-relation-disks/v1"
ARCHIVE = "evidence/Overlapping-relation-disks-v1.json"


def build(write: bool = False):
    left = triangle_boundary((0,1,2))
    right = triangle_boundary((2,1,3))
    glued = chain_add(left, right)
    checks = {
        "left_boundary_is_cycle": edge_boundary(left) == {},
        "right_boundary_is_cycle": edge_boundary(right) == {},
        "shared_edge_opposite_orientation": left[(1,2)] == 1 and right[(1,2)] == -1,
        "shared_edge_cancels": (1,2) not in glued,
        "outer_boundary_has_four_edges": len(glued) == 4,
        "glued_boundary_is_cycle": edge_boundary(glued) == {},
        "boundary_squared_zero": all(edge_boundary(row) == {} for row in (left,right,glued)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "TwoRelationDiskOrientedGluing",
        "left_disk": "[0,1,2]", "right_disk": "[2,1,3]",
        "shared_path": "[1,2] with opposite induced orientations",
        "glued_boundary": tuple(sorted(glued.items())),
        "meaning": "a shared proof path cancels only after its attachment orientation is retained",
        "historical_work_replays": 0,
        "authority": "exact integral chain calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

