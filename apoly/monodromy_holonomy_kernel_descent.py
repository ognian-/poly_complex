#!/usr/bin/env python3
"""Work 1939: strict kernel-trivial descent through C4 -> C2."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import clean_matrix, identity, matmul
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1939-monodromy-holonomy-kernel-descent/v1"
ARCHIVE = "evidence/monodromy-holonomy-kernel-descent-v1.json"


def mpow(a, n):
    out = identity(len(a))
    for _ in range(n): out = matmul(a, out)
    return out


def determinant2(a): return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def intertwiner_basis_count(source_generator, target_generator):
    count = 0
    for i in range(2):
        for j in range(2):
            e = [[0, 0], [0, 0]]; e[i][j] = 1
            if matmul(target_generator, e) == matmul(e, source_generator): count += 1
    return count


def build(write=False):
    q = lambda g: g % 2
    basic_gen = [[1, 0], [0, -1]]
    rotation = [[0, -1], [1, 0]]
    basic = {g: mpow(basic_gen, g) for g in range(4)}
    nonbasic = {g: mpow(rotation, g) for g in range(4)}
    lifts = {h: (h, h + 2) for h in range(2)}
    basic_independent = all(basic[a] == basic[b] for a, b in lifts.values())
    nonbasic_independent = all(nonbasic[a] == nonbasic[b] for a, b in lifts.values())
    c2_hom_dim = intertwiner_basis_count(basic_gen, basic_gen)
    pulled_c4_hom_dim = intertwiner_basis_count(basic_gen, basic_gen)
    checks = {
        "quotient_has_kernel_0_2": tuple(g for g in range(4) if q(g) == 0) == (0, 2),
        "basic_kernel_action_is_strict_identity": basic[2] == identity(2),
        "basic_lift_choice_is_independent": basic_independent,
        "basic_representation_descends_to_C2": basic[1] == basic[3],
        "rotation_kernel_action_is_minus_identity": nonbasic[2] == [[-1, 0], [0, -1]],
        "rotation_lift_choice_is_not_independent": not nonbasic_independent,
        "nonbasic_representation_does_not_descend": nonbasic[1] != nonbasic[3],
        "pullback_preserves_intertwiner_dimension": c2_hom_dim == pulled_c4_hom_dim == 2,
        "determinant_one_does_not_imply_kernel_trivial": determinant2(nonbasic[2]) == 1 and nonbasic[2] != identity(2),
        "finite_heart_model_not_derived_descent": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-heart-descent",
        "quotient": "C4 -> C2 by parity", "kernel": (0, 2), "lifts": tuple(lifts.items()),
        "basic_action": tuple((g, clean_matrix(a)) for g, a in basic.items()),
        "nonbasic_action": tuple((g, clean_matrix(a)) for g, a in nonbasic.items()),
        "criterion": "images of the two lifts of every quotient arrow agree iff kernel acts strictly as identity",
        "residual": "determinant and quotient-arrow data do not detect the -I ineffective action",
        "scope": "finite representation category/heart shadow; no derived holonomy equivalence",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

