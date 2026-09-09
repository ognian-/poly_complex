#!/usr/bin/env python3
"""Work 2237: exact two-factorization relation disk."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import (
    add, compose, degree_tuple, map_key, mul, power, scale, substitute,
    variables,
)

IDENTIFIER = "Coh_poly/work2237-tame-factorization-relation-disk/v1"
ARCHIVE = "evidence/Tame-factorization-relation-disk-v1.json"


def relation_maps():
    x, y, z = variables(3); identity = (x, y, z)
    P = add(power(y, 2), mul(y, z)); Q = power(z, 2)
    shifted = substitute(P, (x, add(y, scale(-1, Q)), z))
    A = (add(x, P), y, z); Ai = (add(x, scale(-1, P)), y, z)
    B = (x, add(y, Q), z); Bi = (x, add(y, scale(-1, Q)), z)
    C = (add(x, shifted), y, z); Ci = (add(x, scale(-1, shifted)), y, z)
    left, right = compose(B, A), compose(C, B)
    right_inverse = compose(Bi, Ci)
    loop = compose(right_inverse, left)
    return locals()


def build(write: bool = False):
    r = relation_maps()
    checks = {
        "A_inverse_exact": compose(r["Ai"], r["A"]) == r["identity"],
        "B_inverse_exact": compose(r["Bi"], r["B"]) == r["identity"],
        "C_inverse_exact": compose(r["Ci"], r["C"]) == r["identity"],
        "two_factorizations_equal": r["left"] == r["right"],
        "boundary_composite_identity": r["loop"] == r["identity"],
        "intermediate_coordinate_systems_distinct": map_key(r["A"]) != map_key(r["B"]),
        "paths_have_different_peak_degree": max(degree_tuple(r["A"])) == 2 and max(degree_tuple(r["C"])) == 4,
        "third_coordinate_fixed_throughout": all(m[2] == r["z"] for m in (r["A"], r["B"], r["C"], r["left"])),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteTameTwoFactorizationRelationDisk",
        "identity": "B after A = C after B",
        "P": "y^2+yz", "Q": "z^2",
        "boundary_word_evaluates_to": "identity",
        "path_peak_degrees": (2, 4),
        "retained_partial_coordinate": "[z]",
        "authority": "exact sparse rational-polynomial equality",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
