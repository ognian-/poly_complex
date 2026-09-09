#!/usr/bin/env python3
"""Work 2242: exact ring factorization, valuation walls, and relation paths."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from tame_factorization_relation_disk import relation_maps
from valuation_coset_common import add, leading_support, mul, power, valuation, variables

IDENTIFIER = "Coh_poly/work2242-polynomial-factorization-valuation-synthesis/v1"
ARCHIVE = "evidence/Polynomial-factorization-valuation-synthesis-v1.json"


def build(write: bool = False):
    x, y, z = variables(3)
    P = add(power(y, 2), mul(y, z)); Q = power(z, 2)
    factor_P = mul(y, add(y, z)); factor_Q = mul(z, z)
    weights = tuple(product(range(1, 6), repeat=2))
    # Lift b,c to a harmless x weight.
    predicted = all(-valuation(P, (1, b, c)) == b + max(b, c) for b, c in weights)
    wall = tuple((b, c) for b, c in weights if b == c)
    left = tuple((b, c) for b, c in weights if b > c)
    right = tuple((b, c) for b, c in weights if c > b)
    relation = relation_maps()
    checks = {
        "P_factorization_exact": P == factor_P,
        "Q_factorization_exact": Q == factor_Q,
        "weighted_degree_formula_exact": predicted,
        "wall_has_five_integral_points": len(wall) == 5,
        "y2_leads_on_b_greater_c_side": all(leading_support(P, (1, b, c)) == ((0, 2, 0),) for b, c in left),
        "yz_leads_on_c_greater_b_side": all(leading_support(P, (1, b, c)) == ((0, 1, 1),) for b, c in right),
        "both_monomials_lead_on_wall": all(len(leading_support(P, (1, b, c))) == 2 for b, c in wall),
        "composition_factorizations_remain_distinct": relation["A"] != relation["B"] and relation["left"] == relation["right"],
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FactorizationValuationWallSynthesis",
        "factorizations": ("P=y(y+z)", "Q=z*z", "B after A=C after B"),
        "weighted_degree": "deg(P)=b+max(b,c)", "leading_wall": "b=c",
        "typed_distinction": "ring factorization is not automorphism-path uniqueness",
        "authority": "exact finite sparse-polynomial synthesis",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

