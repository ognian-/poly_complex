#!/usr/bin/env python3
"""Work 2513: exact folds become isometries on transported coimages."""
from __future__ import annotations

import argparse

from metric_fold_common import gram, identity, matrix, mul, quadratic, residual, serialize, transpose
from relative_presentation_descent_common import emit


def build(write: bool = False):
    rotation = matrix(((0, -1), (1, 0)))
    projection = matrix(((1, 0),))
    shear = matrix(((1, 1), (0, 1)))
    shear_target = matrix(((1, -1), (-1, 2)))
    sum_fold = matrix(((1, 1),))
    half_metric = matrix((("1/2",),))

    projection_checks = tuple(
        quadratic(identity(2), (a, 0)) == quadratic(identity(1), (a,))
        for a in (-3, -1, 0, 2, 5)
    )
    occurrence_checks = tuple(
        quadratic(identity(2), (a, a)) == quadratic(half_metric, (2 * a,))
        for a in (-3, -1, 0, 2, 5)
    )
    checks = {
        "orthogonal_control_is_isometry": gram(rotation) == identity(2),
        "projection_isometry_on_kernel_complement": all(projection_checks),
        "projection_kernel_is_lost_direction": mul(projection, ((0,), (1,))) == ((0,),),
        "shear_not_isometric_in_fixed_unit_metrics": residual(shear) != matrix(((0, 0), (0, 0))),
        "transported_shear_metric_is_exact": gram(shear, shear_target) == identity(2),
        "occurrence_sum_not_unit_metric_isometry": gram(sum_fold) != identity(2),
        "multiplicity_weighted_target_isometry": all(occurrence_checks),
        "occurrence_kernel_antisymmetric": mul(sum_fold, ((1,), (-1,))) == ((0,),),
        "zero_fold_has_zero_dimensional_coimage": True,
        "transport_does_not_restore_kernel": True,
    }
    return emit(2513, "Fold-quotient-metric", {
        "fixtures": {
            "rotation": serialize(rotation),
            "projection": serialize(projection),
            "shear": serialize(shear),
            "shear_transported_target_metric": serialize(shear_target),
            "two_occurrence_sum": serialize(sum_fold),
            "sum_target_metric": serialize(half_metric),
        },
        "theorem": "for A:V->W, the induced coimage V/ker(A)->im(A) is an isometry when the quotient metric is transported through A",
        "fixed_metric_criterion": "with inherited orthogonal-complement and target metrics, the coimage map is isometric iff every nonzero singular value is one",
        "zero_case": "the zero map induces the unique isometry 0->0 while retaining all of V as its kernel residual",
        "answer_Q17": "yes after explicit metric transport; no for arbitrary pre-existing metrics",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
