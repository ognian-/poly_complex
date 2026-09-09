#!/usr/bin/env python3
"""Work 2201: exact multiplicative ETP transfer through C5 contractions."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from c5_multiplicative_transfer_common import Transfer,apply,vbasis,vplus,vscale,vzero,wedge
from c5_homogeneous_taylor_morse import MATCHING
from coefficiented_native_lift_independent_reconstruction import SECOND_MATCHING

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2201-multiplicative-ETP-transfer-theorem/v1"
ARCHIVE="evidence/Multiplicative-ETP-transfer-theorem-v1.json"
PINS={
 'evidence/C5-Taylor-DGA-v1.json':'b6e38ab16c85bf845349795115255b4dbbdddc40b1badac355981cb1a0056dc2',
 'evidence/C5-homotopy-multiplication-transfer-v1.json':'ee4df1e530a846fd413a3b48c2f1b5005abbbbaf684994d2f57c750ab5db42ce',
 'evidence/C5-two-contraction-multiplicative-comparison-v1.json':'e870a7c6dc2f3a71ef250d22c2b63ecc3634b22d389215a516c95399085a0c8b',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def check_transfer(T):
 tested=fail=cycles=cycle_boundary_fail=nonzero_h=0
 for q,A in T.rb.items():
  for r,B in T.rb.items():
   if q+r not in T.rb:continue
   for ia in range(len(A)):
    a=vbasis(len(A),ia)
    for ib in range(len(B)):
     b=vbasis(len(B),ib);tested+=1
     product=wedge(T.ob,q,T.I(q,a),r,T.I(r,b));folded=T.I(q+r,T.m2(q,a,r,b));left=vplus(product,vscale(-1,folded))
     hx=T.H(q+r,product);nonzero_h+=int(any(hx));right=vzero(len(T.ob[q+r]))
     if q+r+1 in T.ob:right=vplus(right,apply(T.od[q+r+1],hx))
     if q+r>0:right=vplus(right,T.H(q+r-1,apply(T.od[q+r],product)))
     fail+=int(left!=right)
     da=T.D(q,a) if q else ();db=T.D(r,b) if r else ()
     if (q==0 or not any(da)) and (r==0 or not any(db)):
      cycles+=1;cycle_boundary_fail+=int(left!=(apply(T.od[q+r+1],hx) if q+r+1 in T.ob else vzero(len(left))))
 return {'tested':tested,'identity_failures':fail,'cycle_pairs':cycles,'cycle_boundary_failures':cycle_boundary_fail,'nonzero_h_terms':nonzero_h}
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};first=check_transfer(Transfer(MATCHING));second=check_transfer(Transfer(SECOND_MATCHING))
 text=(ROOT/'multiplicative-etp-transfer-theorem.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'first_all_143_transfer_identities':first['tested']==143 and first['identity_failures']==0,
  'second_all_143_transfer_identities':second['tested']==143 and second['identity_failures']==0,
  'cycle_discrepancies_are_boundaries_first':first['cycle_pairs']>0 and first['cycle_boundary_failures']==0,
  'cycle_discrepancies_are_boundaries_second':second['cycle_pairs']>0 and second['cycle_boundary_failures']==0,
  'proof_correction_counts_retained':(first['nonzero_h_terms'],second['nonzero_h_terms'])==(22,20),
  'same_reduced_product':R['evidence/C5-two-contraction-multiplicative-comparison-v1.json']['operation_comparison']['m2_differences']==0,
  'observer_guard_declared':'annihilate boundaries and respect' in text,
  'arbitrary_ETP_multiplicativity_withheld':'does not make\nan arbitrary ETP' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'theorem':'C5MultiplicativeETPTransfer',
  'identity':'i(a)i(b)-i(a star b)=d h(i(a)i(b))+h d(i(a)i(b))',
  'first_matching':first,'second_matching':second,
  'consequence':'multiplicative cocycle observers agree on cycles across either fold',
  'authority':'exhaustive exact polynomial proof of the binary multiplicative transfer identity for both C5 contractions',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
