#!/usr/bin/env python3
"""Work 2228: finite exact clipping model of the valuation-to-coset fold."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import clipped_ratio_log

IDENTIFIER = "Coh_poly/work2228-valuation-to-coset-clipping-fold/v1"
ARCHIVE = "evidence/Valuation-to-coset-clipping-fold-v1.json"


def fold(r):
    c = tuple(clipped_ratio_log(x) for x in r)
    face = tuple(i for i, x in enumerate(r) if x >= 1)
    return c, face


def build(write: bool = False):
    values = tuple(Fraction(i, 2) for i in range(7))
    points = tuple(r for r in product(values, repeat=2) if r[0] >= r[1])
    image = {fold(r) for r in points}
    fibres = {}
    for r in points: fibres.setdefault(fold(r), []).append(r)
    checks = {
        "ordered_chamber_nonempty": bool(points),
        "clipped_coordinates_lie_in_unit_interval": all(0 <= x <= 1 for r in points for x in fold(r)[0]),
        "clipping_idempotent": all(fold(fold(r)[0])[0] == fold(r)[0] for r in points),
        "monotone_coordinatewise": all(
            not all(a <= b for a, b in zip(r, s)) or all(a <= b for a, b in zip(fold(r)[0], fold(s)[0]))
            for r in points for s in points),
        "saturation_face_is_typed": all(fold(r)[1] == tuple(i for i, x in enumerate(fold(r)[0]) if x == 1) for r in points),
        "fold_is_many_to_one": max(map(len, fibres.values())) > 1,
        "unsaturated_region_is_injective": len({fold(r)[0] for r in points if max(r) < 1}) == sum(max(r) < 1 for r in points),
        "saturated_tail_collapses": fold((1, 0)) == fold((3, 0)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "map": "r_i -> min(1,r_i), with saturation face",
        "normalization": "log ratios measured in units log(2)",
        "domain_points": len(points), "image_cells": len(image),
        "maximum_fibre_size": max(map(len, fibres.values())),
        "authority": "exact finite clipping surrogate; source supplies the global continuous surjection",
        "excluded_claim": "homotopy equivalence",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

