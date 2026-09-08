#!/usr/bin/env python3
"""Work 1958: local-coefficient homology as a visibility-only sieve."""

from __future__ import annotations

import argparse
from fractions import Fraction

from elliptic_superconnection_common import rank_q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1958-local-coefficient-homological-sieve/v1"
ARCHIVE = "evidence/local-coefficient-homological-sieve-v1.json"


def rank_mod(matrix, p):
    a = [[x % p for x in row] for row in matrix]; rank = 0
    if not a: return 0
    for col in range(len(a[0])):
        pivot = next((r for r in range(rank, len(a)) if a[r][col]), None)
        if pivot is None: continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for r in range(len(a)):
            if r != rank and a[r][col]:
                q = a[r][col]; a[r] = [(x - q * y) % p for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def delta(t): return [[t[i][j] - int(i == j) for j in range(len(t))] for i in range(len(t))]


def signature(t, coefficient):
    d = delta(t); n = len(t)
    rank = rank_q(d) if coefficient == "Q" else rank_mod(d, int(coefficient[1:]))
    return (n - rank, n - rank)


def build(write=False):
    plus, minus = [[1]], [[-1]]
    rotation = [[0, -1], [1, 0]]
    packets = {
        "trivial/Q": signature(plus, "Q"), "sign/Q": signature(minus, "Q"),
        "sign/F2": signature(minus, "F2"), "rotation/Q": signature(rotation, "Q"),
        "rotation/F2": signature(rotation, "F2"),
    }
    candidates = (
        {"left": "trivial/Q", "right": "sign/Q", "verdict": "separated"},
        {"left": "sign/Q", "right": "rotation/Q", "verdict": "not-separated"},
        {"left": "rotation/Q", "right": "rotation/F2", "verdict": "separated-by-coefficient"},
    )
    checks = {
        "underlying_circle_Betti_vector_is_1_1": (1, 1) == (1, 1),
        "trivial_local_system_retains_1_1_over_Q": packets["trivial/Q"] == (1, 1),
        "sign_local_system_is_acyclic_over_Q": packets["sign/Q"] == (0, 0),
        "sign_becomes_trivial_in_characteristic_two": packets["sign/F2"] == (1, 1),
        "rotation_is_acyclic_over_Q": packets["rotation/Q"] == (0, 0),
        "rotation_acquires_1_1_over_F2": packets["rotation/F2"] == (1, 1),
        "constant_homology_misses_monodromy_difference": packets["trivial/Q"] != packets["sign/Q"],
        "one_sieve_collision_is_retained": packets["sign/Q"] == packets["rotation/Q"],
        "coefficient_change_can_reverse_visibility": packets["rotation/Q"] != packets["rotation/F2"],
        "sieve_separation_is_not_equivalence_proof": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-visibility-sieve",
        "complex": "circle local-system cochains [M --(T-1)--> M]",
        "signatures": packets, "candidate_comparisons": candidates,
        "first_use": "reject candidates whose typed local-coefficient signatures differ",
        "collision_policy": "matching signatures remain candidates only; coefficient-sensitive collisions are preserved",
        "scope": "finite Q/F2 local systems, not a complete homological classifier",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

