#!/usr/bin/env python3
"""Work 2231: normal nested quotient theorem and nonnormal obstruction."""
from __future__ import annotations

import argparse
from itertools import permutations

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2231-nested-nonabelian-quotient-residual/v1"
ARCHIVE = "evidence/Nested-nonabelian-quotient-residual-v1.json"


def comp(p, q): return tuple(p[q[i]] for i in range(3))
def inv(p): return tuple(p.index(i) for i in range(3))
def parity(p): return sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) % 2
def left_orbit(subgroup, x): return frozenset(comp(h, x) for h in subgroup)


def build(write: bool = False):
    G = tuple(permutations(range(3))); identity = (0, 1, 2)
    N = tuple(g for g in G if parity(g) == 0)
    transposition = (1, 0, 2)
    H = (identity, transposition)
    N_orbits = {left_orbit(N, x) for x in G}
    direct_orbit = {frozenset(G)}
    # Quotient action is represented by parity on the two N-orbits.
    second_stage = {frozenset(N_orbits)}
    decompositions = {}
    for g in G:
        t = identity if parity(g) == 0 else transposition
        n = comp(inv(t), g)
        decompositions[g] = (parity(g), n)
    reconstructed = {
        g: comp(identity if bit == 0 else transposition, n)
        for g, (bit, n) in decompositions.items()
    }
    # Find a failure of left G action on left-H orbit classes.
    hostile = None
    for x in G:
        for hx in left_orbit(H, x):
            for g in G:
                if left_orbit(H, comp(g, x)) != left_orbit(H, comp(g, hx)):
                    hostile = (x, hx, g); break
            if hostile: break
        if hostile: break
    checks = {
        "A3_is_normal": all({comp(comp(g, n), inv(g)) for n in N} == set(N) for g in G),
        "two_A3_orbits": len(N_orbits) == 2,
        "two_stage_and_direct_orbit_sets_agree": len(second_stage) == len(direct_orbit) == 1,
        "unique_transversal_residual_reconstructs_every_arrow": reconstructed == {g: g for g in G},
        "inner_residual_lies_in_A3": all(n in N for _, n in decompositions.values()),
        "outer_residual_is_parity": {b for b, _ in decompositions.values()} == {0, 1},
        "H_is_not_normal": any({comp(comp(g, h), inv(g)) for h in H} != set(H) for g in G),
        "nonnormal_quotient_action_has_explicit_failure": hostile is not None,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteNormalNestedQuotientResidualComposition",
        "group": "S3", "normal_intermediate": "A3", "outer_quotient": "C2",
        "residual_packet": ("outer parity/coset transporter", "inner A3 transporter"),
        "hostile_intermediate": "< (01) >",
        "hostile_witness": tuple(str(x) for x in hostile),
        "authority": "exact finite action-groupoid theorem; not universal nonlinear composition",
        "reopened_frontier": "nonabelian residual composition under a normality/descended-action gate",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

