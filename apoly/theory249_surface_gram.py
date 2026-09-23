#!/usr/bin/env python3
"""Exact integral rank-two Gram pilot for Theory248's nonline octic curve."""
from __future__ import annotations

import argparse
from math import gcd

from theory241_common import ROOT, finalize_panel, write_json


def build(write=False):
    surface_degree = 8
    quadric_degree = 2
    quartic_degree = 4
    curve_degree = quadric_degree * quartic_degree
    arithmetic_genus = 1 + curve_degree * (
        quadric_degree + quartic_degree - 4
    ) // 2
    h_square = surface_degree
    h_curve = curve_degree
    canonical_intersection = (surface_degree - 4) * h_curve
    curve_square = 2 * arithmetic_genus - 2 - canonical_intersection
    opposite_curve_intersection = 2 * h_curve - curve_square
    difference_h = h_curve - h_square
    difference_square = curve_square - 2 * h_curve + h_square
    gram = [[h_square, h_curve], [h_curve, curve_square]]
    determinant = gram[0][0] * gram[1][1] - gram[0][1] * gram[1][0]
    smith_first = gcd(*(abs(x) for row in gram for x in row))
    smith_second = abs(determinant) // smith_first
    checks = {
        "complete_intersection_degree_eight": curve_degree == 8,
        "complete_intersection_arithmetic_genus_nine": arithmetic_genus == 9,
        "surface_canonical_four_h": surface_degree - 4 == 4,
        "self_intersection_minus_sixteen": curve_square == -16,
        "opposite_intersection_thirty_two": opposite_curve_intersection == 32,
        "h_orthogonal_difference": difference_h == 0,
        "difference_square_minus_twenty_four": difference_square == -24,
        "rank_two_gram_determinant": determinant == -192,
        "rank_two_smith_diagonal": [smith_first, smith_second] == [8, 24],
        "smith_divisibility": smith_second % smith_first == 0,
    }
    panel = finalize_panel({
        "schema": "Theory249-nonline-surface-integral-Gram-v1",
        "baseline": "Theory248 C+ on smooth Fermat octic surface",
        "curve_type": [quadric_degree, quartic_degree],
        "arithmetic_genus": arithmetic_genus,
        "intersection_numbers": {
            "h_square": h_square,
            "h_C_plus": h_curve,
            "C_plus_square": curve_square,
            "C_plus_C_minus": opposite_curve_intersection,
            "h_C_plus_minus_h": difference_h,
            "C_plus_minus_h_square": difference_square,
        },
        "gram_h_C_plus": gram,
        "determinant": determinant,
        "smith_of_rank_two_presented_gram": [smith_first, smith_second],
        "authority": "exact integral intersection calculation on the rank-two presented sublattice",
        "nonclaims": [
            "no primitivity of C_plus-h in full Neron-Severi lattice",
            "no saturation of the rank-two span or full 175-dimensional lattice",
            "no geometric genus or smoothness claim for the curve",
            "no Hodge conjecture generalization",
        ],
        "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise AssertionError("surface Gram check failure")
    if write:
        write_json(ROOT / "theory249-surface-gram.json", panel)
    return panel


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "passed": row["passed"],
           "gram": row["gram_h_C_plus"]})
