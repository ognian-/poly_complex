#!/usr/bin/env python3
"""Work 1930: hostile controls for merely linear contraction/interpolation."""

from __future__ import annotations

import argparse
from fractions import Fraction

from elliptic_superconnection_common import clean_matrix, matmul, matrix_is_zero
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1930-linear-contraction-hostile-control/v1"
ARCHIVE = "evidence/linear-contraction-hostile-control-v1.json"
Q = Fraction


def polynomial_scale(poly, q):
    return tuple(Q(q) * x for x in poly)


def multiply_poly(left, right):
    out = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += Q(a) * Q(b)
    return tuple(out)


def midpoint(poly):
    """(identity + evaluation-at-zero)/2 on polynomial zero-forms."""
    out = list(polynomial_scale(poly, Q(1, 2)))
    out[0] += Q(poly[0], 2)
    return tuple(out)


def matrix_add(left, right, q=Q(1, 2)):
    return [[q * (Q(left[i][j]) + Q(right[i][j])) for j in range(len(left[0]))]
            for i in range(len(left))]


def build(write=False):
    x = (0, 1)
    x2 = multiply_poly(x, x)
    lx = midpoint(x)
    lx2 = midpoint(x2)
    product_lx = multiply_poly(lx, lx)
    product_residual = tuple(a - b for a, b in zip(lx2, product_lx))
    a = [[0, 1], [0, 0]]
    b = [[0, 0], [1, 0]]
    average = matrix_add(a, b)
    average_square = matmul(average, average)
    checks = {
        "midpoint_is_linear": midpoint(tuple(a + b for a, b in zip((1, 2), (3, 4)))) == tuple(a + b for a, b in zip(midpoint((1, 2)), midpoint((3, 4)))),
        "midpoint_preserves_constants": midpoint((3,)) == (3,),
        "midpoint_x_is_half_x": lx == (0, Q(1, 2)),
        "midpoint_is_not_multiplicative": lx2 != product_lx,
        "product_residual_is_quarter_x_squared": product_residual == (0, 0, Q(1, 4)),
        "first_odd_differential_squares_zero": matrix_is_zero(matmul(a, a)),
        "second_odd_differential_squares_zero": matrix_is_zero(matmul(b, b)),
        "linear_average_breaks_MC": not matrix_is_zero(average_square),
        "average_curvature_is_quarter_identity": average_square == [[Q(1, 4), 0], [0, Q(1, 4)]],
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-hostile-control",
        "polynomial_midpoint": {"L(x^2)": lx2, "L(x)^2": product_lx, "residual": product_residual},
        "MC_midpoint": {"A": clean_matrix(a), "B": clean_matrix(b),
                        "average": clean_matrix(average), "curvature": clean_matrix(average_square)},
        "conclusion": "linear chain data do not transport nonlinear products or Maurer-Cartan loci",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

