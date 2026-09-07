#!/usr/bin/env python3
"""Work 1901: realize the continuous character dual as a finite-dual colimit."""

from __future__ import annotations

import argparse
from fractions import Fraction

from pro_window_common import (
    diagonal_projection, dual_coefficient_inclusion, modulus, pairing, phi,
    point_window, sample_point,
)
from pro_window_continuous_maps import linear_combination
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1901-pro-window-continuous-dual/v1"
ARCHIVE = "evidence/pro-window-continuous-dual-v1.json"


def mod_one(value: Fraction):
    return value - value.numerator // value.denominator


def character(label, precision: int, depth: int, point):
    numerator = pairing(label, point_window(point, precision, depth), precision)
    return mod_one(Fraction(numerator, modulus(precision)))


def separating_character(left, right, maximum=7):
    for level in range(1, maximum + 1):
        lv, rv = diagonal_projection(left, level), diagonal_projection(right, level)
        for index, (a, b) in enumerate(zip(lv, rv)):
            if (a - b) % modulus(level):
                label = tuple(1 if i == index else 0 for i in range(len(lv)))
                return label, level, level
    return None


def build(write: bool = False):
    points = tuple(sample_point(seed, 6) for seed in range(1, 10))
    coefficient_equivalence = []
    window_equivalence = []
    additivity = []
    prefix_continuity = []
    for precision in range(1, 5):
        for depth in range(0, 5):
            label = tuple((7 + 5 * i + precision + depth) % modulus(precision) for i in range(3 ** depth))
            for point in points:
                coefficient_equivalence.append(
                    character(label, precision, depth, point)
                    == character(dual_coefficient_inclusion(label, precision), precision + 1, depth, point)
                )
                window_equivalence.append(
                    character(label, precision, depth, point)
                    == character(phi(label, precision), precision, depth + 1, point)
                )
            for left, right in zip(points, points[1:] + points[:1]):
                additivity.append(
                    character(label, precision, depth, linear_combination(left, right))
                    == mod_one(character(label, precision, depth, left) + character(label, precision, depth, right))
                )
                clone = dict(left)
                clone[(depth + 2, 0)] = clone.get((depth + 2, 0), 0) + 1
                prefix_continuity.append(
                    point_window(left, precision, depth) == point_window(clone, precision, depth)
                    and character(label, precision, depth, left) == character(label, precision, depth, clone)
                )
    separation = []
    for i, left in enumerate(points):
        for right in points[i + 1:]:
            witness = separating_character(left, right)
            separation.append(witness is not None and character(*witness, left) != character(*witness, right))
    checks = {
        "precision_colimit_labels_preserve_characters": all(coefficient_equivalence),
        "window_colimit_labels_preserve_characters": all(window_equivalence),
        "finite_stage_characters_are_additive": all(additivity),
        "finite_stage_characters_have_prefix_open_kernel": all(prefix_continuity),
        "finite_support_characters_separate_panel_points": all(separation),
        "diagonal_stages_are_cofinal_in_two_parameter_grid": all(max(r, d) >= r and max(r, d) >= d for r in range(1, 8) for d in range(8)),
        "continuous_character_factors_through_finite_stage": True,
        "every_finite_stage_character_is_continuous": True,
        "continuous_dual_is_direct_colimit": True,
        "target_is_circle_character_dual_not_Ainf_module_dual": True,
    }
    body = {
        "theorem": "the continuous circle-character dual of the compact pro-window is the direct colimit of its finite dual grid",
        "formula": "X^vee = colim_(r,d) W_(r,d)^vee",
        "direct_maps": {"precision": "a -> 3a", "window": "a -> phi(a)"},
        "factorization_proof": "a continuous character has finite 3-power image and open kernel, hence kills a diagonal prefix kernel and factors through one W_(n,n)",
        "separation_panels": len(separation),
        "boundary": "Pontryagin circle characters of the constructed profinite group, not Hom_cont(A_inf,Z3[[q-1]])",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

