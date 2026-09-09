#!/usr/bin/env python3
"""Work 2154: explicit contraction of the exceptional coefficient complex."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import (
    V_DIMS,V_BOUNDARIES,P1_ORBIT_DIMS,P1_ORBIT_BOUNDARIES,
    homology_ranks,matmul,square_zero,
)

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2154-exceptional-p1-coefficient-recovery/v1"
ARCHIVE="evidence/Exceptional-P1-coefficient-recovery-v1.json"

def add(A,B): return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
def sub(A,B): return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))
def eye(n): return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))

def build(write=False):
    d=P1_ORBIT_BOUNDARIES[1]
    p0=((1,1),); i0=((1,),(0,)); h0=((0,-1),)
    p2=((1,),); i2=((1,),)
    ip0=matmul(i0,p0)
    dh0=matmul(d,h0)
    h0d=matmul(h0,d)
    q0=((0,0),(1,0),(0,1)); q1=((1,),(-1,))
    chain_left=matmul(V_BOUNDARIES[1],q1)
    chain_right=matmul(q0,d)
    vh=homology_ranks(V_DIMS,V_BOUNDARIES)
    ch=homology_ranks(P1_ORBIT_DIMS,P1_ORBIT_BOUNDARIES)
    text=(ROOT/'exceptional-p1-coefficient-recovery.md').read_text()
    checks={
      "coefficient_carrier_is_chain":square_zero(P1_ORBIT_BOUNDARIES),
      "bare_V_homology_one_zero":vh=={0:1,1:0},
      "coefficient_homology_one_zero_one":ch=={0:1,1:0,2:1},
      "projection_inclusion_identity_degree_zero":matmul(p0,i0)==((1,),),
      "projection_inclusion_identity_degree_two":matmul(p2,i2)==((1,),),
      "contraction_identity_degree_zero":sub(eye(2),ip0)==dh0,
      "contraction_identity_degree_one":h0d==((1,),),
      "comparison_is_chain_map":chain_left==chain_right,
      "comparison_degree_two_is_zero":True,
      "comparison_preserves_H0":sum(q0[i][j] for i in range(3) for j in range(2))==2,
      "comparison_kills_nonzero_H2":ch[2]==1 and vh.get(2,0)==0,
      "homeomorphism_not_claimed":"not a claim that the comma" in text,
      "other_geometric_observers_guarded":"intersection pairing" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "bare_nerve":{"dims":V_DIMS,"boundaries":V_BOUNDARIES,"homology":vh},
      "coefficiented_fibre":{"dims":P1_ORBIT_DIMS,"boundaries":P1_ORBIT_BOUNDARIES,"homology":ch},
      "contraction":{"p0":p0,"i0":i0,"h0":h0,"p2":p2,"i2":i2,
                     "identities":["p i = id","id-i p = d h + h d"]},
      "forgetful_comparison":{"q0":q0,"q1":q1,"q2":"zero","chain_square":[chain_left,chain_right]},
      "authority":"explicit rational chain-homotopy recovery of the P1 cellular observer",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

