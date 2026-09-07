#!/usr/bin/env python3
"""Work 1855: Kähler differential, dlog torsor, and integral fibres."""

from __future__ import annotations

import argparse
from collections import Counter

from finite_cyclotomic_residual_common import (
    ELEMENTS, PRINCIPAL_EXTENSION_UNITS, SOURCE_SHADOWS, ZETA, add, elt,
    is_unit, mu3_action, mul, p_adic_log, pi_power_ideal, power,
    principal_inverse, trace_relation,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1855-finite-de-rham-relative-fold/v1"
ARCHIVE = "evidence/finite-de-rham-relative-fold-v1.json"


def residue(x):
    """R/(2*zeta+1) -> F3, where zeta maps to one."""
    return (x[0] + x[1]) % 3


def differential(x):
    return x[1] % 3


def unit_inverse(x):
    # x^-1=conj(x)/Nm(x) could also be used.  The finite unit group has
    # exponent dividing 486; direct powering is independent of that formula.
    return power(x, 485)


def dlog(x):
    if not is_unit(x):
        raise ValueError("dlog requires a unit")
    return residue(unit_inverse(x)) * differential(x) % 3


def build(write: bool = False):
    units = tuple(x for x in ELEMENTS if is_unit(x))
    delta = elt(1, 2)  # 1+2*zeta = 2*zeta+1
    delta_ideal = frozenset(mul(delta, x) for x in ELEMENTS)
    kernel = tuple(x for x in ELEMENTS if differential(x) == 0)
    antiderivative_counts = Counter(differential(x) for x in ELEMENTS)

    unit_orbits = tuple(orbit for orbit in SOURCE_SHADOWS if all(is_unit(x) for x in orbit))
    nonunit_orbits = tuple(orbit for orbit in SOURCE_SHADOWS if not any(is_unit(x) for x in orbit))
    unit_trace_profile = Counter(len(trace_relation(orbit)) for orbit in unit_orbits)
    nonunit_trace_profile = Counter(len(trace_relation(orbit)) for orbit in nonunit_orbits)

    checks = {
        "delta_squared_is_minus_three": mul(delta, delta) == elt(-3, 0),
        "different_ideal_equals_ramification_ideal": delta_ideal == pi_power_ideal(1),
        "Omega_has_three_elements": len(ELEMENTS) // len(delta_ideal) == 3,
        "Leibniz_rule_exhaustive": all(differential(mul(x, y)) == (residue(x) * differential(y) + residue(y) * differential(x)) % 3 for x in ELEMENTS for y in ELEMENTS),
        "de_Rham_H0_has_243_elements": len(kernel) == 243,
        "de_Rham_H1_vanishes": set(differential(x) for x in ELEMENTS) == {0, 1, 2},
        "each_form_has_243_antiderivatives": antiderivative_counts == Counter({0: 243, 1: 243, 2: 243}),
        "there_are_486_units": len(units) == 486,
        "dlog_is_multiplicative_to_additive": all(dlog(mul(x, y)) == (dlog(x) + dlog(y)) % 3 for x in units for y in units),
        "dlog_is_surjective_with_equal_fibres": Counter(dlog(x) for x in units) == Counter({0: 162, 1: 162, 2: 162}),
        "dlog_zeta_is_one": dlog(ZETA) == 1,
        "mu3_transport_is_dlog_translation": all(dlog(mu3_action(1, x)) == (dlog(x) + 1) % 3 for x in units),
        "each_unit_orbit_has_unique_zero_response": all(sum(dlog(x) == 0 for x in orbit) == 1 for orbit in unit_orbits),
        "unit_trace_fibres_are_singleton": len(unit_orbits) == 162 and unit_trace_profile == Counter({1: 162}),
        "triple_trace_fibres_are_nonunit": nonunit_trace_profile[3] == 60,
        "principal_units_have_zero_dlog": all(dlog(x) == 0 for x in PRINCIPAL_EXTENSION_UNITS),
        "padic_log_still_distinguishes_principal_units": len({p_adic_log(x) for x in PRINCIPAL_EXTENSION_UNITS}) == 81,
        "derived_de_Rham_source_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "Omega^1_R/A is F3*d zeta; dlog gives an affine coordinate on every unit mu3 orbit but kills the entire thick principal-unit subgroup",
        "Omega_cardinality": 3,
        "de_Rham_cohomology_cardinalities": {"H0": len(kernel), "H1": 1},
        "antiderivative_fibre_sizes": dict(antiderivative_counts),
        "unit_dlog_distribution": dict(Counter(dlog(x) for x in units)),
        "unit_trace_profile": dict(unit_trace_profile),
        "nonunit_trace_profile": dict(nonunit_trace_profile),
        "complementary_observers": ("dlog monodromy on units", "relational trace monodromy on nonunits"),
        "lost_first_order_data": "all 81 principal units have dlog zero but distinct p-adic logarithms",
        "boundary": "finite relative Kahler/de Rham complex; not Hodge-completed derived de Rham",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
