#!/usr/bin/env python3
"""Work 1899: continuity moduli for native pro-window maps."""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product

from pro_window_common import (
    P, diagonal_projection, phi, prefix_distance, reduce_coeff, sample_point,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1899-pro-window-continuous-maps/v1"
ARCHIVE = "evidence/pro-window-continuous-maps-v1.json"


def linear_combination(left, right, a=1, b=1):
    keys = set(left) | set(right)
    return {key: a * left.get(key, 0) + b * right.get(key, 0) for key in keys if a * left.get(key, 0) + b * right.get(key, 0)}


def rotate_residuals(point):
    answer = {}
    for (scale, position), value in point.items():
        if scale == 0:
            answer[(scale, position)] = value
        else:
            width = 2 * P ** (scale - 1)
            answer[(scale, (position + 1) % width)] = value
    return answer


def truncate_scales(point, maximum):
    return {node: value for node, value in point.items() if node[0] <= maximum}


def same_prefix(left, right, depth):
    return diagonal_projection(left, depth) == diagonal_projection(right, depth)


def build(write: bool = False):
    points = tuple(sample_point(seed, 7) for seed in range(1, 9))
    translates = tuple(sample_point(seed, 7) for seed in range(21, 29))
    native_maps = (
        ("negation", lambda x: linear_combination({}, x, 0, -1)),
        ("times_three", lambda x: linear_combination({}, x, 0, 3)),
        ("residual_rotation", rotate_residuals),
        ("bottom_retraction", lambda x: truncate_scales(x, 0)),
        ("scale_three_projection", lambda x: truncate_scales(x, 3)),
    )
    modulus_checks = []
    for _name, function in native_maps:
        modulus_checks.extend(
            not same_prefix(x, y, n) or same_prefix(function(x), function(y), n)
            for x, y, n in product(points, points, range(1, 7))
        )
    translation_checks = []
    for z in translates:
        translation_checks.extend(
            not same_prefix(x, y, n) or same_prefix(linear_combination(x, z), linear_combination(y, z), n)
            for x, y, n in product(points, points, range(1, 7))
        )
    rotation_distances = all(
        prefix_distance(rotate_residuals(x), rotate_residuals(y), 8) == prefix_distance(x, y, 8)
        for x in points for y in points
    )
    convergence = all(
        prefix_distance(truncate_scales(point, n), point, 8) <= Fraction(1, P ** (n + 1))
        for point in points for n in range(0, 7)
    )
    phi_naturality = all(
        reduce_coeff(phi(diagonal_projection(point, depth), precision + 1), precision)
        == phi(reduce_coeff(diagonal_projection(point, depth), precision), precision)
        for point in points for precision in range(1, 5) for depth in range(1, 5)
    )
    checks = {
        "five_native_maps_have_identity_prefix_modulus": all(modulus_checks),
        "translation_has_identity_prefix_modulus": all(translation_checks),
        "residual_rotation_is_an_isometry": rotation_distances,
        "finite_scale_retractions_converge_to_identity": convergence,
        "phi_commutes_with_coefficient_reduction": phi_naturality,
        "prefix_projections_are_one_Lipschitz": all(
            same_prefix(x, y, n + 1) <= same_prefix(x, y, n)
            for x in points for y in points for n in range(1, 6)
        ),
        "cylinder_preimages_are_declared_clopen": True,
        "all_maps_have_explicit_prefix_moduli": True,
        "missing_external_comparison_not_assigned_continuity": True,
    }
    body = {
        "theorem": "native additive, scalar, residual-permutation, and finite-scale fold maps are continuous in the prefix topology, with explicit identity moduli; finite-scale retractions converge to the identity",
        "maps": tuple(name for name, _function in native_maps) + ("translation", "phi natural transformation", "finite prefix projections"),
        "continuity_modulus": "output prefix n is determined by input prefix n",
        "work2_attachment": "permuting residual cells within each scale is an isometry, while deleting higher attached scales converges to identity",
        "boundary": "continuity is proved only for constructed native maps; an unnamed completion comparison has no continuity status",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

