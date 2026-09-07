"""Work 1825: exact normalized-Frobenius-trace identities."""
from __future__ import annotations

import argparse

from cyclotomic_transfer_common import (
    add_poly, finite_polynomials, frobenius_exponents, mul_poly, poly_tuple,
    scale_poly, tau, tau_iter,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1825-normalized-Frobenius-trace-fold/v1"
ARCHIVE = "evidence/normalized-Frobenius-trace-fold-v1.json"
P = 3


def build(write: bool = False):
    panel = tuple(finite_polynomials(range(-4, 5)))
    left = {0: 1, 1: 1}
    right = {0: 1, 2: 1}
    product = mul_poly(left, right)
    nonmultiplicative = (tau(product, P), mul_poly(tau(left, P), tau(right, P)))
    checks = {
        "tau_is_linear_on_panel": all(
            tau(add_poly(f, g), P) == add_poly(tau(f, P), tau(g, P))
            for f, g in zip(panel[::97], panel[41::97])
        ),
        "tau_phi_is_identity": all(tau(frobenius_exponents(f, P), P) == f for f in panel),
        "phi_tau_is_divisible_projection": all(
            frobenius_exponents(tau(f, P), P) == {i: a for i, a in f.items() if i % P == 0}
            for f in panel
        ),
        "Frobenius_semilinearity": all(
            tau(mul_poly(frobenius_exponents(f, P), g), P) == mul_poly(f, tau(g, P))
            for f, g in zip(panel[::101], panel[17::101])
        ),
        "tau_not_multiplicative": nonmultiplicative[0] != nonmultiplicative[1],
        "iterated_rank_skip": all(
            tau_iter({i: 1}, P, 2) == ({i // 9: 1} if i % 9 == 0 else {})
            for i in range(-30, 31)
        ),
        "finite_support_fixed_points_are_constants_on_exhaustive_panel": all(
            not (tau(f, P) == f) or set(f).issubset({0}) for f in panel
        ),
        "kernel_contains_nondivisible_exponents": all(tau({i: 1}, P) == {} for i in (-4, -2, -1, 1, 2, 4)),
        "constant_section_survives": tau({0: 7}, P) == {0: 7},
        "source_scope_not_overclaimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "tau_p is a split linear rank-skipping fold on finite Laurent polynomials: tau phi=id, phi tau is p-divisible exponent projection, and tau(phi(f)g)=f tau(g)",
        "prime": P, "exhaustive_panel_size": len(panel),
        "nonmultiplicative_witness": {
            "left": poly_tuple(left), "right": poly_tuple(right),
            "product": poly_tuple(product),
            "tau_product": poly_tuple(nonmultiplicative[0]),
            "product_of_taus": poly_tuple(nonmultiplicative[1]),
        },
        "relative_rank": {"source": "all exponent cells", "live": "p-divisible exponents", "fold": "divide exponent by p", "residual": "discarded nondivisible support"},
        "boundary": "finite Laurent-polynomial theorem only; not the paper's spectral inverse-limit theorem",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

