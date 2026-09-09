#!/usr/bin/env python3
"""Work 2346: smoke-test the exact common laboratory."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import (
    c4_independent_matchings, finite_delta, finite_delta_preimage,
    identity2, q8_trivial_orbit, q8_weak_descent_objects,
    ramified_elements, ramified_mul, relative_sm_facets,
    sign_local_system_boundary, square_face_poset,
    order_complex_from_covers, covariant_coboundary, zero2,
)
from witt_cech_strong_morse_common import betti_mod2, cycle_facets, path_facets

IDENTIFIER = "Coh_poly/work2346-relative-strategy-exact-laboratory/v1"
ARCHIVE = "evidence/Relative-strategy-exact-laboratory-v1.json"


def build(write=False):
    orders, independent = c4_independent_matchings()
    relative = relative_sm_facets(path_facets(4), ((0,),))
    cells, covers = square_face_poset()
    square_order = order_complex_from_covers(cells, covers)
    target = (1, 2, 5, 7)
    preimage = finite_delta_preimage(target)
    checks = {
        "independent_C4_uses_24_orders": len(orders) == 24,
        "independent_C4_has_12_nonempty_outputs": len([m for m in independent if m]) == 12,
        "relative_P4_loop_visible": betti_mod2(relative) == (1, 1, 0, 0),
        "square_order_complex_has_eight_triangles": len(square_order) == 8,
        "BQ8_has_64_weak_objects": len(q8_weak_descent_objects()) == 64,
        "BQ8_trivial_orbit_has_64_objects": len(q8_trivial_orbit()) == 64,
        "sign_local_system_boundary_minus_two": sign_local_system_boundary() == -2,
        "finite_Delta_constructor_works": finite_delta(preimage) == target,
        "ramified_level_six_has_64_elements": len(ramified_elements(6)) == 64,
        "ramified_pi_squared_is_two": ramified_mul((0, 1), (0, 1), 6) == (2, 0),
        "flat_identity_coboundary_zero": covariant_coboundary(identity2(), identity2(), identity2(), identity2(), identity2(), identity2()) == zero2(),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "engines": ("independent graph C4", "relative fixed-boundary SM", "order complex",
                    "BQ8 Cech groupoid", "twisted totalization", "finite inverse tower",
                    "Eisenstein coefficient tower", "rank-two connection tensors"),
        "arithmetic": "exact integers and fractions only",
        "historical_artifact_replays": 0,
        "authority": "exact finite laboratory smoke test",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
