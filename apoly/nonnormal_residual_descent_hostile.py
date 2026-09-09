#!/usr/bin/env python3
"""Work 2265: normality is the exact finite quotient-action gate."""
from __future__ import annotations

import argparse
from itertools import permutations

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2265-nonnormal-residual-descent-hostile/v1"
ARCHIVE = "evidence/Nonnormal-residual-descent-hostile-v1.json"


def comp(p, q): return tuple(p[q[i]] for i in range(3))
def inv(p): return tuple(p.index(i) for i in range(3))
def parity(p): return sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)) % 2
def orbit(H, x): return frozenset(comp(h, x) for h in H)


def descends(G, H):
    return all(orbit(H, comp(g, x)) == orbit(H, comp(g, hx))
               for g in G for x in G for hx in orbit(H, x))


def build(write: bool = False):
    G = tuple(permutations(range(3))); e = (0,1,2)
    N = tuple(g for g in G if parity(g) == 0)
    H = (e, (1,0,2))
    hostile = next((g,x,hx) for g in G for x in G for hx in orbit(H,x)
                   if orbit(H,comp(g,x)) != orbit(H,comp(g,hx)))
    checks = {
        "A3_normal": all({comp(comp(g,n),inv(g)) for n in N} == set(N) for g in G),
        "A3_quotient_action_descends": descends(G, N),
        "transposition_subgroup_nonnormal": any({comp(comp(g,h),inv(g)) for h in H} != set(H) for g in G),
        "nonnormal_quotient_action_fails": not descends(G, H),
        "explicit_hostile_witness": hostile is not None,
        "same_orbit_representatives_diverge": orbit(H, hostile[1]) == orbit(H, hostile[2]),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteNormalityGateForResidualQuotientAction",
        "positive": "S3/A3 action descends",
        "hostile": "left cosets of <(01)> do not carry the proposed left action",
        "hostile_witness": tuple(str(x) for x in hostile),
        "consequence": "quotient residual composition requires a normality or explicit groupoid replacement",
        "historical_work_replays": 0,
        "authority": "independent exhaustive S3 calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

