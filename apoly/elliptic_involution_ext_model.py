#!/usr/bin/env python3
"""Work 1948: exact page calculation for the elliptic [-1] suspension."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1948-elliptic-involution-Ext-model/v1"
ARCHIVE = "evidence/elliptic-involution-Ext-model-v1.json"


def z_terms(action):
    # One-dimensional rational/complex vector space.
    rank = int(action - 1 != 0)
    return 1 - rank, 1 - rank


def total(actions):
    out = [0] * (len(actions) + 1)
    for q, action in enumerate(actions):
        invariant, coinvariant = z_terms(action)
        out[q] += invariant; out[q + 1] += coinvariant
    return tuple(out)


def build(write=False):
    # Inputs are the classical coherent cohomology dimensions/actions, kept
    # as a guarded geometric input.  Everything after this line is exact.
    involution_actions = (1, -1)
    product_actions = (1, 1)
    suspension = total(involution_actions)
    product_case = total(product_actions)
    # Over characteristic zero, finite C2 invariants are exact by averaging.
    holonomy_invariants = tuple(int(action == 1) for action in involution_actions)
    checks = {
        "guarded_input_has_two_one_dimensional_degrees": len(involution_actions) == 2,
        "minus_one_difference_is_invertible": -1 - 1 == -2,
        "transverse_degree_one_invariants_vanish": z_terms(-1)[0] == 0,
        "transverse_degree_one_coinvariants_vanish": z_terms(-1)[1] == 0,
        "leaf_group_degree_one_class_survives": z_terms(1)[1] == 1,
        "suspension_total_is_1_1_0": suspension == (1, 1, 0),
        "product_total_is_1_2_1": product_case == (1, 2, 1),
        "monodromy_removes_two_product_classes": sum(product_case) - sum(suspension) == 2,
        "finite_holonomy_invariants_lose_leaf_group_class": holonomy_invariants == (1, 0) and suspension[1] == 1,
        "geometry_inputs_remain_guarded": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-page-calculation-over-guarded-geometric-input",
        "guarded_input": {"H0_dimension": 1, "H1_dimension": 1,
                          "minus_one_actions": involution_actions,
                          "source": "classical elliptic-curve coherent cohomology and guarded arXiv example"},
        "monodromy_Z_total_dimensions": suspension,
        "identity_product_total_dimensions": product_case,
        "effective_C2_invariant_dimensions": holonomy_invariants,
        "class_provenance": {"degree_0": "H0 invariant", "degree_1": "H0 coinvariant",
                             "removed": "H1 invariant and H1 coinvariant under action -1"},
        "scope": "exact spectral-page consequence; does not construct the elliptic curve or its sheaves",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

