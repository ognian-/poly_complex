#!/usr/bin/env python3
"""Work 2282: finite value-group shadows of a deeply ramified root tower."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2282-ramified-value-group-tower/v1"
ARCHIVE = "evidence/Ramified-value-group-tower-v1.json"


def gamma(n,R=2): return {Fraction(k,2**n) for k in range(-R*2**n,R*2**n+1)}


def build(write: bool = False):
    stages=tuple(gamma(n) for n in range(5))
    checks = {
        "five_finite_value_group_windows": len(stages) == 5,
        "bonding_inclusions_nested": all(stages[n] <= stages[n+1] for n in range(4)),
        "each_refinement_strict": all(stages[n] < stages[n+1] for n in range(4)),
        "rank_skip_equals_composed_inclusion": stages[0] <= stages[2] and stages[0] <= stages[1] <= stages[2],
        "new_half_step_each_stage": all(Fraction(1,2**(n+1)) in stages[n+1] and Fraction(1,2**(n+1)) not in stages[n] for n in range(4)),
        "denominator_records_ramification_rank": all(all(x.denominator <= 2**n for x in stages[n]) for n in range(5)),
        "no_finite_stage_is_the_union": all(any(x not in stages[n] for x in stages[-1]) for n in range(4)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteDyadicRamificationValueGroupTower",
        "stages": tuple({"n":n,"points":len(s),"step":str(Fraction(1,2**n))} for n,s in enumerate(stages)),
        "interpretation": "valuation shadows of adjoining compatible 2-power roots of a uniformizer",
        "boundary": "finite grids and their union are neither a completed field nor a perfectoid space",
        "historical_work_replays": 0,
        "authority": "exact finite rational-set inclusions",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

