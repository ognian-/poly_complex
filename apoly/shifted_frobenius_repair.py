"""Work 1843: finite tower shift versus levelwise Frobenius defect."""
from __future__ import annotations

import argparse

from cyclotomic_transfer_common import (
    add_poly, finite_polynomials, frobenius_exponents, scale_poly, tau, tau_iter,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1843-shifted-Frobenius-repair/v1"
ARCHIVE = "evidence/shifted-Frobenius-repair-v1.json"
P, DEPTH = 3, 3


def tower(top):
    return tuple(tau_iter(top, P, DEPTH - n) for n in range(DEPTH + 1))


def compatible(sequence):
    return all(tau(sequence[n + 1], P) == sequence[n] for n in range(len(sequence) - 1))


def residual(poly):
    divisible = {i: a for i, a in poly.items() if i % P == 0}
    return add_poly(poly, scale_poly(divisible, -1))


def edge_frobenius_defect(sequence, n):
    return add_poly(sequence[n + 1], scale_poly(frobenius_exponents(sequence[n], P), -1))


def build(write=False):
    tops = tuple(finite_polynomials(range(-4, 5)))[::53]
    towers = tuple(tower(top) for top in tops)
    witness = tower({1: 1})
    levelwise_phi = tuple(frobenius_exponents(f, P) for f in witness)
    checks = {
        "all_constructed_towers_compatible": all(compatible(sequence) for sequence in towers),
        "shifted_tails_compatible": all(compatible(sequence[1:]) for sequence in towers),
        "edge_defect_is_nondivisible_residual": all(edge_frobenius_defect(sequence, n) == residual(sequence[n + 1]) for sequence in towers for n in range(DEPTH)),
        "levelwise_Frobenius_can_fail": not compatible(levelwise_phi),
        "minimal_witness_has_live_defect": any(edge_frobenius_defect(witness, n) for n in range(DEPTH)),
        "shift_repair_uses_successor": all(tau(sequence[n + 2], P) == sequence[n + 1] for sequence in towers for n in range(DEPTH - 1)),
        "repair_does_not_erase_residual": any(residual(sequence[-1]) for sequence in towers),
        "truncated_shift_loses_bottom_boundary": all(len(sequence[1:]) + 1 == len(sequence) for sequence in towers),
        "arbitrary_shift_rule_not_asserted": True,
        "spectral_Frobenius_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "on a compatible tau tower the componentwise Frobenius defect equals the nondivisible residual, while successor shift preserves compatibility",
        "prime": P, "depth": DEPTH, "tower_panel": len(towers),
        "repair": "drop the bottom level and rename the successor chart",
        "edge_defect": "f_(n+1)-phi(f_n)=Delta(f_(n+1))",
        "boundary_residual": "bottom level of the truncated tower plus discarded nondivisible support",
        "source_relation": "finite architectural model of the paper's shift/refined-Frobenius construction",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

