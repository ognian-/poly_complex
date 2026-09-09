#!/usr/bin/env python3
"""Work 2261: audit the exact reusable finite laboratory."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import (
    angular_component, carry3, clip_excess, fixed_cone, l1, poly_add,
    poly_mul, section3, shear, to_global, transport, valued_initial, vp,
    zero_sum_panel,
)
from valuation_coset_common import compose

IDENTIFIER = "Coh_poly/work2261-valued-apartment-exact-laboratory/v1"
ARCHIVE = "evidence/Valued-apartment-exact-laboratory-v1.json"


def build(write: bool = False):
    panel = zero_sum_panel(2)
    p = {(1, 0): 1, (0, 2): 2}
    q = {(0, 0): 2, (1, 0): 1}
    minimum, leading = valued_initial(p, (1, 0))
    checks = {
        "shears_form_additive_subgroup": all(compose(shear(a), shear(b)) == shear(a + b)
            for a in range(-2, 3) for b in range(-2, 3)),
        "fixed_cone_is_nonempty": fixed_cone(4, 2),
        "three_frames_transport_exactly": all(to_global(j, transport(i, j, v)) == to_global(i, v)
            for i in range(3) for j in range(3) for v in panel),
        "transport_is_L1_isometric": all(l1(transport(i, j, a), transport(i, j, b)) == l1(a, b)
            for i in range(3) for j in range(3) for a in panel for b in panel),
        "v2_is_nontrivial": vp(8) == 3 and vp(3) == 0 and vp(1/8) == -3,
        "angular_component_exact": angular_component(12) == 1,
        "valued_Newton_tie_detected": minimum == 1 and len(leading) == 2,
        "sparse_ring_multiplication": poly_mul(p, q) == {(1, 0): 2, (2, 0): 1, (0, 2): 4, (1, 2): 2},
        "sparse_ring_cancellation": poly_add(p, {e: -c for e, c in p.items()}) == {},
        "section_carry_lives_in_isotropy": all(carry3(a, b) % 3 == 0 for a in range(3) for b in range(3)),
        "clip_excess_reconstructs": all(sum(clip_excess(r)) == r for r in range(5)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "kernel": "apoly/valued_apartment_common.py",
        "zero_sum_panel_points": len(panel),
        "sectors": ("tame polynomial charts", "rational apartment groupoid",
                    "2-adic sparse coefficients", "rational/integral chain tests"),
        "nonclaim": "no perfectoid or condensed object is implemented by this kernel",
        "historical_work_replays": 0,
        "authority": "exact dependency-light finite laboratory",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
