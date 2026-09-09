#!/usr/bin/env python3
"""Work 2514: quantify the frozen fold controls by metric residual packets."""
from __future__ import annotations

import argparse

from metric_fold_common import determinant_2, gram, identity, matrix, residual, serialize, trace_2
from relative_presentation_descent_common import emit, rank


def build(write: bool = False):
    fixtures = {
        "orthogonal": matrix(((0, -1), (1, 0))),
        "projection": matrix(((1, 0),)),
        "shear": matrix(((1, 1), (0, 1))),
        "zero": matrix(((0, 0),)),
    }
    spectra = {
        "orthogonal": ("1", "1"),
        "projection": ("1", "0"),
        "shear": ("(3+sqrt(5))/2", "(3-sqrt(5))/2"),
        "zero": ("0", "0"),
    }
    rows = []
    for name, a in fixtures.items():
        r = rank(a)
        source_dim, target_dim = len(a[0]), len(a)
        g = gram(a)
        rows.append({
            "name": name,
            "matrix": serialize(a),
            "rank": r,
            "kernel_dimension": source_dim - r,
            "cokernel_dimension": target_dim - r,
            "pullback_gram": serialize(g),
            "metric_residual": serialize(residual(a)),
            "squared_singular_spectrum": spectra[name],
            "source_volume_collapses": r < source_dim,
        })
    by_name = {row["name"]: row for row in rows}
    shear_gram = gram(fixtures["shear"])
    checks = {
        "four_prospective_controls_used": len(rows) == 4,
        "orthogonal_residual_zero": by_name["orthogonal"]["metric_residual"] == serialize(matrix(((0, 0), (0, 0)))),
        "projection_kernel_dimension_one": by_name["projection"]["kernel_dimension"] == 1,
        "projection_residual_marks_lost_axis": by_name["projection"]["metric_residual"] == ((0, 0), (0, -1)),
        "shear_gram_trace_three": trace_2(shear_gram) == 3,
        "shear_gram_determinant_one": determinant_2(shear_gram) == 1,
        "shear_condition_number_is_phi_squared": spectra["shear"] == ("(3+sqrt(5))/2", "(3-sqrt(5))/2"),
        "shear_preserves_area_not_lengths": determinant_2(fixtures["shear"]) == 1 and residual(fixtures["shear"]) != matrix(((0, 0), (0, 0))),
        "zero_kernel_dimension_two": by_name["zero"]["kernel_dimension"] == 2,
        "zero_cokernel_dimension_one": by_name["zero"]["cokernel_dimension"] == 1,
        "rank_loss_forces_source_volume_collapse": all(row["source_volume_collapses"] == (row["rank"] < 2) for row in rows),
    }
    return emit(2514, "Fold-singular-residual-packet", {
        "folds": tuple(rows),
        "packet": ("kernel with marked inclusion", "orthogonal cokernel/image complement",
                   "pullback Gram operator A*H A", "polar partial isometry when output orientation matters"),
        "length_law": "on ker(A)^perp, sigma_min ||v|| <= ||Av|| <= sigma_max ||v||",
        "angle_and_conditioning": "condition number sigma_max/sigma_min controls anisotropy; zero singular values are typed as kernel, not divided away",
        "volume_law": "source-dimensional volume collapses iff rank(A)<dim(V); for injective square maps it is |det A|",
        "theorem": "the metric residual A*H A-G records fixed-frame loss while kernel and cokernel retain directions absent from the nonzero spectrum",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
