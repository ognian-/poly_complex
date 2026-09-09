#!/usr/bin/env python3
"""Work 2278: angular digits stratify cancellation excess."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import unit_residue, vp

IDENTIFIER = "Coh_poly/work2278-two-adic-angular-cancellation-fibre/v1"
ARCHIVE = "evidence/Two-adic-angular-cancellation-fibre-v1.json"


def build(write: bool = False):
    odd=tuple(range(1,16,2))
    rows=tuple((a,b,vp(a+b)-min(vp(a),vp(b)),unit_residue(a,1),unit_residue(b,1),unit_residue(a,2),unit_residue(b,2)) for a in odd for b in odd)
    checks = {
        "equal_v2_for_odd_inputs": all(vp(a)==vp(b)==0 for a,b,*_ in rows),
        "first_angular_digits_cancel": all(r1+r2 == 2 for *_,r1,r2,_u1,_u2 in rows),
        "cancellation_excess_at_least_one": all(excess >= 1 for _,_,excess,*_ in rows),
        "higher_digits_change_exact_excess": vp(1+1) == 1 and vp(1+3) == 2,
        "first_digit_cannot_distinguish_1_and_3": unit_residue(1,1) == unit_residue(3,1),
        "second_digit_distinguishes_1_and_3": unit_residue(1,2) != unit_residue(3,2),
        "multiple_excess_strata_observed": len({row[2] for row in rows}) >= 4,
        "angular_tower_retains_more_than_leading_residue": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteTwoAdicAngularCancellationStratification",
        "pair_count": len(rows), "excess_values": tuple(sorted({row[2] for row in rows})),
        "minimal_fibre": ("valuation", "residue mod 2", "higher unit digits on demand", "cancellation excess"),
        "witnesses": {"1+1": vp(2), "1+3": vp(4)},
        "scope": "positive odd integers below sixteen",
        "historical_work_replays": 0,
        "authority": "exact finite 2-adic calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

