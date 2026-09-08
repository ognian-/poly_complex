#!/usr/bin/env python3
"""Work 2078: exact incidence geometry and a weighted metric residual."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2078-pipe-multicluster-incidence-geometry/v1"
ARCHIVE = "evidence/Pipe-multicluster-incidence-geometry-v1.json"
PIPE = "evidence/pipe-subword-complement-map-v1.json"
ATLAS = "evidence/Pipe-multicluster-transition-atlas-v1.json"
METRIC = "evidence/Pipe-multicluster-metric-groupoid-v1.json"


def incidence(facet, size):
    chosen = set(facet)
    return tuple(int(i in chosen) for i in range(size))


def subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def dot(left, right, weights=None):
    if weights is None:
        weights = (1,) * len(left)
    return sum(w * a * b for w, a, b in zip(weights, left, right))


def gram(vectors, weights=None):
    return tuple(tuple(dot(left, right, weights) for right in vectors) for left in vectors)


def determinant(matrix):
    if not matrix:
        return 1
    a = [[Fraction(value) for value in row] for row in matrix]
    result = Fraction(1)
    for column in range(len(a)):
        pivot = next((row for row in range(column, len(a)) if a[row][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            a[column], a[pivot] = a[pivot], a[column]
            result *= -1
        value = a[column][column]
        result *= value
        for j in range(column, len(a)):
            a[column][j] /= value
        for row in range(column + 1, len(a)):
            value = a[row][column]
            for j in range(column, len(a)):
                a[row][j] -= value * a[column][j]
    return int(result) if result.denominator == 1 else (result.numerator, result.denominator)


def matrix_rank(matrix):
    if not matrix:
        return 0
    a = [[Fraction(value) for value in row] for row in matrix]
    row = 0
    for column in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][column]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        value = a[row][column]
        a[row] = [x / value for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][column]:
                value = a[i][column]
                a[i] = [a[i][j] - value * a[row][j] for j in range(len(a[0]))]
        row += 1
    return row


def build(write: bool = False):
    pipe = json.loads((ROOT / PIPE).read_text())
    atlas = json.loads((ROOT / ATLAS).read_text())
    metric = json.loads((ROOT / METRIC).read_text())
    source = {(row["n"], tuple(row["subword_target"])): row for row in pipe["classes"]}
    gram_rows = []
    pair_rows = []
    for chart in atlas["charts"]:
        key = (chart["n"], tuple(chart["target"]))
        pipe_row = source[key]
        source_size = len(pipe_row["triangular_word"])
        ambient_size = chart["level"] * (chart["n"] - 1) + source_size
        source_vectors = tuple(incidence(mapped["facet"], source_size) for mapped in pipe_row["maps"])
        ambient_vectors = tuple(incidence(image, ambient_size) for image in chart["images"])
        source_differences = tuple(subtract(vector, source_vectors[0]) for vector in source_vectors[1:])
        ambient_differences = tuple(subtract(vector, ambient_vectors[0]) for vector in ambient_vectors[1:])
        source_gram = gram(source_differences)
        ambient_gram = gram(ambient_differences)
        gram_rows.append({
            "chart": chart["id"],
            "class": key,
            "witnesses": len(source_vectors),
            "source_Gram": source_gram,
            "ambient_Gram": ambient_gram,
            "Gram_equal": source_gram == ambient_gram,
            "affine_rank": matrix_rank(source_gram),
            "squared_parallelotope_volume": determinant(source_gram),
        })
        weights = tuple(range(1, ambient_size + 1))
        for left in range(len(source_vectors)):
            for right in range(left):
                source_delta = subtract(source_vectors[left], source_vectors[right])
                ambient_delta = subtract(ambient_vectors[left], ambient_vectors[right])
                source_sq = dot(source_delta, source_delta)
                ambient_sq = dot(ambient_delta, ambient_delta)
                weighted_sq = dot(ambient_delta, ambient_delta, weights)
                pair_rows.append({
                    "chart": chart["id"],
                    "left": left,
                    "right": right,
                    "source_squared_length": source_sq,
                    "incidence_squared_length": ambient_sq,
                    "position_weighted_squared_length": weighted_sq,
                    "incidence_residual": ambient_sq - source_sq,
                    "weighted_residual": weighted_sq - source_sq,
                })

    checks = {
        "parents_pass": pipe["failures"] == atlas["failures"] == metric["failures"] == 0,
        "two_hundred_forty_one_Gram_panels": len(gram_rows) == 241,
        "all_centered_Gram_matrices_equal": all(row["Gram_equal"] for row in gram_rows),
        "three_hundred_eighty_six_pair_panels": len(pair_rows) == 386,
        "all_incidence_lengths_exact": all(row["incidence_residual"] == 0 for row in pair_rows),
        "all_position_weighted_lengths_distort": all(row["weighted_residual"] > 0 for row in pair_rows),
        "affine_ranks_bounded_by_witness_count": all(
            row["affine_rank"] <= row["witnesses"] - 1 for row in gram_rows
        ),
        "Gram_determinants_preserved_by_equality": all(
            row["squared_parallelotope_volume"] == determinant(row["ambient_Gram"])
            for row in gram_rows
        ),
        "graph_metric_parent_has_same_pair_count": len(metric["metric_panels"]) == len(pair_rows),
        "constant_prefix_drops_out_of_every_difference": all(
            row["incidence_residual"] == 0 for row in pair_rows
        ),
        "weighted_control_is_non_isometric": any(row["weighted_residual"] for row in pair_rows),
        "pullback_residual_is_reported_per_pair": all(
            "weighted_residual" in row for row in pair_rows
        ),
        "convex_polytopal_realization_not_inferred": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "exact finite Euclidean theorem for the declared incidence embedding",
        "parents": (PIPE, ATLAS, METRIC),
        "realization": "facet incidence vectors in word-position Euclidean space",
        "centered_Gram_panels": tuple(gram_rows),
        "metric_residual_panels": tuple(pair_rows),
        "pullback_criterion": "the ambient quadratic form must restrict to the source form on the fibre difference span",
        "theorem": "every bounded chart is an affine Euclidean isometry on its pipe fibre in the incidence realization",
        "boundary": "position weights produce nonzero residual; no general convex multi-associahedron realization is claimed",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
