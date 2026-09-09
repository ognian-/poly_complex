#!/usr/bin/env python3
"""Work 2263: strict cocycle law for the three shear chart transitions."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import shear, transition
from valuation_coset_common import compose, variables

IDENTIFIER = "Coh_poly/work2263-strict-apartment-transition-cocycle/v1"
ARCHIVE = "evidence/Strict-apartment-transition-cocycle-v1.json"


def build(write: bool = False):
    identity = variables(2)
    triples = tuple(product(range(3), repeat=3))
    checks = {
        "identity_transitions": all(transition(i, i) == identity for i in range(3)),
        "inverse_transitions": all(compose(transition(j, i), transition(i, j)) == identity for i in range(3) for j in range(3)),
        "strict_cocycle_all_27_triples": all(compose(transition(j, k), transition(i, j)) == transition(i, k) for i, j, k in triples),
        "triple_loop_is_identity": compose(transition(2, 0), compose(transition(1, 2), transition(0, 1))) == identity,
        "transition_parameters_add": all(transition(i, j) == shear(j-i) for i in range(3) for j in range(3)),
        "nontrivial_arrows_exist": transition(0, 1) != identity and transition(1, 2) != identity,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "StrictTripleShearTransitionCocycle",
        "law": "T_jk o T_ij = T_ik",
        "triple_count": len(triples),
        "interpretation": "raw coordinate arrows descend strictly before quotient representatives are chosen",
        "scope": "three explicit tame shear apartments",
        "historical_work_replays": 0,
        "authority": "literal polynomial-map equality",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

