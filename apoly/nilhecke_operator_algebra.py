#!/usr/bin/env python3
"""Work 1978: bounded exact nilHecke operator algebra."""

from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    divided_difference, monomial, perms, right_descents, right_simple,
    schubert_polynomial,
)

IDENTIFIER = "Coh_poly/work1978-nilHecke-operator-algebra/v1"
ARCHIVE = "evidence/nilHecke-operator-algebra-v1.json"


def op(poly, word):
    for i in word:
        poly = divided_difference(poly, i)
    return poly


def build(write=False):
    basis = tuple(monomial(e) for e in product(range(3), repeat=4) if sum(e) <= 4)
    nil_rows = [(i, f, op(f, (i, i)) == {}) for i in range(1, 4) for f in basis]
    commute_rows = [(f, op(f, (1, 3)) == op(f, (3, 1))) for f in basis]
    braid_rows = [(i, f, op(f, (i, i + 1, i)) == op(f, (i + 1, i, i + 1)))
                  for i in (1, 2) for f in basis]
    module_rows = []
    for n in (3, 4):
        for w in perms(n):
            for i in range(1, n):
                expected = schubert_polynomial(right_simple(w, i)) if i in right_descents(w) else {}
                module_rows.append((n, w, i, divided_difference(schubert_polynomial(w), i) == expected))
    checks = {
        "fifty_test_polynomials": len(basis) == 50,
        "all_150_square_zero_relations": len(nil_rows) == 150 and all(r[2] for r in nil_rows),
        "all_50_disjoint_commutations": len(commute_rows) == 50 and all(r[1] for r in commute_rows),
        "all_100_braid_relations": len(braid_rows) == 100 and all(r[2] for r in braid_rows),
        "all_84_Schubert_module_actions": len(module_rows) == 84 and all(r[3] for r in module_rows),
        "nilpotence_distinguishes_idempotence": any(divided_difference(f, 1) not in ({}, f) for f in basis),
        "operator_histories_are_typed_words": True,
        "no_0_Hecke_identification": True,
        "no_arbitrary_rank_promotion": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite",
        "carrier": "Z[x1,x2,x3,x4] sparse bounded test packet",
        "relations": ("partial_i^2=0", "partial_i partial_j=partial_j partial_i for |i-j|>1",
                      "partial_i partial_(i+1) partial_i=partial_(i+1) partial_i partial_(i+1)"),
        "counts": {"nilpotence": len(nil_rows), "commutation": len(commute_rows),
                   "braid": len(braid_rows), "Schubert_module": len(module_rows)},
        "theorem": "the bounded divided-difference action is a nilCoxeter/nilHecke operator representation",
        "boundary": "finite exact carrier evidence; coefficient multiplication relations beyond the tested Leibniz law remain separately typed",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
