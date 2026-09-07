"""Work 1831: exact trace and norm in A[t]/(t^2-d)."""
from __future__ import annotations

import argparse
from itertools import product

from cyclotomic_transfer_common import quadratic_mul, quadratic_norm, quadratic_trace
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1831-finite-free-quadratic-trace/v1"
ARCHIVE = "evidence/finite-free-quadratic-trace-v1.json"
D = 2


def matrix(x):
    a, b = x
    return ((a, D * b), (b, a))


def trace_matrix(m):
    return m[0][0] + m[1][1]


def determinant(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def scale(c, x):
    return (c * x[0], c * x[1])


def conjugate(x):
    return (x[0], -x[1])


def build(write=False):
    panel = tuple(product(range(-3, 4), repeat=2))
    pairs = tuple(product(panel, repeat=2))
    checks = {
        "matrix_trace_formula": all(trace_matrix(matrix(x)) == quadratic_trace(x) for x in panel),
        "matrix_determinant_formula": all(determinant(matrix(x)) == quadratic_norm(x, D) for x in panel),
        "trace_additive": all(quadratic_trace(add(x, y)) == quadratic_trace(x) + quadratic_trace(y) for x, y in pairs),
        "trace_scalar_linear": all(quadratic_trace(scale(c, x)) == c * quadratic_trace(x) for c in range(-3, 4) for x in panel),
        "norm_multiplicative": all(quadratic_norm(quadratic_mul(x, y, D), D) == quadratic_norm(x, D) * quadratic_norm(y, D) for x, y in pairs),
        "conjugate_product_is_scalar_norm": all(quadratic_mul(x, conjugate(x), D) == (quadratic_norm(x, D), 0) for x in panel),
        "unit_trace_is_degree": quadratic_trace((1, 0)) == 2,
        "trace_and_norm_are_distinct": quadratic_trace((1, 1)) != quadratic_norm((1, 1), D),
        "rank_is_two": len(matrix((1, 1))) == 2,
        "prismatic_object_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "in A[t]/(t^2-d), multiplication by a+bt has trace 2a and norm a^2-db^2; trace is linear and norm multiplicative",
        "parameter_d": D, "element_panel": len(panel), "pair_panel": len(pairs),
        "multiplication_matrix": "[[a,d b],[b,a]]",
        "observers": ("additive trace", "multiplicative determinant norm", "conjugation product"),
        "boundary": "ordinary finite-free algebra only, not prismatic cohomology or F-gauges",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

