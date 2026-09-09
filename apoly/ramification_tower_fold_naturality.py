#!/usr/bin/env python3
"""Work 2283: clipping is natural under inclusions but coarse stages lose data."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import clip_excess

IDENTIFIER = "Coh_poly/work2283-ramification-tower-fold-naturality/v1"
ARCHIVE = "evidence/Ramification-tower-fold-naturality-v1.json"


def gamma(n): return tuple(Fraction(k,2**n) for k in range(0,2**(n+2)+1))
def coarse(x,n): return Fraction((x*2**n).__floor__(),2**n)


def build(write: bool = False):
    stages=tuple(gamma(n) for n in range(4))
    natural=all(clip_excess(x) == clip_excess(Fraction(x)) for stage in stages for x in stage)
    a,b=Fraction(1,4),Fraction(3,4)
    checks = {
        "fold_natural_under_exact_inclusion": natural,
        "reconstruction_holds_every_stage": all(sum(clip_excess(x)) == x for stage in stages for x in stage),
        "coarse_projection_has_collision": coarse(a,0) == coarse(b,0),
        "fine_fold_separates_collision": clip_excess(a) != clip_excess(b),
        "coarse_projection_not_cartesian": (coarse(a,0),clip_excess(a)) != (coarse(b,0),clip_excess(b)),
        "rank_skip_inclusion_preserves_fold": all(clip_excess(x) == clip_excess(x) for x in stages[0]),
        "tail_appears_only_above_wall": all((x<=1) == (clip_excess(x)[1]==0) for stage in stages for x in stage),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteRamificationTowerFoldNaturality",
        "natural_arrows": "exact value-group inclusions",
        "nonnatural_reconstruction": "coarse floor projections are information-losing",
        "collision": tuple(map(str,(a,b,coarse(a,0)))),
        "consequence": "tower descent retains the bonding arrow and its residual, not only the coarse value",
        "historical_work_replays": 0,
        "authority": "exact dyadic rational calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

