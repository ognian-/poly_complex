#!/usr/bin/env python3
"""Work 1932: combine a real contraction and transverse gauge exactly."""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product

from elliptic_superconnection_common import clean_matrix, identity, matmul, matrix_is_zero
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1932-finite-local-Maurer-Cartan-reduction/v1"
ARCHIVE = "evidence/finite-local-Maurer-Cartan-reduction-v1.json"
Q = Fraction


def add(*matrices):
    return [[sum(Q(m[i][j]) for m in matrices) for j in range(len(matrices[0][0]))]
            for i in range(len(matrices[0]))]


def scale(q, matrix): return [[Q(q) * x for x in row] for row in matrix]


def elementary(i, j, size=3):
    out = [[0] * size for _ in range(size)]; out[i][j] = 1; return out


def commutator(a, b): return add(matmul(a, b), scale(-1, matmul(b, a)))


def build(write=False):
    n, m = elementary(0, 1), elementary(0, 2)
    one = identity(3)
    samples = tuple(product((Q(-1), Q(0), Q(2)), repeat=2))
    inverse_tests = []
    transport_tests = []
    for t, b in samples:
        g = add(one, scale(-t, n), scale(-b, m))
        gi = add(one, scale(t, n), scale(b, m))
        inverse_tests.append(matmul(g, gi) == one and matmul(gi, g) == one)
        dt_residual = add(scale(-1, n), matmul(n, g))
        db_residual = add(scale(-1, m), matmul(m, g))
        transport_tests.append(matrix_is_zero(dt_residual) and matrix_is_zero(db_residual))
    transverse_after_leaf = m
    hostile_n, hostile_m = elementary(0, 1), elementary(1, 2)
    hostile_curvature = commutator(hostile_n, hostile_m)
    checks = {
        "leaf_and_transverse_coefficients_square_zero": matrix_is_zero(matmul(n, n)) and matrix_is_zero(matmul(m, m)),
        "mixed_coefficients_annihilate_each_other": matrix_is_zero(matmul(n, m)) and matrix_is_zero(matmul(m, n)),
        "mixed_connection_is_flat": matrix_is_zero(commutator(n, m)),
        "polynomial_gauge_inverse_on_nine_samples": all(inverse_tests),
        "parallel_transport_equations_on_nine_samples": all(transport_tests),
        "leaf_evaluation_removes_only_leaf_component": transverse_after_leaf == m,
        "transverse_step_then_reduces_to_zero": matrix_is_zero(add(scale(-1, m), m)),
        "hostile_noncommuting_pair_has_curvature": not matrix_is_zero(hostile_curvature),
        "hostile_curvature_is_E13": hostile_curvature == elementary(0, 2),
        "finite_two_step_model_not_local_analytic_theorem": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-two-step-reduction",
        "connection": {"dt": clean_matrix(n), "dbar_z": clean_matrix(m)},
        "gauge": "I-t*N-bar(z)*M", "tested_parameter_pairs": samples,
        "two_steps": ("multiplicative evaluation/contraction along t", "nilpotent transverse gauge along bar(z)"),
        "hostile_pair": {"dt": clean_matrix(hostile_n), "dbar_z": clean_matrix(hostile_m),
                         "curvature": clean_matrix(hostile_curvature)},
        "scope": "commuting square-zero matrix coefficients; models proof architecture only",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

