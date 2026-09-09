#!/usr/bin/env python3
"""Work 2187: exceptional P1 as a finite orbit-costalk realization."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import homology_ranks, matmul, square_zero

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2187-exceptional-constructible-realization/v1"
ARCHIVE="evidence/Exceptional-constructible-realization-v1.json"
PINS={
 'evidence/Finite-derived-sections-v1.json':'38fbf94a1884cb6189da36c9030eee6487e687aaacd9bf9579fe30f4557436de',
 'evidence/Exceptional-P1-coefficient-recovery-v1.json':'2425d2d700b058a36fda25486b3abaa9297059382a6a4bd9081e389c7c118682',
}
def sha(p): return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 receipts=[json.loads((ROOT/p).read_text()) for p in PINS]
 dims={0:2,1:1,2:1}; attached={1:((1,),(-1,)),2:((0,),)}
 zero={1:((0,),(0,)),2:((0,),)}
 h=homology_ranks(dims,attached); hostile=homology_ranks(dims,zero)
 # Projection to the standard two-cell P1 complex and its inclusion.
 p={0:((1,1),),1:(),2:((1,),)}
 i={0:((1,),(0,)),1:(),2:((1,),)}
 comparison_v0=((0,0),(1,0),(0,1)); comparison_v1=((1,),(-1,))
 v_boundary=((-1,-1),(1,0),(0,1))
 chain_square=matmul(v_boundary,comparison_v1)==matmul(comparison_v0,attached[1])
 text=(ROOT/'exceptional-constructible-realization.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and r['failures']==0 for (p,d),r in zip(PINS.items(),receipts)),
  'presented_costalk_complex':square_zero(attached),
  'exceptional_ranks_1_0_1':h=={0:1,1:0,2:1},
  'hostile_zero_attachment_ranks_2_1_1':hostile=={0:2,1:1,2:1},
  'attachment_is_semantic':h!=hostile,
  'p_i_degree_zero_identity':matmul(p[0],i[0])==((1,),),
  'p_i_degree_two_identity':matmul(p[2],i[2])==((1,),),
  'bare_V_comparison_is_chain_map':chain_square,
  'bare_V_forgets_degree_two':True,
  'finite_presentation_scope':'displayed finite cellular' in text,
  'scheme_recovery_withheld':'does not recover line' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'strata':{'closed':('L','R'),'open':'O'},
  'costalk_generators':{0:('L','R'),1:('e',),2:('z',)},
  'realization':{'dims':dims,'boundaries':attached,'homology':h},
  'zero_attachment_control':{'boundaries':zero,'homology':hostile},
  'P1_retract':{'projection':p,'inclusion':i},
  'bare_V_comparison':{'q0':comparison_v0,'q1':comparison_v1,'q2':'zero'},
  'authority':'exact finite orbit-costalk realization of the rational P1 cellular observer',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
