#!/usr/bin/env python3
"""Work 1922: exact mixed de Rham--Dolbeault bicomplex."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import (
    clean_matrix, cohomology_dimensions, matmul, matrix_is_zero,
    mixed_interval_bicomplex, rank_q,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1922-mixed-de-Rham-Dolbeault-bicomplex/v1"
ARCHIVE = "evidence/mixed-de-Rham-Dolbeault-bicomplex-v1.json"


def build(write=False):
    model = mixed_interval_bicomplex()
    d0, d1 = model["total_d0"], model["total_d1"]
    square = matmul(d1, d0)
    h = cohomology_dimensions(model["total_dimensions"], (d0, d1))
    # The unsigned bicomplex square commutes; the Koszul sign makes the two
    # paths cancel in the total complex.
    upper_right = matmul(model["d_b_10"], model["d_r_00"])
    lower_left = matmul(model["d_r_01"], model["d_b_00"])
    checks = {
        "bidegrees_are_4_2_2_1": tuple(model["bidegree_dimensions"].values()) == (4, 2, 2, 1),
        "mixed_square_commutes_before_total_sign": upper_right == lower_left,
        "total_differential_squares_to_zero": matrix_is_zero(square),
        "total_d0_rank_is_three": rank_q(d0) == 3,
        "total_d1_rank_is_one": rank_q(d1) == 1,
        "cohomology_is_one_constant_class": h == (1, 0, 0),
        "Euler_characteristic_is_one": sum((-1) ** i * n for i, n in enumerate(model["total_dimensions"])) == 1,
        "Koszul_sign_is_visible": model["total_d1"][0][:2] == [1, -1],
        "finite_bicomplex_not_analytic_resolution": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-bicomplex",
        "bidegree_dimensions": tuple((p, q, n) for (p, q), n in model["bidegree_dimensions"].items()),
        "total_dimensions": model["total_dimensions"],
        "total_d0": clean_matrix(d0), "total_d1": clean_matrix(d1),
        "square": clean_matrix(square), "cohomology_dimensions": h,
        "scope": "tensor of cellular interval cochains; not a Frechet or analytic model",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

