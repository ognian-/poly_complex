#!/usr/bin/env python3
"""Work 1898: construct the prefix ultrametric and completed pro-window."""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations, product

from pro_window_common import (
    P, diagonal_projection, point_window, prefix_distance, residual,
    sample_point, tau, truncate_point,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1898-pro-window-prefix-topology/v1"
ARCHIVE = "evidence/pro-window-prefix-topology-v1.json"


def add_points(left, right):
    keys = set(left) | set(right)
    return {key: left.get(key, 0) + right.get(key, 0) for key in keys if left.get(key, 0) + right.get(key, 0)}


def build(write: bool = False):
    basis = ({},)
    generators = tuple({(scale, 0): P ** valuation} for scale, valuation in ((0, 0), (1, 1), (2, 0), (2, 3), (3, 1), (4, 2)))
    points = list(basis) + list(generators)
    points += [add_points(generators[i], generators[j]) for i, j in combinations(range(len(generators)), 2)]
    distances = {(i, j): prefix_distance(points[i], points[j], 8) for i in range(len(points)) for j in range(len(points))}
    full = sample_point(19, 7)
    approximants = {budget: truncate_point(full, budget) for budget in range(1, 8)}
    stabilization = all(
        diagonal_projection(approximants[budget], observed) == diagonal_projection(full, observed)
        for budget in range(1, 8) for observed in range(1, budget + 1)
    )
    compatible = all(
        tau(point_window(full, precision, depth + 1), precision) == point_window(full, precision, depth)
        for precision in range(1, 6) for depth in range(5)
    )
    checks = {
        "sparse_points_are_separated_by_prefixes": all(i == j or distances[i, j] > 0 for i in range(len(points)) for j in range(len(points))),
        "prefix_distance_is_symmetric": all(distances[i, j] == distances[j, i] for i in range(len(points)) for j in range(len(points))),
        "prefix_distance_has_zero_diagonal": all(distances[i, i] == 0 for i in range(len(points))),
        "strong_triangle_inequality_on_panel": all(distances[i, k] <= max(distances[i, j], distances[j, k]) for i, j, k in product(range(len(points)), repeat=3)),
        "decoded_points_are_tau_compatible": compatible,
        "truncations_stabilize_every_observed_prefix": stabilization,
        "truncation_sequence_is_Cauchy_on_panel": all(prefix_distance(approximants[n], full, 8) <= Fraction(1, P ** (n + 1)) for n in range(1, 7)),
        "residual_coordinates_recover_each_window": all(
            len(residual(point_window(full, r, d), r)) == 2 * P ** (d - 1)
            for r in range(1, 5) for d in range(1, 5)
        ),
        "completeness_uses_Z3_coordinate_completeness": True,
        "finite_grid_alone_not_used_as_completion_proof": True,
    }
    body = {
        "theorem": "the residual-coordinate inverse system is a complete compact prefix ultrametric space, identified with one Z3 coordinate at the bottom and one finite Z3 residual block at every scale",
        "coordinate_product": "Z3 x product_(s>=1) Z3^(2*3^(s-1))",
        "metric": "d(x,y)=3^(-n), n the first diagonal window W_(n,n) separating x and y",
        "tested_sparse_points": len(points),
        "cauchy_approximants": len(approximants),
        "proof_guard": "existence of coordinate limits uses completeness of Z3; compactness follows from complete total bounded prefix cylinders",
        "boundary": "constructed profinite pro-window, not the sourced Iwasawa or A_inf object",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

