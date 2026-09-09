#!/usr/bin/env python3
"""Work 2172: two-term log cotangent matrices and transitivity cone."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import matmul,rank_q,smith_factors,transpose

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2172-logarithmic-cotangent-carrier/v1"
ARCHIVE="evidence/Logarithmic-cotangent-carrier-v1.json"
A=((1,0,1),(0,1,1)); B=((2,0,2),(0,3,3)); C=((1,1),)

def add_columns(left,right): return tuple(tuple(a)+tuple(b) for a,b in zip(left,right))
def cohomology_packet(M):
    AT=transpose(M); r=rank_q(AT)
    return {'matrix':AT,'H_minus1_free_rank':len(AT[0])-r,'H0_free_rank':len(AT)-r,'smith_torsion':tuple(s for s in smith_factors(AT) if s>1)}
def cone(M,composite):
    MT=transpose(M); CT=transpose(C); DT=transpose(composite)
    dminus2=((1,),(-1,),(-1,))
    dminus1=add_columns(DT,MT)
    return dminus2,dminus1,matmul(dminus1,dminus2)

def build(write=False):
    CA=matmul(C,A); CB=matmul(C,B)
    pa=cohomology_packet(A); pb=cohomology_packet(B)
    ca=cone(A,CA); cb=cone(B,CB); hostile=cone(A,((1,1,1),))
    text=(ROOT/'logarithmic-cotangent-carrier.md').read_text()
    checks={
      "A_transpose_shape_3_by_2":len(pa['matrix'])==3 and len(pa['matrix'][0])==2,
      "A_log_cotangent_Hminus1_zero_H0_one":pa['H_minus1_free_rank']==0 and pa['H0_free_rank']==1,
      "A_has_no_Smith_torsion":pa['smith_torsion']==(),
      "B_log_cotangent_Hminus1_zero_H0_one":pb['H_minus1_free_rank']==0 and pb['H0_free_rank']==1,
      "B_has_Z6_torsion":pb['smith_torsion']==(6,),
      "composition_CA_row_1_1_2":CA==((1,1,2),),
      "composition_CB_row_2_3_5":CB==((2,3,5),),
      "A_transitivity_cone_square_zero":ca[2]==((0,), (0,), (0,)),
      "B_transitivity_cone_square_zero":cb[2]==((0,), (0,), (0,)),
      "cone_terminal_cokernel_same_as_A":smith_factors(ca[1])==smith_factors(transpose(A)),
      "cone_terminal_cokernel_same_as_B":smith_factors(cb[1])==smith_factors(transpose(B)),
      "hostile_wrong_composite_detected":hostile[2]!=((0,), (0,), (0,)),
      "lci_presentation_guard":"smooth-torus/lci" in text,
      "ordinary_boundary_not_identified":"not a global ordinary cotangent complex" in text,
      "transitivity_triangle_declared":"cotangent transitivity" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "cotangent_packets":{"A":pa,"B":pb},
      "transitivity":{"C":C,"CA":CA,"CB":CB,
                      "A_cone":{"d_minus2":ca[0],"d_minus1":ca[1],"square":ca[2]},
                      "B_cone":{"d_minus2":cb[0],"d_minus1":cb[1],"square":cb[2]}},
      "hostile_wrong_composite":{"declared":(1,1,1),"square":hostile[2]},
      "authority":"two-term smooth-torus logarithmic presentation and finite transitivity cone",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
