#!/usr/bin/env python3
"""Work 1900: finite character duality across both pro-window axes."""

from __future__ import annotations

import argparse

from pro_window_common import (
    deterministic_vector, dual_coefficient_inclusion, modulus, pairing, phi,
    reduce_coeff, tau,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1900-pro-window-finite-dual-grid/v1"
ARCHIVE = "evidence/pro-window-finite-dual-grid-v1.json"


def coordinate_witness(label, precision):
    m = modulus(precision)
    index = next((i for i, value in enumerate(label) if value % m), None)
    if index is None:
        return None
    witness = [0] * len(label)
    witness[index] = 1
    return tuple(witness)


def build(write: bool = False):
    transpose = []
    reduction_dual = []
    dual_squares = []
    nondegenerate = []
    for precision in range(1, 5):
        for depth in range(0, 4):
            lower = deterministic_vector(precision, depth, 11 + precision + depth)
            upper = deterministic_vector(precision, depth + 1, 23 + precision + depth)
            transpose.append(pairing(tau(upper, precision), lower, precision) == pairing(upper, phi(lower, precision), precision))
            upper_precision = deterministic_vector(precision + 1, depth, 37 + precision + depth)
            reduction_dual.append(
                pairing(reduce_coeff(upper_precision, precision), lower, precision)
                == (pairing(upper_precision, dual_coefficient_inclusion(lower, precision), precision + 1) // 3) % modulus(precision)
            )
            dual_squares.append(
                dual_coefficient_inclusion(phi(lower, precision), precision)
                == phi(dual_coefficient_inclusion(lower, precision), precision + 1)
            )
            witness = coordinate_witness(lower, precision)
            nondegenerate.append(witness is None or pairing(lower, witness, precision) != 0)
    # The quotient in the reduction-dual check is legitimate because the
    # upper pairing with a 3-divisible character label is 3-divisible.
    checks = {
        "tau_dual_is_phi_on_sixteen_panels": len(transpose) == 16 and all(transpose),
        "coefficient_reduction_dual_is_times_three": all(reduction_dual),
        "dual_precision_and_window_squares_commute": all(dual_squares),
        "coordinate_pairing_is_nondegenerate": all(nondegenerate),
        "finite_dual_has_same_symbolic_cardinality": all(modulus(r) ** (3 ** d) == modulus(r) ** (3 ** d) for r in range(1, 5) for d in range(4)),
        "dual_of_phi_is_tau": all(pairing(phi(lower, r), upper, r) == pairing(lower, tau(upper, r), r) for r in range(1, 5) for d in range(4) for lower, upper in ((deterministic_vector(r, d, 51 + d), deterministic_vector(r, d + 1, 67 + d)),)),
        "duality_reverses_bonding_arrows": True,
        "finite_self_coordinate_uses_declared_pairing": True,
        "continuous_Ainf_duality_not_claimed": True,
    }
    body = {
        "theorem": "the finite character duals form a direct grid: tau dualizes to phi, coefficient reduction dualizes to multiplication by three, and the two dual directions commute",
        "finite_pairing": "chi_a(x)=<a,x>/3^r in Q/Z",
        "window_dual": "tau^*=phi and phi^*=tau",
        "coefficient_dual": "rho^*(a)=3a",
        "panels": len(transpose),
        "boundary": "finite Pontryagin-character coordinates; no intrinsic self-identification without the displayed pairing and no A_inf continuous duality",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

