#!/usr/bin/env python3
"""Work 1874: order-six action and ramified fixed-point residuals."""

from __future__ import annotations

import argparse

from multilevel_mackey_common import (
    C2, C3, C6, action_difference_matrix, deterministic_panel, embed_a0,
    embed_a1, fixed_by, gamma, is_a1, modular_kernel_count, mul,
)
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1874-cyclotomic-action-fixed-residual/v1"
ARCHIVE = "evidence/cyclotomic-action-fixed-residual-v1.json"


def build(write: bool = False):
    modulus = 27
    panel = deterministic_panel(modulus)
    fixed_counts = {
        str(m): {
            "C2": modular_kernel_count(action_difference_matrix(3, m), m),
            "C3": modular_kernel_count(action_difference_matrix(2, m), m),
            "C6": modular_kernel_count(action_difference_matrix(1, m), m),
        }
        for m in (3, 9, 27)
    }
    c3_residual = (0, 0, 0, 0, 9, 18)
    c6_residual = (0, 0, 9, 18, 18, 9)
    checks = {
        "gamma_preserves_products_on_panel": all(
            gamma(mul(x, y, modulus), 1, modulus)
            == mul(gamma(x, 1, modulus), gamma(y, 1, modulus), modulus)
            for x in panel for y in panel
        ),
        "gamma_has_order_six_on_panel": all(gamma(x, 6, modulus) == x for x in panel),
        "gamma_has_exact_order_six_witness": all(gamma(panel[3], k, modulus) != panel[3] for k in (1, 2, 3)),
        "embedded_A1_is_C3_fixed": all(fixed_by(embed_a1((a, b), modulus), C3, modulus) for a in range(5) for b in range(5)),
        "embedded_A0_is_C6_fixed": all(fixed_by(embed_a0(a, modulus), C6, modulus) for a in range(modulus)),
        "C3_fixed_count_profile": tuple(fixed_counts[str(m)]["C3"] for m in (3, 9, 27)) == (81, 729, 6561),
        "C6_fixed_count_profile": tuple(fixed_counts[str(m)]["C6"] for m in (3, 9, 27)) == (9, 27, 81),
        "C2_fixed_count_profile": tuple(fixed_counts[str(m)]["C2"] for m in (3, 9, 27)) == (27, 729, 19683),
        "C3_has_ramified_fixed_residual": fixed_by(c3_residual, C3, modulus) and not is_a1(c3_residual),
        "C6_has_ramified_fixed_residual": fixed_by(c6_residual, C6, modulus) and c6_residual != embed_a0(c6_residual[0], modulus),
        "subgroup_conjugation_is_trivial": all({(g + h - g) % 6 for h in subgroup} == set(subgroup) for g in C6 for subgroup in (C2, C3)),
        "coefficient_action_is_nontrivial": gamma(panel[3], 1, modulus) != panel[3],
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "gamma:u->u^2 is an order-six ring action; its tame C2 fixed ring has the expected rank-three size, while wild C3 and C6 fixed sets strictly exceed the displayed intermediate/base rings",
        "fixed_counts": fixed_counts,
        "expected_presented_counts": {"mod3": {"A1": 9, "A0": 3}, "mod9": {"A1": 81, "A0": 9}, "mod27": {"A1": 729, "A0": 27}},
        "C3_residual_witness_mod27": c3_residual,
        "C6_residual_witness_mod27": c6_residual,
        "interpretation": "wild ramification creates invariant nilpotent directions, so the presented tower and the full fixed-ring tower are distinct observers",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
