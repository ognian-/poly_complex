#!/usr/bin/env python3
"""Work 2219: exact finite partial-coordinate coset window."""
from __future__ import annotations

import argparse
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import add, affine_class, scale, variables
from valuation_coset_labs import finite_flag_complex_3, map_is_inverse, tame_coordinate_maps_3

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2219-finite-partial-coordinate-coset/v1"
ARCHIVE = "evidence/Finite-partial-coordinate-coset-v1.json"


def build(write: bool = False):
    complex_ = finite_flag_complex_3()
    maps = tame_coordinate_maps_3()
    x, y, z = variables(3)
    original = (x, y, z)
    affine_changed = (add({(0, 0, 0): 3}, scale(2, x), scale(-1, y)),
                      add(x, y), z)
    triangle_types = tuple(
        tuple(vertex[0] for vertex in triangle)
        for triangle in complex_["triangles"]
    )
    checks = {
        "nine_declared_tame_coordinate_systems": len(maps) == 9,
        "all_declared_inverse_pairs_exact": all(map_is_inverse(f, inv) for _, f, inv in maps),
        "all_six_orders_per_coordinate_system": len(complex_["flags"]) == 9 * 6,
        "all_three_vertex_types_nonempty": all(complex_["vertices"][r] for r in (1, 2, 3)),
        "every_triangle_is_typed_123": all(types == (1, 2, 3) for types in triangle_types),
        "partial_vertex_duplicates_really_quotiented":
            sum(len(complex_["vertices"][r]) for r in (1, 2, 3))
            < 3 * len(complex_["flags"]),
        "affine_output_change_preserves_full_class": affine_class(original) == affine_class(affine_changed),
        "rank_one_and_rank_two_are_not_conflated": set(complex_["vertices"][1]).isdisjoint(complex_["vertices"][2]),
        "incidence_is_witnessed_not_scored": len(complex_["edges"]) > 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "model": "bounded genuine tame coordinate systems modulo rational affine output span",
        "authority": "exact finite witness; not a quotient or exhaustion of the source complex",
        "coordinate_systems": tuple(name for name, _, _ in maps),
        "raw_flags": len(complex_["flags"]),
        "vertex_counts": {str(r): len(complex_["vertices"][r]) for r in (1, 2, 3)},
        "edge_count": len(complex_["edges"]),
        "triangle_count": len(complex_["triangles"]),
        "rank_semantics": "partial-coordinate length",
        "representative_semantics": "affine gauge",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
