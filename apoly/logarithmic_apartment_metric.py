#!/usr/bin/env python3
"""Work 2227: exact finite projective-log metric checks."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import permutations, product

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import normalize_log_weights, squared_distance

IDENTIFIER = "Coh_poly/work2227-logarithmic-apartment-metric/v1"
ARCHIVE = "evidence/Logarithmic-apartment-metric-v1.json"


def triangle(dab2, dbc2, dac2):
    # dac <= dab+dbc, checked without irrational square roots.
    lhs = dac2 - dab2 - dbc2
    return lhs <= 0 or lhs * lhs <= 4 * dab2 * dbc2


def build(write: bool = False):
    points = tuple(b for b in product(range(-2, 3), repeat=3) if sum(b) == 0)
    triples = tuple(product(points, repeat=3))
    permutations3 = tuple(permutations(range(3)))
    checks = {
        "nineteen_zero_sum_points": len(points) == 19,
        "separation_on_normalized_chart": all((squared_distance(a, b) == 0) == (a == b) for a in points for b in points),
        "symmetry": all(squared_distance(a, b) == squared_distance(b, a) for a in points for b in points),
        "triangle_inequality_exact": all(triangle(squared_distance(a, b), squared_distance(b, c), squared_distance(a, c)) for a, b, c in triples),
        "translation_is_projective_gauge": all(squared_distance(a, tuple(x + 5 for x in a)) == 0 for a in points),
        "Weyl_permutations_are_isometries": all(
            squared_distance(a, b) == squared_distance(tuple(a[i] for i in p), tuple(b[i] for i in p))
            for a in points for b in points for p in permutations3),
        "normalization_idempotent": all(normalize_log_weights(normalize_log_weights(a)) == a for a in points),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteProjectiveLogMetric",
        "points": len(points), "tested_pairs": len(points) ** 2,
        "tested_triangles": len(points) ** 3, "tested_Weyl_isometries": 6 * len(points) ** 2,
        "metric": "Euclidean norm on zero-sum logarithmic weights",
        "authority": "exact finite rational metric chart",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

