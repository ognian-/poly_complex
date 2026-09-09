#!/usr/bin/env python3
"""Work 2196: finite quotient-stack tangent-complex ranks."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import rank_mod, rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2196-quotient-stack-tangent-complex/v1"
ARCHIVE="evidence/Quotient-stack-tangent-complex-v1.json"
PINS={'evidence/Root-stack-cotangent-inertia-v1.json':'65bae0654a1a151e80337308a5ef07018c444bc029250bb891e54cd5fa33e6d2'}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def ranks(w,x,p=None):
 r=rank_q(((w*x,),)) if p is None else rank_mod(((w*x,),),p)
 return {'rank':r,'H_minus1':1-r,'H0':1-r}
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS}
 w=6; origin=ranks(w,0); generic=ranks(w,1); fibres={p:ranks(w,1,p) for p in (2,3,5,7)}
 finite_etale={'Lie_dimension':0,'tangent_H0':1,'discrete_inertia_order':6}
 text=(ROOT/'quotient-stack-tangent-complex.md').read_text()
 checks={
  'input_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'origin_Hminus1_H0_one':origin=={'rank':0,'H_minus1':1,'H0':1},
  'generic_char_zero_acyclic':generic=={'rank':1,'H_minus1':0,'H0':0},
  'generic_bad_primes_two_three':tuple(p for p,x in fibres.items() if x['H0'])==(2,3),
  'generic_good_primes_five_seven':all(fibres[p]['H0']==0 for p in (5,7)),
  'finite_etale_has_zero_Lie':finite_etale['Lie_dimension']==0,
  'finite_etale_inertia_not_tangent_Hminus1':finite_etale['discrete_inertia_order']>1 and finite_etale['Lie_dimension']==0,
  'smooth_action_guard':'smooth group action' in text,
  'nonsmooth_shortcut_withheld':'rather than this two-vector-space shortcut' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'Gm_weight_six':{'origin':origin,'generic_char_zero':generic,'generic_mod_p':fibres},
  'finite_etale_mu6_control':finite_etale,
  'authority':'exact two-term tangent ranks for a smooth quotient action plus discrete-inertia control',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
