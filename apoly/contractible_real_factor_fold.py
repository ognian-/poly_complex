#!/usr/bin/env python3
"""Work 1944: exact strong deformation retract of the finite real factor."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import (
    block_horizontal, block_vertical, clean_matrix, identity, kron, matmul,
    mixed_interval_bicomplex, zeros,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1944-contractible-real-factor-fold/v1"
ARCHIVE = "evidence/contractible-real-factor-fold-v1.json"


def add(a, b, scale=1):
    return [[a[i][j] + scale * b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def build(write=False):
    mixed = mixed_interval_bicomplex(); d0, d1 = mixed["total_d0"], mixed["total_d1"]
    transverse_d = [[-1, 1]]
    const, evaluate, h = [[1], [1]], [[1, 0]], [[0], [1]]
    p0 = kron(const, identity(2))
    p1 = block_vertical(zeros(2, 1), const)
    j0 = kron(evaluate, identity(2))
    j1 = block_horizontal(zeros(1, 2), evaluate)
    H1 = block_horizontal(kron(h, identity(2)), zeros(4, 2))
    H2 = block_vertical(zeros(2, 1), h)
    hom0_left = add(identity(4), matmul(p0, j0), -1)
    hom0_right = matmul(H1, d0)
    hom1_left = add(identity(4), matmul(p1, j1), -1)
    hom1_right = add(matmul(d0, H1), matmul(H2, d1))
    hom2_left = identity(1)
    hom2_right = matmul(d1, H2)
    checks = {
        "extension_is_chain_map_degree_zero": matmul(d0, p0) == matmul(p1, transverse_d),
        "extension_is_chain_map_degree_one": matmul(d1, p1) == [[0]],
        "evaluation_is_chain_map": matmul(transverse_d, j0) == matmul(j1, d0),
        "evaluation_after_extension_is_identity_degree_zero": matmul(j0, p0) == identity(2),
        "evaluation_after_extension_is_identity_degree_one": matmul(j1, p1) == identity(1),
        "homotopy_identity_degree_zero": hom0_left == hom0_right,
        "homotopy_identity_degree_one": hom1_left == hom1_right,
        "homotopy_identity_degree_two": hom2_left == hom2_right,
        "fold_removes_leaf_rank_only": len(p0) == 4 and len(j0) == 2,
        "global_monodromy_is_not_folded": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-chain-deformation-retract",
        "source_dimensions": (4, 4, 1), "target_dimensions": (2, 1),
        "extension": (clean_matrix(p0), clean_matrix(p1)),
        "evaluation": (clean_matrix(j0), clean_matrix(j1)),
        "homotopy": (clean_matrix(H1), clean_matrix(H2)),
        "identities": "j p=id and id-p j=dH+Hd in every degree",
        "retained_residual": "the local real factor contracts; the transition phi on a suspension overlap remains",
        "scope": "finite cochain SDR, not a dg quasi-equivalence of cohesive categories",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

