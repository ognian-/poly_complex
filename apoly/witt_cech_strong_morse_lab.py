#!/usr/bin/env python3
"""Work 2300: validate the exact shared laboratory."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from witt_cech_strong_morse_common import (
    betti_mod2, cycle_facets, determinant, exp_term_valuations, from_bits,
    hensel_roots, log_term_valuations, qcarry_cocycle, qmul, rank_mod,
    simplex_facets, smith_invariants, sm_facets, witt_add,
)

IDENTIFIER = "Coh_poly/work2300-witt-cech-strong-morse-laboratory/v1"
ARCHIVE = "evidence/Witt-Cech-strong-Morse-exact-laboratory-v1.json"


def build(write=False):
    delta2 = simplex_facets(2)
    sm_delta2 = sm_facets(delta2)
    checks = {
        "Bareiss_determinant": determinant(((2, 1), (1, 2))) == 3,
        "Smith_invariants": smith_invariants(((2, 0), (0, 6))) == (2, 6),
        "modular_rank": rank_mod(((1, 1), (1, 1)), 2) == 1,
        "Q8_noncommutative": qmul(1, 2) != qmul(2, 1),
        "Q8_carry_cocycle": all(qcarry_cocycle(a, b, c) for a in range(4) for b in range(4) for c in range(4)),
        "Witt_roundtrip": all(from_bits(tuple((x >> i) & 1 for i in range(3))) == x for x in range(8)),
        "Witt_addition_mod8": all(from_bits(witt_add(tuple((a >> i) & 1 for i in range(3)), tuple((b >> i) & 1 for i in range(3)))) == (a + b) % 8 for a in range(8) for b in range(8)),
        "Hensel_tower": len(hensel_roots()) == 8,
        "strong_matching_computed_not_encoded": betti_mod2(sm_delta2) == (1, 4, 0),
        "cycle_constructor": len(cycle_facets(6)) == 6,
        "padic_domains_visible": min(exp_term_valuations(4)) >= 2 and min(log_term_valuations(2)) >= 1,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "laboratory": "exact integer, finite-group, Witt, simplicial, metric, and valuation operations",
        "sm_delta2_facets": len(sm_delta2),
        "sm_delta2_betti_F2": betti_mod2(sm_delta2),
        "source_formulas_hardcoded": False,
        "authority": "exact finite laboratory",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
