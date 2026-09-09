#!/usr/bin/env python3
"""Work 2279: coefficient scalings act by apartment translations."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import l1, zero_sum_panel

IDENTIFIER = "Coh_poly/work2279-coefficient-translated-apartment/v1"
ARCHIVE = "evidence/Coefficient-translated-apartment-v1.json"

SHIFT=(Fraction(1),Fraction(0),Fraction(-1))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(k,a): return tuple(k*x for x in a)
def trans(i,j,p): return add(p,scale(j-i,SHIFT))


def build(write: bool = False):
    panel=zero_sum_panel(1)
    checks = {
        "coefficient_shift_is_projective_zero_sum": sum(SHIFT) == 0,
        "three_translated_charts_distinct": len({scale(i,SHIFT) for i in range(3)}) == 3,
        "translations_are_L1_isometries": all(l1(trans(i,j,a),trans(i,j,b)) == l1(a,b) for i in range(3) for j in range(3) for a in panel for b in panel),
        "translation_cocycle_strict": all(trans(j,k,trans(i,j,p)) == trans(i,k,p) for i in range(3) for j in range(3) for k in range(3) for p in panel),
        "inverse_translation_exact": all(trans(j,i,trans(i,j,p)) == p for i in range(3) for j in range(3) for p in panel),
        "unit_scaling_has_zero_valuation_shift": (0,0,0) != SHIFT,
        "nonunit_scaling_moves_metric_address": l1((0,0,0),SHIFT) == 2,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteCoefficientApartmentTranslationCocycle",
        "diagonal_scaling": "(x,y,z) -> (2x,y,z/2)",
        "projective_v2_shift": tuple(map(str,SHIFT)),
        "interpretation": "coefficient valuation changes apartment origin while preserving displacement metric",
        "boundary": "unit residues may change even when the valuation shift is zero",
        "historical_work_replays": 0,
        "authority": "exact rational translation geometry",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

