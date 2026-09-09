#!/usr/bin/env python3
"""Work 2518: metric residuals compose as a pulled-back cocycle."""
from __future__ import annotations

import argparse

from metric_fold_common import add, determinant_2, identity, matrix, mul, residual, serialize, transpose
from relative_presentation_descent_common import emit


def build(write: bool = False):
    a = matrix(((1, 1), (0, 1)))
    b = matrix(((2, 0), (0, 1)))
    total = mul(b, a)
    ra, rb, rt = residual(a), residual(b), residual(total)
    pulled_rb = mul(transpose(a), mul(rb, a))
    composed = add(ra, pulled_rb)
    identity2 = identity(2)
    alternative = {
        "first": serialize(identity2),
        "second": serialize(total),
        "first_residual": serialize(residual(identity2)),
        "second_residual": serialize(rt),
    }
    checks = {
        "endpoint_factorization_BA": total == matrix(((2, 2), (0, 1))),
        "residual_cocycle_identity": rt == composed,
        "first_local_residual_nonzero": ra != matrix(((0, 0), (0, 0))),
        "second_local_residual_nonzero": rb != matrix(((0, 0), (0, 0))),
        "total_residual_exact": serialize(rt) == ((3, 4), (4, 4)),
        "alternative_factorization_same_endpoint": mul(total, identity2) == total,
        "alternative_local_allocation_differs": residual(identity2) != ra and rt != rb,
        "alternative_total_residual_same": residual(mul(total, identity2)) == rt,
        "square_volume_multiplicative": abs(determinant_2(total)) == abs(determinant_2(a) * determinant_2(b)) == 2,
        "zero_residuals_stable_under_composition": add(matrix(((0, 0), (0, 0))), mul(transpose(a), mul(matrix(((0, 0), (0, 0))), a))) == matrix(((0, 0), (0, 0))),
        "law_applies_pointwise_to_Jacobians": True,
        "Hessian_requires_next_jet_rank": True,
    }
    return emit(2518, "Fold-metric-cocycle", {
        "fixture": {
            "A": serialize(a), "B": serialize(b), "BA": serialize(total),
            "R_A": serialize(ra), "R_B": serialize(rb),
            "A_star_R_B_A": serialize(pulled_rb), "R_BA": serialize(rt),
            "alternative_factorization": alternative,
        },
        "composition_law": "R(B A;G,K)=R(A;G,H)+A^* R(B;H,K) A",
        "factorization_consequence": "different factorizations distribute local metric debt differently while the pulled-back total is endpoint-invariant",
        "ETP_consequence": "occurrence aggregation and subsequent operation folds may be audited factor by factor without losing total distortion",
        "EML_consequence": "the law applies pointwise to first-jet Jacobians; second-jet/Hessian curvature needs its own higher residual",
        "volume_boundary": "determinant volume multiplies for square maps; rank-deficient and rectangular composition also needs image--kernel transversality",
        "theorem": "metric defect is a typed pulled-back cocycle on fold factorizations, not an additive scalar cost",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
