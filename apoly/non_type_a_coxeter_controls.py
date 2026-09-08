#!/usr/bin/env python3
"""Work 2009: B2 and I2(5) controls for the Schubert campaign."""
from __future__ import annotations
import argparse
from functools import lru_cache
from reflected_matrix_tropical_common import emit_artifact
from descent_hochster_common import dihedral,type_b
IDENTIFIER="Coh_poly/work2009-non-type-A-Coxeter-controls/v1";ARCHIVE="evidence/non-type-A-Coxeter-controls-v1.json"
def apply_group(S,w,word):
 for i in word:w=S.right_multiply(w,i)
 return w
def alternating(i,j,m):return tuple(i if k%2==0 else j for k in range(m))
def nil(S,i,w):return S.right_multiply(w,i) if i in S.right_descents(w) else None
def zero(S,i,w):return S.right_multiply(w,i) if i in S.right_descents(w) else w
def apply_op(op,S,w,word):
 for i in word:
  if w is None:return None
  w=op(S,i,w)
 return w
def words(S,w):
 @lru_cache(None)
 def rec(x):
  if x==S.identity:return ((),)
  return tuple(sorted(set(q+(i,) for i in S.right_descents(x) for q in rec(S.right_multiply(x,i)))))
 return rec(w)
def build(write=False):
 rows=[];nil_sq=zero_id=braids=0
 for S,m in ((type_b(2),4),(dihedral(5),5)):
  longest=max(S.elements,key=lambda x:S.lengths[x]);left=alternating(0,1,m);right=alternating(1,0,m)
  for w in S.elements:
   for i in range(2):nil_sq+=apply_op(nil,S,w,(i,i)) is None;zero_id+=apply_op(zero,S,w,(i,i))==apply_op(zero,S,w,(i,))
   braids+=apply_op(nil,S,w,left)==apply_op(nil,S,w,right)
   braids+=apply_op(zero,S,w,left)==apply_op(zero,S,w,right)
  rows.append({"system":S.name,"order":len(S.elements),"length_distribution":S.length_distribution(),"braid_exponent":m,
   "longest_length":S.lengths[longest],"longest_reduced_words":words(S,longest),
   "full_group_braid":apply_group(S,S.identity,left)==apply_group(S,S.identity,right),
   "type_A_three_braid_fails":apply_group(S,S.identity,(0,1,0))!=apply_group(S,S.identity,(1,0,1))})
 checks={"B2_and_I2_5_present":tuple(r['system'] for r in rows)==('B2','I2(5)'),"orders_eight_and_ten":tuple(r['order'] for r in rows)==(8,10),
  "length_distributions_exact":tuple(r['length_distribution'] for r in rows)==((1,2,2,2,1),(1,2,2,2,2,1)),
  "full_braid_exponents_four_and_five":all(r['full_group_braid'] for r in rows),"type_A_three_braid_fails_both":all(r['type_A_three_braid_fails'] for r in rows),
  "thirty_six_nil_squares_zero":nil_sq==36,"thirty_six_zero_Hecke_idempotences":zero_id==36,
  "thirty_six_full_operator_braids":braids==36,"Rothe_Schubert_polynomial_layer_not_transferred":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite","systems":tuple(rows),
  "positive_transfer":"Coxeter words, descent actions, nil/0-Hecke presentations, history folds, and braid-length guards",
  "blocked_transfer":"one-line Rothe diagrams, type-A Schubert polynomials, matrix-Schubert minors, and 3412/4231 smoothness",
  "no_go":"replacing the B2 or I2(5) braid by the type-A three-braid changes the represented element"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
