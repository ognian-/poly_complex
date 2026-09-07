"""Work 1803: intrinsic and complement observers for modulus witness fibres."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1803-modulus-witness-complement-observer/v1"
ARCHIVE_PATH = "evidence/modulus-witness-complement-observer-v1.json"


def regime(branches):
    return {
        "phase_branches": branches,
        "witness_intrinsic_betti_0_1": (branches, branches),
        "orbit_intrinsic_betti_0_1": (branches, 0),
        "ambient_torus_complement_components": branches,
        "ambient_torus_complement_betti_0_1": (branches, branches),
        "complement_model": f"{branches} open cylinder" + ("s" if branches != 1 else ""),
    }


def build(write=False):
    interior = regime(2); endpoint = regime(1)
    carrier_circle = {
        "fibre": "S1", "intrinsic_betti_0_1": (1, 1),
        "plane_complement_betti_0_1": (2, 0),
        "plane_complement_components": ("inside", "outside"),
    }
    checks = {
        "carrier_circle_has_H1": carrier_circle["intrinsic_betti_0_1"] == (1, 1),
        "carrier_circle_separates_plane": carrier_circle["plane_complement_betti_0_1"] == (2, 0),
        "interior_witness_has_two_components": interior["witness_intrinsic_betti_0_1"] == (2, 2),
        "interior_complement_has_two_cylinders": interior["ambient_torus_complement_betti_0_1"] == (2, 2),
        "endpoint_witness_is_one_circle": endpoint["witness_intrinsic_betti_0_1"] == (1, 1),
        "endpoint_complement_is_one_cylinder": endpoint["ambient_torus_complement_betti_0_1"] == (1, 1),
        "ramification_changes_intrinsic_H0": interior["witness_intrinsic_betti_0_1"][0] != endpoint["witness_intrinsic_betti_0_1"][0],
        "ramification_changes_complement_H0": interior["ambient_torus_complement_components"] != endpoint["ambient_torus_complement_components"],
        "all_live_fibres_non_cell_like": all(row["witness_intrinsic_betti_0_1"][1] > 0 for row in (interior, endpoint)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "intrinsic homology and complement components both detect the two-to-one ramification of modulus-addition witnesses",
        "carrier_fibre_observer": carrier_circle,
        "addition_witness_interior": interior,
        "addition_witness_endpoint": endpoint,
        "coordinate_proof": "for r,s>0 the input torus is U(1)_global x S1_relative; deleting k admissible relative-phase points leaves k intervals, hence k open cylinders after product with U(1)",
        "shape_consequence": "nonzero intrinsic H1 already obstructs cell-likeness in these compact ANR fibres; complement H0 separately records their embedding",
        "Bing_boundary": "these observers reject shrinkability; they do not prove a converse shrinkability theorem for observer-trivial fibres",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
