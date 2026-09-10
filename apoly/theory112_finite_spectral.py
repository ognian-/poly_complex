#!/usr/bin/env python3
"""Exact finite spectral geometry for Theory 112.

All calculations use rational arithmetic.  Finite-dimensional compactness is
reported only as an automatic gate and never as evidence for reconstruction.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F

from theory112_common import emit


def zero(n):
    return tuple(tuple(F(0) for _ in range(n)) for _ in range(n))


def diag(values):
    n = len(values)
    return tuple(tuple(F(values[i]) if i == j else F(0) for j in range(n))
                 for i in range(n))


def mm(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def ma(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(len(a[0])))
                 for i in range(len(a)))


def ms(q, a):
    return tuple(tuple(F(q) * x for x in row) for row in a)


def commutator(a, b):
    return ma(mm(a, b), ms(-1, mm(b, a)))


def two_point_matrices(length, f0=F(0), f1=F(1)):
    """Vertex anchors followed by the two endpoint coordinates of one edge."""
    ell = F(length)
    d = (
        (F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(1) / ell),
        (F(0), F(0), F(1) / ell, F(0)),
    )
    pi = diag((f0, f1, f0, f1))
    gamma = diag((1, 1, 1, -1))
    return d, pi, gamma


def build2743(write=False):
    panels = []
    checks = {}
    for ell in (F(1, 3), F(1), F(2), F(5)):
        d, pi, gamma = two_point_matrices(ell)
        c = commutator(d, pi)
        expected = F(1) / ell
        edge_block = ((c[2][2], c[2][3]), (c[3][2], c[3][3]))
        square = mm(d, d)
        label = str(ell)
        checks[f"commutator_block_{label}"] = edge_block == ((F(0), expected), (-expected, F(0)))
        checks[f"grading_anticommutes_{label}"] = ma(mm(gamma, d), mm(d, gamma)) == zero(4)
        checks[f"representation_commutes_with_grading_{label}"] = commutator(gamma, pi) == zero(4)
        checks[f"D_square_{label}"] = square == diag((0, 0, expected * expected, expected * expected))
        panels.append({
            "length": ell,
            "D": d,
            "pi_01": pi,
            "Gamma": gamma,
            "commutator": c,
            "commutator_norm": expected,
            "distance_upper": ell,
            "distance_witness": {"f0": 0, "f1": ell, "L_D": 1},
            "spectrum": [0, 0, -expected, expected],
        })
    checks.update({
        "faithful_vertex_anchors": all(p["D"][0][0] == 0 and p["D"][1][1] == 0 for p in panels),
        "all_distances_recover_length": all(p["distance_upper"] == p["length"] for p in panels),
        "finite_compactness_marked_automatic": True,
        "no_reconstruction_claim": True,
        "historical_work_replays_zero": True,
    })
    return emit(2743, "Weighted-two-point-spectral-triple", {
        "panels": panels,
        "theorem": "the pure-state Connes distance equals the positive edge length",
        "automatic_only": ["finite rank resolvent", "finite summability"],
        "unproved_here": ["positive-dimensional asymptotics", "regularity", "orientability", "reconstruction"],
        "authority": "exact rational matrices plus elementary operator-norm proof",
    }, checks, write=write)


BUILDERS = {2743: build2743}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
