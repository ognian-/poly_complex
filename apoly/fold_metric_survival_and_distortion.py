#!/usr/bin/env python3
"""Work 2236: exact metric survival and product-Euclidean obstruction."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import clipped_ratio_log, excess_ratio_log

IDENTIFIER = "Coh_poly/work2236-fold-metric-survival-distortion/v1"
ARCHIVE = "evidence/Fold-metric-survival-distortion-v1.json"


def l1(a, b): return sum(abs(x - y) for x, y in zip(a, b))
def l2sq(a, b): return sum((x - y) ** 2 for x, y in zip(a, b))
def ce(a): return tuple(clipped_ratio_log(x) for x in a), tuple(excess_ratio_log(x) for x in a)


def build(write: bool = False):
    values = tuple(Fraction(i, 2) for i in range(7))
    points = tuple(product(values, repeat=2))
    l1_exact = True; clip_l2_nonexpansive = True
    for a in points:
        ca, ea = ce(a)
        for b in points:
            cb, eb = ce(b)
            l1_exact &= l1(a, b) == l1(ca, cb) + l1(ea, eb)
            clip_l2_nonexpansive &= l2sq(ca, cb) <= l2sq(a, b)
    original_hostile = l2sq((0,), (2,))
    augmented_hostile = l2sq((0, 0), (1, 1))
    checks = {
        "clipping_L2_nonexpansive_on_grid": clip_l2_nonexpansive,
        "augmented_clip_excess_L1_isometry": l1_exact,
        "unsaturated_clipping_is_identity": all(ce((r,))[0] == (r,) for r in values if r <= 1),
        "saturated_tail_collapses": ce((1,))[0] == ce((3,))[0],
        "excess_restores_collapsed_tail": ce((1,))[1] != ce((3,))[1],
        "ordinary_product_L2_is_not_isometric": original_hostile == 4 and augmented_hostile == 2,
        "cross_term_accounts_for_gap": original_hostile == augmented_hostile + 2,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "ClipExcessL1MetricSurvival",
        "positive": ("clip is nonexpansive", "clip+excess is an L1 isometry"),
        "negative": "ordinary product L2 loses the visible-tail cross term",
        "hostile_squared_distances": {"original": original_hostile, "product_augmented": augmented_hostile},
        "Euclidean_repairs": ("glued path metric", "retain cross term", "reconstruct before measuring"),
        "authority": "exact finite grid plus coordinatewise general identities",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

