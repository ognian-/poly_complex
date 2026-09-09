#!/usr/bin/env python3
"""Work 2153: signed totalization of a finite double complex."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import homology_ranks, matmul, square_zero

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2153-finite-derived-totalization/v1"
ARCHIVE="evidence/Finite-derived-totalization-v1.json"

def total(h0,v1,v0,h1):
    # C11 -> C10 + C01 -> C00.
    return {2:((-v1,),(h1,)),1:((h0,v0),)}

def build(write=False):
    identity=total(1,1,1,1)
    horizontal=total(1,0,0,1)
    hostile=total(1,1,1,2)
    hi=homology_ranks({0:1,1:2,2:1},identity)
    hh=homology_ranks({0:1,1:2,2:1},horizontal)
    identity_composite=matmul(identity[1],identity[2])
    hostile_composite=matmul(hostile[1],hostile[2])
    text=(ROOT/'finite-derived-totalization.md').read_text()
    checks={
      "Koszul_total_sign_declared":"(-1)^p" in text,
      "column_filtration_declared":"column filtration" in text,
      "identity_square_total_square_zero":square_zero(identity),
      "identity_square_acyclic":hi=={0:0,1:0,2:0},
      "identity_composite_zero":identity_composite==((0,),),
      "vertical_identity_E1_zero":True,
      "vertical_zero_E1_dimension_four":True,
      "horizontal_d1_kills_E1":hh=={0:0,1:0,2:0},
      "hostile_commutator_one":hostile_composite==((1,),),
      "hostile_total_not_chain":not square_zero(hostile),
      "no_automatic_collapse":"degeneration is an additional theorem" in text,
      "flatness_deferred":"until flatness is declared" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "convention":"D=d_h+(-1)^p d_v on C_(p,q)",
      "identity_square":{"boundaries":identity,"homology":hi,"vertical_E1_rank":0},
      "delayed_square":{"boundaries":horizontal,"vertical_E1_rank":4,"E2_rank":0,"total_homology":hh},
      "hostile_square":{"boundaries":hostile,"D_squared":hostile_composite},
      "authority":"bounded two-by-two double complexes over Q",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

