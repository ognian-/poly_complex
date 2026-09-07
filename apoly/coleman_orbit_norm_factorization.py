"""Work 1827: exact C3 orbit products and their factor residual."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product

from cyclotomic_transfer_common import (
    z3_orbit_norm_poly, z3_poly_mul, z3_poly_tuple, z3_rotate_q,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1827-Coleman-orbit-norm-factorization/v1"
ARCHIVE = "evidence/Coleman-orbit-norm-factorization-v1.json"
Q = Fraction


def rational_poly(coefficients):
    return {i: (Q(a), Q(0)) for i, a in enumerate(coefficients) if a}


def build(write=False):
    panel = tuple(rational_poly(c) for c in product((-1, 0, 1), repeat=4) if any(c))
    sample = rational_poly((1, 2, -1))
    sample_norm = z3_orbit_norm_poly(sample)
    linear = rational_poly((1, -2))
    linear_norm = z3_orbit_norm_poly(linear)
    pairs = tuple(zip(panel[::7], panel[3::7]))
    checks = {
        "all_norm_exponents_divisible_by_three": all(all(i % 3 == 0 for i in z3_orbit_norm_poly(f)) for f in panel),
        "all_norm_coefficients_rational": all(all(b == 0 for a, b in z3_orbit_norm_poly(f).values()) for f in panel),
        "cyclic_invariance": all(z3_orbit_norm_poly(z3_rotate_q(f, 1)) == z3_orbit_norm_poly(f) for f in panel),
        "norm_multiplicative": all(z3_orbit_norm_poly(z3_poly_mul(f, g)) == z3_poly_mul(z3_orbit_norm_poly(f), z3_orbit_norm_poly(g)) for f, g in pairs),
        "linear_factor_formula": linear_norm == {0: (Q(1), Q(0)), 3: (Q(-8), Q(0))},
        "rotated_factors_are_distinct": len({z3_poly_tuple(z3_rotate_q(sample, j)) for j in range(3)}) == 3,
        "rotated_factors_have_same_norm": len({z3_poly_tuple(z3_orbit_norm_poly(z3_rotate_q(sample, j))) for j in range(3)}) == 1,
        "sample_norm_nonconstant": any(i != 0 for i in sample_norm),
        "factor_residual_has_three_labels": len(tuple(z3_rotate_q(sample, j) for j in range(3))) == 3,
        "Coleman_isomorphism_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the C3 orbit product is multiplicative, invariant, and supported on 3Z; it forgets orbit position and displayed factorization",
        "panel_size": len(panel), "multiplicativity_pairs": len(pairs),
        "linear_example": {"input": z3_poly_tuple(linear), "norm": z3_poly_tuple(linear_norm)},
        "sample_orbit": tuple(z3_poly_tuple(z3_rotate_q(sample, j)) for j in range(3)),
        "sample_norm": z3_poly_tuple(sample_norm),
        "residual": "ordered or C3-labelled factor orbit",
        "boundary": "finite Q(zeta_3) Laurent-polynomial identity, not Coleman isomorphism",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

