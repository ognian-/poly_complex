#!/usr/bin/env python3
"""Work 2268: separation and path independence of the glued quotient."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import l1, to_global, transport, zero_sum_panel

IDENTIFIER = "Coh_poly/work2268-metric-quotient-path-separation/v1"
ARCHIVE = "evidence/Metric-quotient-path-separation-v1.json"


def bad_transport(source, target, point):
    value = transport(source, target, point)
    if source == 0 and target == 2:
        return (value[0] + 1, value[1] - 1, value[2])
    return value


def build(write: bool = False):
    panel = zero_sum_panel(2)
    classes = {to_global(chart, point) for chart in range(3) for point in panel}
    min_distance = min(l1(a,b) for a in classes for b in classes if a != b)
    good_paths = all(transport(j,k,transport(i,j,p)) == transport(i,k,p)
                     for i in range(3) for j in range(3) for k in range(3) for p in panel)
    witness = (0,0,0)
    bad_direct = bad_transport(0,2,witness)
    bad_via = bad_transport(1,2,bad_transport(0,1,witness))
    checks = {
        "quotient_has_one_class_per_global_point": len(classes) == len(panel),
        "zero_distance_exactly_same_class": all((l1(a,b) == 0) == (a == b) for a in classes for b in classes),
        "positive_minimum_separates_classes": min_distance == 2,
        "good_atlas_path_independent": good_paths,
        "hostile_transition_breaks_path_independence": bad_direct != bad_via,
        "hostile_loop_has_nonzero_displacement": l1(bad_direct,bad_via) == 2,
        "hostile_map_still_preserves_zero_sum": sum(bad_direct) == sum(bad_via) == 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteMetricGroupoidQuotientSeparation",
        "quotient_classes": len(classes), "minimum_positive_distance": str(min_distance),
        "sufficient_packet": ("isometric overlap maps", "transition cocycle", "orbit quotient"),
        "hostile_control": "one translated 0-to-2 transition violates the cocycle and path independence",
        "scope": "finite integral zero-sum panel",
        "historical_work_replays": 0,
        "authority": "exhaustive exact finite metric test",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

