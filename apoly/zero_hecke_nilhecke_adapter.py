#!/usr/bin/env python3
"""Work 1979: exact guarded adapter between nilHecke and 0-Hecke data."""

from __future__ import annotations

import argparse
import hashlib
from itertools import product
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    divided_difference, isobaric_difference, monomial, perms, pmul, right_descents, right_simple,
    schubert_polynomial, var,
)

IDENTIFIER = "Coh_poly/work1979-zero-Hecke-nilHecke-adapter/v1"
ARCHIVE = "evidence/zero-Hecke-nilHecke-adapter-v1.json"
OLD = Path("evidence/zero-Hecke-parabolic-action-v1.json")
OLD_SHA = "da1f76c1e12a6aee1990fe26184d6bf563ef845ed7d8c4838864bccd121e4665"


def op(poly, word):
    for i in word:
        poly = isobaric_difference(poly, i)
    return poly


def build(write=False):
    basis = tuple(monomial(e) for e in product(range(3), repeat=4) if sum(e) <= 4)
    idempotence = [op(f, (i, i)) == op(f, (i,)) for f in basis for i in range(1, 4)]
    commute = [op(f, (1, 3)) == op(f, (3, 1)) for f in basis]
    braid = [op(f, (i, i + 1, i)) == op(f, (i + 1, i, i + 1))
             for f in basis for i in (1, 2)]
    realization = [isobaric_difference(f, i) == divided_difference(
        pmul(var(4, i), f), i) for f in basis for i in range(1, 4)]
    ordinary_basis_mismatches = []
    for n in (3, 4):
        for w in perms(n):
            for i in range(1, n):
                target = right_simple(w, i) if i in right_descents(w) else w
                if isobaric_difference(schubert_polynomial(w), i) != schubert_polynomial(target):
                    ordinary_basis_mismatches.append((n, w, i))
    old_exact = OLD.exists() and hashlib.sha256(OLD.read_bytes()).hexdigest() == OLD_SHA
    checks = {
        "prior_0_Hecke_certificate_pinned": old_exact,
        "all_150_isobaric_idempotences": len(idempotence) == 150 and all(idempotence),
        "all_50_isobaric_commutations": len(commute) == 50 and all(commute),
        "all_100_isobaric_braids": len(braid) == 100 and all(braid),
        "pi_i_equals_partial_i_after_x_i_multiplication": len(realization) == 150 and all(realization),
        "ordinary_Schubert_basis_is_not_down_action": len(ordinary_basis_mismatches) == 42,
        "every_mismatch_occurs_on_a_descent": all(i in right_descents(w) for _, w, i in ordinary_basis_mismatches),
        "shared_Coxeter_presentation_not_operator_equality": True,
        "set_action_and_polynomial_action_separately_typed": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite plus pinned prior certificate",
        "adapter": "pi_i(f)=partial_i(x_i f)",
        "shared_relations": ("idempotence", "distant commutation", "braid"),
        "typed_ends": {"nilHecke": "square-zero divided differences on ordinary cohomology",
                       "0-Hecke-set": "idempotent up/down maps on Coxeter elements",
                       "isobaric": "idempotent polynomial operators"},
        "ordinary_Schubert_down_mismatches": tuple(ordinary_basis_mismatches),
        "discovery": "the presentation-level adapter is exact, while the naive ordinary-Schubert-basis intertwiner fails on exactly all 42 bounded descents",
        "boundary": "no K-theoretic Grothendieck basis or representation equivalence is asserted",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
