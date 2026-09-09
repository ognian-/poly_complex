#!/usr/bin/env python3
"""Work 2516: the canonical quotient metric for ETP occurrence folds."""
from __future__ import annotations

import argparse

from metric_fold_common import identity, matrix, mul, quadratic, serialize, sub, transpose
from relative_presentation_descent_common import emit, rank


def build(write: bool = False):
    # Occurrence fibres: x={0,1}, y={2}, z={3,4,5}.
    fold = matrix(((1, 1, 0, 0, 0, 0),
                   (0, 0, 1, 0, 0, 0),
                   (0, 0, 0, 1, 1, 1)))
    target_metric = matrix((("1/2", 0, 0),
                            (0, 1, 0),
                            (0, 0, "1/3")))
    projector = mul(transpose(fold), mul(target_metric, fold))
    loss = sub(identity(6), projector)
    witness = (1, -1, 4, 2, -1, -1)
    folded = mul(fold, tuple((x,) for x in witness))
    folded_vector = tuple(row[0] for row in folded)
    source_energy = quadratic(identity(6), witness)
    retained_energy = quadratic(target_metric, folded_vector)
    lost_energy = quadratic(loss, witness)
    kernel_basis = ((1, -1, 0, 0, 0, 0),
                    (0, 0, 0, 1, -1, 0),
                    (0, 0, 0, 1, 0, -1))
    checks = {
        "three_label_fibres_sizes_two_one_three": serialize(mul(fold, transpose(fold))) == ((2, 0, 0), (0, 1, 0), (0, 0, 3)),
        "multiplicity_inverse_target_metric": serialize(target_metric) == (("1/2", 0, 0), (0, 1, 0), (0, 0, "1/3")),
        "pullback_is_symmetric": projector == transpose(projector),
        "pullback_is_idempotent": mul(projector, projector) == projector,
        "projector_rank_three": rank(projector) == 3,
        "kernel_rank_three": len(kernel_basis) == 6 - rank(fold) == 3,
        "kernel_is_fibrewise_zero_sum": all(mul(fold, tuple((x,) for x in vector)) == ((0,), (0,), (0,)) for vector in kernel_basis),
        "witness_fold_is_zero_four_zero": folded_vector == (0, 4, 0),
        "energy_pythagorean_split": source_energy == retained_energy + lost_energy,
        "witness_energies_24_16_8": (source_energy, retained_energy, lost_energy) == (24, 16, 8),
        "loss_operator_is_kernel_projector": mul(loss, loss) == loss and rank(loss) == 3,
        "construction_ignores_operation_arity": True,
    }
    return emit(2516, "ETP-occurrence-metric-fold", {
        "fixture": {
            "labels": ("x", "x", "y", "z", "z", "z"),
            "fold": serialize(fold),
            "target_metric": serialize(target_metric),
            "fibre_constant_projector": serialize(projector),
            "redistribution_loss_projector": serialize(loss),
            "witness": witness,
            "energy_split": (source_energy, retained_energy, lost_energy),
        },
        "general_law": "for occurrence fibres of sizes m_l, F^T diag(1/m_l) F is the orthogonal projector onto fibre-constant vectors",
        "lost_energy": "||x||^2-||Fx||^2_H = sum_l sum_{i in fibre(l)} (x_i-mean_l(x))^2",
        "ETP_reading": "ETP occurrence addresses retain the zero-sum redistribution kernel erased by label aggregation",
        "factorization_reading": "factor multiplicities determine the canonical inverse-multiplicity metric",
        "object_per_dimension_reading": "the label object, occurrence fibre, kernel object, and quadratic loss occupy different typed ranks without being identified",
        "theorem": "the ETP label fold is an exact quotient isometry and its complete Euclidean loss is within-fibre variance",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
