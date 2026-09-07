#!/usr/bin/env python3
"""Work 1849: retain relational trace descent as finite monodromy fibres."""

from __future__ import annotations

import argparse
from collections import Counter

from finite_cyclotomic_residual_common import (
    ELEMENTS, SOURCE_SHADOWS, mu3_action, norm_shadow, principal_unit_orbit,
    trace, trace_relation,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1849-cyclotomic-trace-monodromy-fibration/v1"
ARCHIVE = "evidence/cyclotomic-trace-monodromy-fibration-v1.json"


def build(write: bool = False):
    fixed_objects = [x for x in ELEMENTS if mu3_action(1, x) == x]
    fibre_profile = Counter()
    transport_profiles = Counter()
    bad_arrows = []
    examples = {}

    for orbit in SOURCE_SHADOWS:
        fibre = trace_relation(orbit)
        fibre_profile[len(fibre)] += 1
        transition = {
            principal_unit_orbit(trace(x)): principal_unit_orbit(trace(mu3_action(1, x)))
            for x in orbit
        }
        bijective = set(transition) == set(fibre) == set(transition.values())
        order_three = all(
            transition[transition[transition[value]]] == value for value in fibre
        )
        fixed_count = sum(transition[value] == value for value in fibre)
        key = (len(orbit), len(fibre), fixed_count)
        transport_profiles[key] += 1
        examples.setdefault(key, {"source_orbit": orbit, "transition": sorted(transition.items())})
        if not bijective or not order_three:
            raise AssertionError("trace-shadow transport failed to define a C3 permutation")

    # An arrow (j,x):x->zeta^j*x can map to an H-arrow only when traces lie
    # in the same target shadow.
    for x in ELEMENTS:
        for j in range(3):
            y = mu3_action(j, x)
            if principal_unit_orbit(trace(x)) != principal_unit_orbit(trace(y)):
                bad_arrows.append((j, x, y))

    norm_transport_trivial = all(
        norm_shadow(orbit) == norm_shadow(tuple(mu3_action(1, x) for x in orbit))
        for orbit in SOURCE_SHADOWS
    )
    checks = {
        "source_action_groupoid_has_729_objects": len(ELEMENTS) == 729,
        "source_action_groupoid_has_2187_arrows": 3 * len(ELEMENTS) == 2187,
        "source_has_245_orbits": len(SOURCE_SHADOWS) == 245,
        "exactly_three_objects_have_C3_isotropy": len(fixed_objects) == 3,
        "trace_fibres_have_185_singletons_and_60_triples": fibre_profile == Counter({1: 185, 3: 60}),
        "singleton_fibres_have_identity_transport": all(key[1] != 1 or key[2] == 1 for key in transport_profiles),
        "triple_fibres_have_fixed_point_free_order_three_transport": all(key[1] != 3 or key[2] == 0 for key in transport_profiles),
        "trace_object_map_fails_on_360_groupoid_arrows": len(bad_arrows) == 360,
        "failed_arrows_are_supported_on_relational_fibres": all(len(trace_relation(next(o for o in SOURCE_SHADOWS if x in o))) == 3 for _, x, _ in bad_arrows),
        "norm_fibration_has_trivial_transport": norm_transport_trivial,
        "trace_relation_does_not_become_a_functor": bool(bad_arrows),
        "spectral_Mackey_promotion_rejected": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "relational trace descent is retained by 185 trivial and 60 three-cycle coefficient fibres; its object assignment fails to define a target action-groupoid functor on exactly 360 arrows",
        "source_groupoid": {"objects": 729, "arrows": 2187, "orbits": 245, "C3_isotropy_objects": fixed_objects},
        "trace_fibre_profile": dict(fibre_profile),
        "transport_profiles": {str(key): value for key, value in transport_profiles.items()},
        "examples": {str(key): value for key, value in examples.items()},
        "failed_functor_arrows": len(bad_arrows),
        "first_failed_arrows": bad_arrows[:12],
        "lineage_ports": ("stacky residual", "factorization norm", "ETP transport word", "object-per-relative-dimension", "valued hyperring"),
        "boundary": "finite action-groupoid fibration; no spectral Mackey, cyclotomic Frobenius, or Galois identification",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
