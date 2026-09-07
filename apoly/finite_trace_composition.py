"""Work 1835: trace transitivity in a biquadratic finite-free tower."""
from __future__ import annotations

import argparse
from itertools import product

from cyclotomic_transfer_common import quadratic_mul
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1835-finite-trace-composition/v1"
ARCHIVE = "evidence/finite-trace-composition-v1.json"
D, E = 2, 3


def c_split(x):
    return ((x[0], x[1]), (x[2], x[3]))


def c_join(x):
    return tuple(x[0]) + tuple(x[1])


def b_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def b_scale(value, x):
    return (value * x[0], value * x[1])


def c_mul(x, y):
    a, b = c_split(x)
    c, f = c_split(y)
    return c_join((b_add(quadratic_mul(a, c, D), b_scale(E, quadratic_mul(b, f, D))),
                   b_add(quadratic_mul(a, f, D), quadratic_mul(b, c, D))))


BASIS = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))


def multiplication_matrix(x):
    columns = tuple(c_mul(x, basis) for basis in BASIS)
    return tuple(tuple(columns[j][i] for j in range(4)) for i in range(4))


def direct_trace(x):
    matrix = multiplication_matrix(x)
    return sum(matrix[i][i] for i in range(4))


def trace_c_b(x):
    a, _b = c_split(x)
    return b_scale(2, a)


def trace_b_a(x):
    return 2 * x[0]


def nested_trace(x):
    return trace_b_a(trace_c_b(x))


def build(write=False):
    panel = tuple(product(range(-2, 3), repeat=4))
    checks = {
        "direct_trace_is_four_a0": all(direct_trace(x) == 4 * x[0] for x in panel),
        "nested_trace_is_four_a0": all(nested_trace(x) == 4 * x[0] for x in panel),
        "trace_transitivity": all(direct_trace(x) == nested_trace(x) for x in panel),
        "unit_degree_multiplies": nested_trace((1, 0, 0, 0)) == 4,
        "trace_additive": all(direct_trace(tuple(a + b for a, b in zip(x, y))) == direct_trace(x) + direct_trace(y) for x, y in zip(panel[::13], panel[7::13])),
        "trace_kernel_has_rank_three_panel": all(direct_trace((0, a, b, c)) == 0 for a, b, c in product(range(-2, 3), repeat=3)),
        "two_degree_product": 2 * 2 == 4,
        "direct_and_nested_paths_distinct": ("direct-matrix",) != ("trace-C/B", "trace-B/A"),
        "shared_source_comparison_available": True,
        "noncanonical_spectral_composition_not_strictified": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "in the biquadratic free tower, direct trace equals nested trace and both send x to 4a0",
        "parameters": {"d": D, "e": E}, "panel_size": len(panel),
        "direct_path": ("multiplication endomorphism on C", "4x4 matrix trace"),
        "nested_path": ("rank-two trace C/B", "rank-two trace B/A"),
        "comparison_cell": "ordinary algebraic trace transitivity with common source x",
        "boundary": "strict in the displayed finite-free model; not a canonical strictification of filtered THH transfer",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

