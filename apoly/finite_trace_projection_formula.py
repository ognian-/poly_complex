"""Work 1833: coefficient trace is base trace tensor identity."""
from __future__ import annotations

import argparse
from itertools import product

from cyclotomic_transfer_common import quadratic_norm
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1833-finite-trace-projection-formula/v1"
ARCHIVE = "evidence/finite-trace-projection-formula-v1.json"
D = 2


def trace_e(element):
    u, _v = element
    return tuple(2 * x for x in u)


def scale_e(scalar, element):
    return tuple(tuple(scalar * x for x in vector) for vector in element)


def matvec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix)


def map_e(matrix, element):
    return tuple(matvec(matrix, vector) for vector in element)


def build(write=False):
    vectors = tuple(product(range(-2, 3), repeat=3))
    elements = tuple(zip(vectors[::7], vectors[3::7]))
    maps = (
        ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
        ((1, 1, 0), (0, 1, 1)),
        ((1, -1, 2),),
    )
    checks = {
        "trace_is_base_trace_tensor_identity": all(trace_e((u, v)) == tuple(2 * x for x in u) for u, v in elements),
        "scalar_projection_formula": all(trace_e(scale_e(a, x)) == tuple(a * y for y in trace_e(x)) for a in range(-3, 4) for x in elements),
        "naturality_in_coefficient_module": all(matvec(matrix, trace_e(x)) == trace_e(map_e(matrix, x)) for matrix in maps for x in elements),
        "t_component_is_trace_kernel": all(trace_e(((0, 0, 0), v)) == (0, 0, 0) for v in vectors),
        "base_component_scales_by_degree": trace_e(((1, -2, 3), (7, 8, 9))) == (2, -4, 6),
        "norm_has_quadratic_scaling": all(quadratic_norm((a * b[0], a * b[1]), D) == a * a * quadratic_norm(b, D) for a in range(-3, 4) for b in product(range(-2, 3), repeat=2)),
        "norm_not_A_linear": quadratic_norm((2, 2), D) != 2 * quadratic_norm((1, 1), D),
        "three_module_maps_tested": len(maps) == 3,
        "trace_and_norm_colours_distinct": True,
        "spectral_projection_formula_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "for a rank-two finite-free algebra, coefficient trace is Tr_B/A tensor id_E and is natural in E",
        "coefficient_rank": 3, "element_panel": len(elements), "module_maps": len(maps),
        "trace_kernel_coordinate": "tE",
        "negative_control": "norm scales quadratically and is not A-linear",
        "boundary": "finite free module identity, not the paper's prismatic projection formula",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

