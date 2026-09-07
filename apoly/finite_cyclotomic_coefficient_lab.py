#!/usr/bin/env python3
"""Work 1847: exhaustive finite cyclotomic coefficient laboratory."""

from __future__ import annotations

import argparse

from finite_cyclotomic_residual_common import (
    ELEMENTS, MODULUS, ONE, PI, ZETA, add, conjugate, embed, is_unit,
    mu3_action, mu3_orbit, mul, multiplication_matrix, norm, orbit_product,
    pi_power_ideal, pi_valuation, power, trace, v3,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1847-finite-cyclotomic-coefficient-lab/v1"
ARCHIVE = "evidence/finite-cyclotomic-coefficient-lab-v1.json"


def build(write: bool = False):
    ideal_sizes = [len(pi_power_ideal(k)) for k in range(7)]
    orbit_distribution: dict[int, int] = {}
    orbits = {mu3_orbit(x) for x in ELEMENTS}
    for orbit in orbits:
        orbit_distribution[len(orbit)] = orbit_distribution.get(len(orbit), 0) + 1

    trace_additive = all(trace(add(x, y)) == (trace(x) + trace(y)) % MODULUS for x in ELEMENTS for y in ELEMENTS)
    norm_multiplicative = all(norm(mul(x, y)) == norm(x) * norm(y) % MODULUS for x in ELEMENTS for y in ELEMENTS)
    matrix_observer = all(
        (m := multiplication_matrix(x))
        and (m[0][0] + m[1][1]) % MODULUS == trace(x)
        and (m[0][0] * m[1][1] - m[0][1] * m[1][0]) % MODULUS == norm(x)
        for x in ELEMENTS
    )
    noninvariant_trace = next(
        x for x in ELEMENTS if trace(mu3_action(1, x)) != trace(x)
    )
    checks = {
        "ring_has_729_elements": len(ELEMENTS) == 729,
        "zeta_has_exact_order_three": power(ZETA, 3) == ONE and ZETA != ONE,
        "conjugation_is_involution": all(conjugate(conjugate(x)) == x for x in ELEMENTS),
        "trace_is_additive_exhaustively": trace_additive,
        "norm_is_multiplicative_exhaustively": norm_multiplicative,
        "matrix_trace_and_determinant_agree": matrix_observer,
        "norm_is_mu3_invariant": all(norm(mu3_action(j, x)) == norm(x) for x in ELEMENTS for j in range(3)),
        "trace_is_not_mu3_invariant": trace(mu3_action(1, noninvariant_trace)) != trace(noninvariant_trace),
        "pi_ideal_sizes_show_six_layers": ideal_sizes == [729, 243, 81, 27, 9, 3, 1],
        "norm_valuation_is_truncated_pi_depth": all(v3(norm(x)) == min(3, pi_valuation(x)) for x in ELEMENTS),
        "unit_test_matches_norm": all(is_unit(x) == (norm(x) % 3 != 0) for x in ELEMENTS),
        "orbit_product_is_cube": all(orbit_product(x) == power(x, 3) for x in ELEMENTS),
        "field_norm_and_orbit_product_are_distinct": any(orbit_product(x) != embed(norm(x)) for x in ELEMENTS),
        "deep_ramification_is_lost_by_base_norm": len({pi_valuation(x) for x in ELEMENTS if norm(x) == 0}) > 1,
        "perfectoid_or_spectral_claim_not_made": True,
    }
    valuation_distribution = {
        str(k): sum(pi_valuation(x) == k for x in ELEMENTS) for k in range(7)
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the ramified cyclotomic Artin ring has exact finite-free trace/norm, a distinct scalar mu3 action, and a six-layer pi filtration whose last depths collapse under base norm valuation",
        "ring": "(Z/27Z)[zeta]/(zeta^2+zeta+1)",
        "elements": len(ELEMENTS),
        "ideal_sizes": ideal_sizes,
        "valuation_distribution": valuation_distribution,
        "mu3_orbit_distribution": orbit_distribution,
        "noninvariant_trace_witness": {
            "x": noninvariant_trace,
            "trace_x": trace(noninvariant_trace),
            "trace_zeta_x": trace(mu3_action(1, noninvariant_trace)),
        },
        "operations_kept_distinct": ("quadratic trace", "quadratic norm", "scalar mu3 action", "mu3 orbit product"),
        "boundary": "finite ramified Artin quotient only",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
