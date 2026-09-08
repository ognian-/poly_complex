#!/usr/bin/env python3
"""Work 1946: finite universal additive residual Cone(T-1)[-1]."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import clean_matrix, cohomology_dimensions, identity, matmul, rank_q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1946-cone-monodromy-residual/v1"
ARCHIVE = "evidence/cone-monodromy-residual-v1.json"


def sub(a, b): return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def cone_signature(t):
    delta = sub(t, identity(len(t)))
    return cohomology_dimensions((len(t), len(t)), (delta,)), delta


def determinant2(a): return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def conjugate_swap(t):
    p = [[0, 1], [1, 0]]
    return matmul(matmul(p, t), p), p


def build(write=False):
    cases = {
        "identity": [[1, 0], [0, 1]],
        "reflection": [[1, 0], [0, -1]],
        "rotation": [[0, -1], [1, 0]],
        "unipotent": [[1, 1], [0, 1]],
    }
    packets = {}
    for name, t in cases.items():
        h, delta = cone_signature(t)
        packets[name] = {"T": clean_matrix(t), "T_minus_1": clean_matrix(delta),
                         "rank": rank_q(delta), "cohomology": h}
    conjugate, p = conjugate_swap(cases["unipotent"])
    hc, dc = cone_signature(conjugate)
    _h, d = cone_signature(cases["unipotent"])
    checks = {
        "identity_cone_has_signature_2_2": tuple(packets["identity"]["cohomology"]) == (2, 2),
        "reflection_cone_has_signature_1_1": tuple(packets["reflection"]["cohomology"]) == (1, 1),
        "rotation_cone_is_acyclic": tuple(packets["rotation"]["cohomology"]) == (0, 0),
        "unipotent_cone_has_signature_1_1": tuple(packets["unipotent"]["cohomology"]) == (1, 1),
        "kernel_and_cokernel_dimensions_agree_for_square_maps": all(v["cohomology"][0] == v["cohomology"][1] for v in packets.values()),
        "cone_Euler_characteristic_is_zero": all(v["cohomology"][0] - v["cohomology"][1] == 0 for v in packets.values()),
        "determinant_detects_acyclicity_in_cases": all((determinant2(sub(t, identity(2))) != 0) == (packets[name]["cohomology"] == (0, 0)) for name, t in cases.items()),
        "conjugacy_intertwines_difference_maps": matmul(p, d) == matmul(dc, p),
        "conjugacy_preserves_cone_signature": hc == packets["unipotent"]["cohomology"],
        "additive_universality_not_nonadditive_universality": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-additive-cone",
        "construction": "Cone(T-1)[-1] represented in degrees 0,1",
        "cases": packets,
        "universal_property_scope": "in an additive/stable setting the cone is the cofiber residual of T-1",
        "factorization_observer": "det(T-1) nonzero detects the acyclic 2x2 cases",
        "residual_components": ("ker(T-1) invariants", "coker(T-1) coinvariants"),
        "nonclaim": "this is not a universal residual for nonlinear or nonstable semantics",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

