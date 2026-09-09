#!/usr/bin/env python3
"""Work 2152: transported cellular boundaries and isotropy."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import homology_ranks, matmul, square_zero

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2152-cellular-local-system-chains/v1"
ARCHIVE="evidence/Cellular-local-system-chains-v1.json"

def triangle(t01,t12,t02):
    d1=((-1,0,-1),(t01,-1,0),(0,t12,t02))
    d2=((1,),(t01,),(-1,))
    return d1,d2,matmul(d1,d2)

def build(write=False):
    fd1,fd2,fcurv=triangle(2,3,6)
    nd1,nd2,ncurv=triangle(2,3,5)
    flat_h=homology_ranks({0:3,1:3,2:1},{1:fd1,2:fd2})
    swap=((0,1),(1,0)); diag=((2,0),(0,3))
    equivariant_defect=tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(matmul(swap,diag),matmul(diag,swap)))
    text=(ROOT/'cellular-local-system-chains.md').read_text()
    checks={
      "transport_boundary_declared":"T_ij" in text,
      "curvature_formula_declared":"T_12 T_01 - T_02" in text,
      "flat_triangle_square_zero":square_zero({1:fd1,2:fd2}),
      "flat_curvature_zero":fcurv==((0,),(0,),(0,)),
      "flat_homology_one_zero_zero":flat_h=={0:1,1:0,2:0},
      "hostile_nonflat_curvature_detected":ncurv==((0,),(0,),(1,)),
      "hostile_nonflat_not_chain":not square_zero({1:nd1,2:nd2}),
      "isotropy_action_not_order":"stored as an action" in text,
      "swap_diagonal_transport_not_equivariant":any(x for row in equivariant_defect for x in row),
      "scalar_rank_one_action_equivariant":(-1)*6==6*(-1),
      "stack_descent_not_overclaimed":"does not assert descent" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "flat_triangle":{"d1":fd1,"d2":fd2,"curvature":fcurv,"homology":flat_h},
      "nonflat_control":{"d1":nd1,"d2":nd2,"curvature":ncurv},
      "isotropy_control":{"action":"coordinate swap","transport":diag,"commutator":equivariant_defect},
      "authority":"finite transported simplicial chains over Q",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

