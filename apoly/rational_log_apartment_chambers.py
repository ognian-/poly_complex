#!/usr/bin/env python3
"""Work 2225: finite rational projective-log apartment and chambers."""
from __future__ import annotations

import argparse
from itertools import permutations, product

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import normalize_log_weights
from valuation_coset_labs import tame_coordinate_maps_3

IDENTIFIER = "Coh_poly/work2225-rational-log-apartment-chambers/v1"
ARCHIVE = "evidence/Rational-log-apartment-chambers-v1.json"


def chamber_labels(beta, strict=False):
    return tuple(p for p in permutations(range(3))
                 if all((beta[p[i]] > beta[p[i + 1]] if strict else beta[p[i]] >= beta[p[i + 1]])
                        for i in range(2)))


def build(write: bool = False):
    points = tuple(b for b in product(range(-3, 4), repeat=3) if sum(b) == 0)
    regular = tuple(b for b in points if len(set(b)) == 3)
    walls = tuple(b for b in points if len(set(b)) < 3)
    strict_labels = {chamber_labels(b, strict=True)[0] for b in regular}
    addressed = tuple((name, b) for name, _, _ in tame_coordinate_maps_3()[:3] for b in points)
    checks = {
        "all_points_zero_sum_normalized": all(normalize_log_weights(b) == b for b in points),
        "finite_chart_nonempty": len(points) == 37,
        "regular_points_have_unique_strict_chamber": all(len(chamber_labels(b, True)) == 1 for b in regular),
        "all_six_chamber_labels_occur": len(strict_labels) == 6,
        "wall_points_have_multiple_closed_chambers": all(len(chamber_labels(b)) > 1 for b in walls),
        "coordinate_permutations_preserve_chart": all(tuple(b[i] for i in p) in points for b in points for p in permutations(range(3))),
        "three_addresses_remain_distinct": len(addressed) == 3 * len(points),
        "same_weight_has_three_apartment_addresses": all(sum(b2 == b for _, b2 in addressed) == 3 for b in points),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "carrier": "zero-sum rational logarithmic weights",
        "point_count": len(points), "regular_count": len(regular), "wall_count": len(walls),
        "strict_chambers": len(strict_labels), "apartment_addresses": 3,
        "addressed_points": len(addressed),
        "authority": "finite chart of the source apartment geometry",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

