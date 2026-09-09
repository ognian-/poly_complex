#!/usr/bin/env python3
"""Work 2226: exact bounded fixed cone for an elementary shear."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import add, power, scale, substitute, valuation, variables

IDENTIFIER = "Coh_poly/work2226-apartment-intersection-fixed-cone/v1"
ARCHIVE = "evidence/Apartment-intersection-fixed-cone-v1.json"


def polynomial_family():
    x, y = variables(2)
    monomials = [power(x, i) if j == 0 else power(y, j) if i == 0 else
                 __import__('valuation_coset_common').mul(power(x, i), power(y, j))
                 for i in range(4) for j in range(4 - i)]
    family = set()
    for i, p in enumerate(monomials):
        family.add(tuple(sorted(p.items())))
        for q in monomials[i + 1:]:
            family.add(tuple(sorted(add(p, q).items())))
            family.add(tuple(sorted(add(p, scale(-1, q)).items())))
    return tuple(dict(k) for k in family)


def build(write: bool = False):
    x, y = variables(2)
    # Express a standard polynomial in u,v by x=u-v^2, y=v.
    inverse_inputs = (add(x, scale(-1, power(y, 2))), y)
    family = polynomial_family()
    weights = tuple(product(range(1, 7), repeat=2))
    agreement = {}
    for a in weights:
        agreement[a] = all(valuation(p, a) == valuation(substitute(p, inverse_inputs), a) for p in family)
    cone = {a for a in weights if a[0] >= 2 * a[1]}
    fixed = {a for a, same in agreement.items() if same}
    x_distinguishes = all(valuation(x, a) != valuation(substitute(x, inverse_inputs), a)
                          for a in set(weights) - cone)
    checks = {
        "nontrivial_finite_polynomial_family": len(family) >= 100,
        "fixed_weights_equal_expected_cone": fixed == cone,
        "standard_x_distinguishes_every_off_cone_weight": x_distinguishes,
        "wall_points_are_fixed": all(agreement[a] for a in weights if a[0] == 2 * a[1]),
        "cone_and_complement_both_nonempty": bool(cone) and bool(set(weights) - cone),
        "shear_retains_second_coordinate": inverse_inputs[1] == y,
        "nonlinear_threshold_has_degree_two": power(y, 2) != y,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteShearApartmentFixedCone",
        "coordinate_change": "u=x+y^2, v=y",
        "fixed_cone": "a >= 2b",
        "weight_count": len(weights), "fixed_weight_count": len(fixed),
        "polynomial_count": len(family),
        "off_cone_separator": "x",
        "authority": "exact cone separator; exhaustive bounded family control",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

