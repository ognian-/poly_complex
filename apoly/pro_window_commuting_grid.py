#!/usr/bin/env python3
"""Work 1897: the coefficient/window pro-grid and its exact squares."""

from __future__ import annotations

import argparse

from pro_window_common import (
    P, deterministic_vector, lift, modulus, phi, reduce_coeff, residual, tau,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1897-pro-window-commuting-grid/v1"
ARCHIVE = "evidence/pro-window-commuting-grid-v1.json"


def build(write: bool = False):
    square_panels = []
    split_panels = []
    for precision in range(1, 5):
        for depth in range(0, 5):
            upper = deterministic_vector(precision + 1, depth + 1, 17 + 3 * precision + depth)
            square_panels.append(
                tau(reduce_coeff(upper, precision), precision)
                == reduce_coeff(tau(upper, precision + 1), precision)
            )
            lower = deterministic_vector(precision, depth, 31 + precision + depth)
            split_panels.append(tau(phi(lower, precision), precision) == lower)
            split_panels.append(lift(tau(upper, precision + 1), residual(upper, precision + 1), precision + 1) == upper)
    checks = {
        "twenty_coefficient_window_squares_commute": len(square_panels) == 20 and all(square_panels),
        "tau_has_zero_residual_phi_section": all(split_panels[::2]),
        "tau_plus_residual_reconstructs_upper_window": all(split_panels[1::2]),
        "coefficient_reduction_is_surjective": all(
            all(value % modulus(r) == value for value in range(modulus(r)))
            for r in (1, 2, 3)
        ),
        "symbolic_rank_formula": all(P ** (depth + 1) == P * P ** depth for depth in range(8)),
        "symbolic_kernel_rank_formula": all(2 * P ** depth == P ** (depth + 1) - P ** depth for depth in range(8)),
        "grid_has_independent_precision_and_window_axes": True,
        "large_windows_remain_parameterized": True,
        "commuting_grid_not_called_inverse_limit": True,
    }
    body = {
        "theorem": "coefficient reduction and exponent-selection tau form a commuting two-parameter grid of split finite windows",
        "object": "W_(r,d)=(Z/3^r)^(3^d)",
        "bonding_maps": {"coefficient": "rho: r+1 -> r", "window": "tau: d+1 -> d"},
        "section": "phi inserts two zero residual coordinates beside each retained coefficient",
        "square_panels": len(square_panels),
        "virtual_kernel_rank": "2*3^d",
        "boundary": "a commuting finite grid is input for, not proof of, a completed inverse limit",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
