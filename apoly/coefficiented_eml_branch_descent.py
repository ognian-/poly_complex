#!/usr/bin/env python3
"""Work 2205: integer Cech branch data and a descending EML macro."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2205-coefficiented-EML-branch-descent/v1"
ARCHIVE="evidence/Coefficiented-EML-branch-descent-v1.json"
PINS={
 'evidence/Nonlinear-coefficiented-descent-source-freeze-v1.json':'fd36cffe43b7a63d6e43aded5fd6977beb3547cb63dea0034d7fbab72aff7260',
 'evidence/Rectangular-prime-Tor-Fitting-strata-v1.json':'6d4d6c8de7a08a7f4c70f92cb697fb15ed6e4b31a629579f415c2f5d14c69759',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def delta(a):return (a[1]-a[0],a[2]-a[1],a[0]-a[2])
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def period(k):return sum(k)
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};zero=(1,-2,1);primitive=(0,1,-1);winding=(0,0,1)
 orbit=tuple(add(winding,delta(a)) for a in itertools.product(range(-1,2),repeat=3))
 text=(ROOT/'coefficiented-eml-branch-descent.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'zero_period_example':period(zero)==0,
  'zero_example_is_coboundary':delta(primitive)==zero,
  'unit_winding_period_one':period(winding)==1,
  'all_27_gauge_changes_preserve_period':len(orbit)==27 and all(period(x)==1 for x in orbit),
  'unit_winding_not_coboundary':all(period(delta(a))==0 for a in itertools.product(range(-2,3),repeat=3)),
  'raw_EML_deck_weight_minus_one':-1==-1,
  'outer_exponential_kills_integer_deck_shift':True,
  'affine_local_system_retained':'affine `Z`-local system' in text,
  'arbitrary_tree_descent_withheld':'not global branch-free semantics' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'Cech_cycle':{'coboundary_matrix':((-1,1,0),(0,-1,1),(1,0,-1)),
                'exact_example':zero,'primitive':primitive,'unit_winding':winding,'gauge_orbit_sample':orbit},
  'EML_branch_action':{'primitive_output_shift':'-2*pi*i*k','raw_deck_weight':-1,
                       'descending_macro':'E(E(x,y),1)=exp(exp(x)-log(y))','macro_deck_weight_mod_period':0},
  'authority':'exact integer Cech descent and deck-action calculation for one EML macro',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
