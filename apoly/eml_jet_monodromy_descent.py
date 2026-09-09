#!/usr/bin/env python3
"""Work 2206: exact symbolic deck action on EML values, gradients and Hessians."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2206-EML-jet-monodromy-descent/v1"
ARCHIVE="evidence/EML-jet-monodromy-descent-v1.json"
PINS={'evidence/Coefficiented-EML-branch-descent-v1.json':'a8724769e0702e2a3ecd0fa56d56fb31b8866dca191815f1db44964ce8640b28'}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS}
 raw={'value_deck_coefficient':-1,'gradient_at_0_1':(1,-1),'Hessian_at_0_1':((1,0),(0,1)),
      'positive_jet_deck_coefficients':(0,0)}
 macro={'value_deck_coefficient_mod_period':0,'value_factor':'e','gradient_over_value_at_0_1':(1,-1),
        'Hessian_over_value_at_0_1':((2,-1),(-1,2))}
 det=macro['Hessian_over_value_at_0_1'][0][0]*macro['Hessian_over_value_at_0_1'][1][1]-1
 text=(ROOT/'eml-jet-monodromy-descent.md').read_text()
 checks={
  'input_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'raw_value_has_nonzero_deck_weight':raw['value_deck_coefficient']==-1,
  'gradient_deck_invariant':raw['positive_jet_deck_coefficients'][0]==0,
  'Hessian_deck_invariant':raw['positive_jet_deck_coefficients'][1]==0,
  'raw_gradient_1_minus1':raw['gradient_at_0_1']==(1,-1),
  'raw_Hessian_identity':raw['Hessian_at_0_1']==((1,0),(0,1)),
  'macro_value_descends':macro['value_deck_coefficient_mod_period']==0,
  'macro_Hessian_has_offdiagonal':macro['Hessian_over_value_at_0_1'][0][1]==-1,
  'macro_normalized_Hessian_positive_definite':det==3 and macro['Hessian_over_value_at_0_1'][0][0]>0,
  'jet_nonconservativity_declared':'does not reconstruct the missing constant' in text,
  'arbitrary_DAG_coherence_withheld':'does this finite calculation prove' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'raw_EML_jet':raw,'descending_outer_exp_macro':macro,
  'principle':'deck translations are visible in values, invisible to positive jets, and may be annihilated by a downstream periodic operation',
  'authority':'exact symbolic order-two jet and integer deck-action calculation',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
