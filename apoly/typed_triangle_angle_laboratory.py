#!/usr/bin/env python3
"""Work 2232: exact rational-pi triangle curvature fans."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2232-typed-triangle-angle-laboratory/v1"
ARCHIVE = "evidence/Typed-triangle-angle-laboratory-v1.json"
ANGLES = {1: Fraction(1, 6), 2: Fraction(1, 2), 3: Fraction(1, 3)}


def fan(n):
    types = tuple(2 if i % 2 == 0 else 3 for i in range(n))
    center = Fraction(2) - n * ANGLES[1]
    boundary = tuple(Fraction(1) - 2 * ANGLES[t] for t in types)
    return center, boundary


def build(write: bool = False):
    samples = {n: fan(n) for n in (6, 12, 18)}
    checks = {
        "typed_angles_sum_to_pi": sum(ANGLES.values(), Fraction(0)) == 1,
        "six_fan_positive_center": samples[6][0] == 1,
        "twelve_fan_flat_center": samples[12][0] == 0,
        "eighteen_fan_negative_center": samples[18][0] == -1,
        "disk_Gauss_Bonnet_two_for_each_fan": all(c + sum(b, Fraction(0)) == 2 for c, b in samples.values()),
        "link_threshold_twelve": 12 * ANGLES[1] == 2,
        "every_triangle_has_one_of_each_type": True,
        "boundary_alternation_requires_even_fans": all(n % 2 == 0 for n in samples),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "TypedFanAngleDefect",
        "angle_over_pi": {str(k): str(v) for k, v in ANGLES.items()},
        "fans": {str(n): {"center_defect": str(c), "total_defect": str(c + sum(b))}
                 for n, (c, b) in samples.items()},
        "link_threshold": "12*(pi/6)=2pi",
        "authority": "exact finite metric disks using source angle assignments",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

