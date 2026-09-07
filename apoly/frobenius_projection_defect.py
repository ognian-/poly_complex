"""Work 1842: compute the finite Frobenius/projection commutator."""
from __future__ import annotations

import argparse

from cyclotomic_transfer_common import (
    add_poly, finite_polynomials, frobenius_exponents, scale_poly, tau,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1842-Frobenius-projection-defect/v1"
ARCHIVE = "evidence/Frobenius-projection-defect-v1.json"
P = 3


def divisible_projection(poly):
    return {i: a for i, a in poly.items() if i % P == 0}


def residual(poly):
    return add_poly(poly, scale_poly(divisible_projection(poly), -1))


def commutator(poly):
    return add_poly(tau(frobenius_exponents(poly, P), P),
                    scale_poly(frobenius_exponents(tau(poly, P), P), -1))


def build(write=False):
    panel = tuple(finite_polynomials(range(-4, 5)))
    q = {1: 1}
    checks = {
        "commutator_is_residual_projection": all(commutator(f) == residual(f) for f in panel),
        "residual_is_idempotent": all(residual(residual(f)) == residual(f) for f in panel),
        "rho_kills_residual": all(tau(residual(f), P) == {} for f in panel),
        "residual_kills_Frobenius_image": all(residual(frobenius_exponents(f, P)) == {} for f in panel),
        "value_splits_live_plus_residual": all(add_poly(divisible_projection(f), residual(f)) == f for f in panel),
        "q_is_noncommuting_witness": tau(frobenius_exponents(q, P), P) == q and frobenius_exponents(tau(q, P), P) == {},
        "constants_have_zero_defect": commutator({0: 7}) == {},
        "divisible_sector_has_zero_defect": all(commutator({3 * i: 1}) == {} for i in range(-4, 5)),
        "defect_contains_only_nondivisible_exponents": all(all(i % P for i in residual(f)) for f in panel),
        "spectral_rho_not_identified": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the finite exponent Frobenius/projection commutator is the idempotent projection onto non-p-divisible support",
        "prime": P, "panel_size": len(panel),
        "minimal_witness": "q: rho phi(q)=q but phi rho(q)=0",
        "defect_laws": ("Delta^2=Delta", "rho Delta=0", "Delta phi=0", "P+Delta=id"),
        "residual": "nondivisible exponent support with coefficients",
        "boundary": "finite exponent chart shadow, not the cyclotomic-synthetic rho_n map",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

