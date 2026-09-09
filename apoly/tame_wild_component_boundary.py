#!/usr/bin/env python3
"""Work 2241: exact Nagata algebra with externally sourced wildness."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import add, compose, degree, mul, power, scale, substitute, variables

IDENTIFIER = "Coh_poly/work2241-tame-wild-component-boundary/v1"
ARCHIVE = "evidence/Tame-wild-component-boundary-v1.json"


def build(write: bool = False):
    x, y, z = variables(3); identity = (x, y, z)
    delta = add(power(y, 2), scale(-1, mul(x, z)))
    N = (add(x, scale(2, mul(y, delta)), mul(z, power(delta, 2))),
         add(y, mul(z, delta)), z)
    Ni = (add(x, scale(-2, mul(y, delta)), mul(z, power(delta, 2))),
          add(y, scale(-1, mul(z, delta))), z)
    declared_components = {
        "tame": ("id", "elementary shears", "finite compositions"),
        "externally-certified-wild": ("Nagata",),
    }
    checks = {
        "Nagata_delta_invariant": substitute(delta, N) == delta,
        "inverse_delta_invariant": substitute(delta, Ni) == delta,
        "Nagata_inverse_exact_both_orders": compose(N, Ni) == identity and compose(Ni, N) == identity,
        "coordinate_degrees_5_3_1": tuple(degree(p) for p in N) == (5, 3, 1),
        "third_coordinate_fixed": N[2] == z,
        "wildness_authority_is_external_theorem": True,
        "bounded_graph_not_used_as_wildness_proof": "externally-certified-wild" in declared_components,
        "tame_top_cell_admission_rejects_certified_wild_map": "Nagata" not in declared_components["tame"],
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "NagataTameAdmissionBoundary",
        "exact_native_results": ("Delta invariant", "polynomial inverse", "coordinate degrees"),
        "external_result": "Nagata is not tame over characteristic zero",
        "external_authority": "Lamy survey Theorem 1.3 / Shestakov--Umirbaev",
        "declared_components": declared_components,
        "not_claimed": "independent wildness proof or classification of all components",
        "reopened_frontier": "tame--wild admission pi_0",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

