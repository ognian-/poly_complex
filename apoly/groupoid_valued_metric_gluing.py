#!/usr/bin/env python3
"""Work 2267: glue three finite rational apartments by an isometric groupoid."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import l1, to_global, transport, zero_sum_panel

IDENTIFIER = "Coh_poly/work2267-groupoid-valued-metric-gluing/v1"
ARCHIVE = "evidence/Groupoid-valued-metric-gluing-v1.json"


def build(write: bool = False):
    panel = zero_sum_panel(2)
    objects = tuple((chart, point) for chart in range(3) for point in panel)
    arrows = tuple((i, j, point, transport(i, j, point))
                   for point in panel for i in range(3) for j in range(3))
    checks = {
        "three_finite_apartments": len(objects) == 3 * len(panel),
        "all_transition_arrows_have_global_equal_endpoints": all(to_global(i,p) == to_global(j,q) for i,j,p,q in arrows),
        "all_transition_arrows_are_isometries": all(l1(transport(i,j,p), transport(i,j,q)) == l1(p,q)
            for i in range(3) for j in range(3) for p in panel for q in panel),
        "identities_are_present": all(transport(i,i,p) == p for i in range(3) for p in panel),
        "inverses_are_present": all(transport(j,i,transport(i,j,p)) == p for i in range(3) for j in range(3) for p in panel),
        "composition_is_strict": all(transport(j,k,transport(i,j,p)) == transport(i,k,p)
            for i in range(3) for j in range(3) for k in range(3) for p in panel),
        "arrow_count_exact": len(arrows) == 9 * len(panel),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteIsometricApartmentActionGroupoid",
        "apartment_points": len(panel), "addressed_objects": len(objects), "transition_arrows": len(arrows),
        "metric": "L1 on zero-sum rational logarithmic coordinates",
        "packet": "(source chart, target chart, local point, transported point, zero displacement)",
        "scope": "three fully overlapping finite A2 frames",
        "historical_work_replays": 0,
        "authority": "exact finite metric-groupoid calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

