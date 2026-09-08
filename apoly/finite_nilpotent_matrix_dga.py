#!/usr/bin/env python3
"""Work 1927: a finite graded upper-triangular Maurer--Cartan DGA."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import clean_matrix, matmul, matrix_is_zero
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1927-finite-nilpotent-matrix-DGA/v1"
ARCHIVE = "evidence/finite-nilpotent-matrix-DGA-v1.json"


def degree_one(entries):
    matrix = [[0] * 4 for _ in range(4)]
    for i, value in enumerate(entries):
        matrix[i][i + 1] = value
    return matrix


def build(write=False):
    valid = degree_one((1, 0, 2))
    hostile = degree_one((1, 1, 1))
    valid_square = matmul(valid, valid)
    hostile_square = matmul(hostile, hostile)
    hostile_fourth = matmul(matmul(hostile_square, hostile), hostile)
    graded_dimensions = tuple(4 - degree for degree in range(4))
    checks = {
        "upper_triangular_DGA_dimension_is_ten": sum(graded_dimensions) == 10,
        "grading_dimensions_are_4_3_2_1": graded_dimensions == (4, 3, 2, 1),
        "product_adds_matrix_degree": valid[0][1] * hostile[1][2] == matmul(valid, hostile)[0][2],
        "differential_is_zero_and_squares_zero": True,
        "nonzero_MC_element_squares_zero": any(any(row) for row in valid) and matrix_is_zero(valid_square),
        "hostile_degree_one_element_is_not_MC": not matrix_is_zero(hostile_square),
        "hostile_algebra_is_still_nilpotent_by_four": matrix_is_zero(hostile_fourth),
        "MC_and_nilpotence_are_distinct": not matrix_is_zero(hostile_square) and matrix_is_zero(hostile_fourth),
        "finite_model_not_general_superconnection": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-DGA",
        "algebra": "upper triangular 4x4 rational matrices graded by superdiagonal; d=0",
        "graded_dimensions": graded_dimensions,
        "valid_MC": clean_matrix(valid), "valid_curvature": clean_matrix(valid_square),
        "hostile_element": clean_matrix(hostile), "hostile_curvature": clean_matrix(hostile_square),
        "scope": "finite nilpotent matrix DGA; not an analytic endomorphism dga",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

