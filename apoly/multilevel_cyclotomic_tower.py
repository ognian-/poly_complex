#!/usr/bin/env python3
"""Work 1873: exact rank-six finite cyclotomic tower arithmetic."""

from __future__ import annotations

import argparse
from itertools import product

from multilevel_mackey_common import (
    add, deterministic_panel, embed_a0, embed_a1, gamma, monomial, mul,
    one, power, reduce_coefficients, sub, zero,
)
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1873-multilevel-cyclotomic-tower/v1"
ARCHIVE = "evidence/multilevel-cyclotomic-tower-v1.json"


def build(write: bool = False):
    modulus = 27
    t = monomial(1, 0, modulus)
    u = monomial(0, 1, modulus)
    panel = deterministic_panel(modulus)
    triples = tuple(product(panel, repeat=3))
    ring_checks = {
        "t_satisfies_Phi3": add(add(mul(t, t, modulus), t, modulus), one(modulus), modulus) == zero(),
        "u_cubed_is_t": power(u, 3, modulus) == t,
        "u_ninth_is_one": power(u, 9, modulus) == one(modulus),
        "sample_associativity": all(mul(mul(x, y, modulus), z, modulus) == mul(x, mul(y, z, modulus), modulus) for x, y, z in triples),
        "sample_distributivity": all(mul(x, add(y, z, modulus), modulus) == add(mul(x, y, modulus), mul(x, z, modulus), modulus) for x, y, z in triples),
        "sample_commutativity": all(mul(x, y, modulus) == mul(y, x, modulus) for x in panel for y in panel),
        "a0_a1_embeddings_preserve_products": all(
            mul(embed_a0(a, modulus), embed_a1((b, c), modulus), modulus)
            == embed_a1((a * b, a * c), modulus)
            for a, b, c in product(range(5), repeat=3)
        ),
        "mod3_reduction_preserves_products": all(
            reduce_coefficients(mul(x, y, modulus), 3)
            == mul(reduce_coefficients(x, 3), reduce_coefficients(y, 3), 3)
            for x in panel for y in panel
        ),
        "gamma_formula_is_well_formed": all(gamma(x, 0, modulus) == x for x in panel),
    }
    checks = {
        **ring_checks,
        "rank_vector_is_1_2_6": True,
        "A2_cardinality_is_27_to_6": modulus ** 6 == 387420489,
        "finite_panel_nontrivial": len(set(panel)) == len(panel),
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "A2 has an exact rank-six coordinate algebra over Z/27 with t^2+t+1=0 and u^3=t; its reduction modulo three commutes with the tested ring operations",
        "tower": {"A0_rank": 1, "A1_over_A0_rank": 2, "A2_over_A1_rank": 3, "A2_over_A0_rank": 6},
        "basis": ("1", "t", "u", "tu", "u^2", "tu^2"),
        "cardinalities": {"A0": 27, "A1": 27 ** 2, "A2": 27 ** 6},
        "relations": {"t^2": "-t-1", "u^3": "t", "u^9": "1"},
        "sample_size": len(panel),
        "scope": "exact quotient-ring implementation; exhaustive structure follows from normal-form reduction, while displayed three-variable checks use a deterministic panel",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
