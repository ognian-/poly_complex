#!/usr/bin/env python3
"""Work 1854: exact finite two-term fibres of id-lambda*Frobenius."""

from __future__ import annotations

import argparse
import math
from itertools import product

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1854-finite-syntomic-style-fibre/v1"
ARCHIVE = "evidence/finite-syntomic-style-fibre-v1.json"
P = 3
MOD = 27


def frobenius_window(vector):
    out = [0] * len(vector)
    for i, value in enumerate(vector):
        if P * i < len(vector):
            out[P * i] = value % MOD
    return tuple(out)


def defect(vector, lam):
    pv = frobenius_window(vector)
    return tuple((x - lam * y) % MOD for x, y in zip(vector, pv))


def positive_frobenius(vector):
    result = list(frobenius_window(vector))
    result[0] = 0
    return tuple(result)


def add(left, right):
    return tuple((x + y) % MOD for x, y in zip(left, right))


def scale(scalar, vector):
    return tuple(scalar * x % MOD for x in vector)


def inverse_positive_defect(vector, lam):
    # vector must have zero constant coordinate.  Sum the finite geometric
    # series until P^k vanishes on the positive window.
    out, term = tuple(vector), tuple(vector)
    for _ in range(len(vector).bit_length() + 2):
        term = scale(lam, positive_frobenius(term))
        out = add(out, term)
    return out


def panel(rank: int, lam: int):
    vectors = tuple(product(range(MOD), repeat=rank))
    image = {defect(vector, lam) for vector in vectors}
    kernel = [vector for vector in vectors if defect(vector, lam) == (0,) * rank]
    predicted = math.gcd(MOD, 1 - lam)
    return {
        "rank": rank,
        "lambda": lam,
        "kernel_size": len(kernel),
        "cokernel_size": MOD ** rank // len(image),
        "predicted_size": predicted,
        "kernel_is_constant": all(all(value == 0 for value in vector[1:]) for vector in kernel),
    }


def build(write: bool = False):
    panels = [panel(4, lam) for lam in (0, 1, 3, 4, 10)]
    positive_vectors = tuple((0, a, b, c, d, e, f) for a, b, c, d, e, f in (
        (0, 0, 0, 0, 0, 0),
        (1, 2, 3, 4, 5, 6),
        (26, 11, 7, 19, 3, 1),
        (9, 18, 0, 6, 12, 24),
    ))
    inverse_checks = []
    for lam in range(MOD):
        inverse_checks.extend(
            defect(inverse_positive_defect(vector, lam), lam) == vector
            for vector in positive_vectors
        )
    checks = {
        "positive_Frobenius_is_nilpotent": all(positive_frobenius(positive_frobenius(positive_frobenius(v))) == (0,) * len(v) for v in positive_vectors),
        "geometric_series_inverts_positive_defect": all(inverse_checks),
        "kernel_sizes_match_scalar_annihilator": all(row["kernel_size"] == row["predicted_size"] for row in panels),
        "cokernel_sizes_match_scalar_quotient": all(row["cokernel_size"] == row["predicted_size"] for row in panels),
        "all_kernel_classes_are_constant": all(row["kernel_is_constant"] for row in panels),
        "lambda_one_has_27_fixed_constants": next(row for row in panels if row["lambda"] == 1)["kernel_size"] == 27,
        "lambda_four_has_three_torsion_classes": next(row for row in panels if row["lambda"] == 4)["kernel_size"] == 3,
        "lambda_ten_has_nine_torsion_classes": next(row for row in panels if row["lambda"] == 10)["kernel_size"] == 9,
        "lambda_three_fibre_is_acyclic": next(row for row in panels if row["lambda"] == 3)["kernel_size"] == 1,
        "kernel_and_cokernel_Euler_sizes_match": all(row["kernel_size"] == row["cokernel_size"] for row in panels),
        "window_rank_does_not_enter_formula": all(math.gcd(MOD, 1 - lam) == panel(1, lam)["kernel_size"] for lam in (0, 1, 3, 4, 10)),
        "syntomic_cohomology_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the two-term fibre of id-lambda*P on a finite exponent window reduces to the constant-coordinate annihilator and quotient of 1-lambda",
        "panels": panels,
        "formula": "|H0|=|H1|=gcd(27,1-lambda)",
        "positive_inverse": "sum_k (lambda P)^k",
        "relative_ranks": ("exponent", "twist", "cohomological", "valuation thickness"),
        "boundary": "finite syntomic-shaped complex; not prismatic or syntomic cohomology",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
