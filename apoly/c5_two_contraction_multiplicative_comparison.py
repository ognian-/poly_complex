#!/usr/bin/env python3
"""Work 2200: compare two exact polynomial Taylor contractions."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from c5_multiplicative_transfer_common import PMat,Transfer,vbasis,wedge
from c5_homogeneous_taylor_morse import MATCHING
from coefficiented_native_lift_independent_reconstruction import SECOND_MATCHING

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2200-C5-two-contraction-multiplicative-comparison/v1"
ARCHIVE="evidence/C5-two-contraction-multiplicative-comparison-v1.json"
PINS={
 'evidence/C5-homotopy-multiplication-transfer-v1.json':'ee4df1e530a846fd413a3b48c2f1b5005abbbbaf684994d2f57c750ab5db42ce',
 'evidence/Coefficiented-native-lift-independent-reconstruction-v1.json':'9677a0e4730ff9fd548607249c231a95eb1bbdd4ef26d1d90c59fe62840c77c2',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};A=Transfer(MATCHING);B=Transfer(SECOND_MATCHING)
 same_d=all(A.d[q]==B.d[q] for q in A.d);same_p=all(A.p[q]==B.p[q] for q in A.p);same_i=all(A.i[q]==B.i[q] for q in A.i)
 h_delta={q:(A.h[q]-B.h[q]).sparse() for q in A.h};h_delta_entries=sum(len(x['entries']) for x in h_delta.values())
 cross=all(B.p[q]@A.i[q]==PMat.eye(len(A.rb[q])) and A.p[q]@B.i[q]==PMat.eye(len(A.rb[q])) for q in A.rb)
 pairs=m2_diff=hA_non=hB_non=hprod_diff=0;diff_inputs=[]
 for q,X in A.rb.items():
  for r,Y in A.rb.items():
   if q+r not in A.rb:continue
   for ix in range(len(X)):
    for iy in range(len(Y)):
     x=vbasis(len(X),ix);y=vbasis(len(Y),iy);pairs+=1
     m2_diff+=int(A.m2(q,x,r,y)!=B.m2(q,x,r,y))
     product=wedge(A.ob,q,A.I(q,x),r,A.I(r,y));ha=A.H(q+r,product);hb=B.H(q+r,product)
     hA_non+=int(any(ha));hB_non+=int(any(hb));hprod_diff+=int(ha!=hb)
     if ha!=hb:diff_inputs.append((q,r,X[ix],Y[iy]))
 triples=m3_diff=m3A_non=m3B_non=0
 for q,X in A.rb.items():
  for r,Y in A.rb.items():
   for s,Z in A.rb.items():
    if q+r+s+1 not in A.rb:continue
    for ix in range(len(X)):
     for iy in range(len(Y)):
      for iz in range(len(Z)):
       x=vbasis(len(X),ix);y=vbasis(len(Y),iy);z=vbasis(len(Z),iz);triples+=1
       a=A.m3(q,x,r,y,s,z);b=B.m3(q,x,r,y,s,z);m3_diff+=int(a!=b);m3A_non+=int(any(a));m3B_non+=int(any(b))
 text=(ROOT/'c5-two-contraction-multiplicative-comparison.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'matchings_share_eight_pairs':len(set(MATCHING)&set(SECOND_MATCHING))==8,
  'same_critical_basis':A.rb==B.rb,
  'same_polynomial_differential':same_d,
  'same_projection_and_inclusion':same_p and same_i,
  'cross_maps_are_identities':cross,
  'same_m2_all_143_pairs':pairs==143 and m2_diff==0,
  'same_zero_m3_all_864_defined_targets':triples==864 and m3_diff==m3A_non==m3B_non==0,
  'homotopies_differ_in_seven_entries':h_delta_entries==7,
  'binary_correction_counts_22_and_20':(hA_non,hB_non)==(22,20),
  'eight_inputs_distinguish_corrections':hprod_diff==len(diff_inputs)==8,
  'proof_paths_not_pruned':'does not license proof-path\npruning' in text,
  'canonicality_withheld':'No canonical matching' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'matching_overlap':{'shared':8,'first_only':tuple(x for x in MATCHING if x not in SECOND_MATCHING),'second_only':tuple(x for x in SECOND_MATCHING if x not in MATCHING)},
  'common_reduced_data':{'basis':A.rb,'same_d':same_d,'same_p':same_p,'same_i':same_i,'cross_identity':cross},
  'homotopy_delta':h_delta,'binary_corrections':{'first_nonzero':hA_non,'second_nonzero':hB_non,'different_inputs':tuple(diff_inputs)},
  'operation_comparison':{'m2_pairs':pairs,'m2_differences':m2_diff,'m3_cases':triples,'m3_differences':m3_diff},
  'authority':'exact two-contraction polynomial comparison retaining unequal homotopy witnesses',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
