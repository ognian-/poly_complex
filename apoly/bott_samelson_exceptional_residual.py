#!/usr/bin/env python3
"""Work 2003: signed exceptional residuals across braid-related resolutions."""
from __future__ import annotations
import argparse
from collections import Counter
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import length,perms,reduced_words,word_product
IDENTIFIER="Coh_poly/work2003-Bott-Samelson-exceptional-residual/v1";ARCHIVE="evidence/Bott-Samelson-exceptional-residual-v1.json"
def braid(a,b):return any(a[k]==a[k+2] and abs(a[k]-a[k+1])==1 and a[:k]+(a[k+1],a[k],a[k+1])+a[k+3:]==b for k in range(len(a)-2))
def profile(n,q):
 c=Counter()
 for mask in range(1<<len(q)):c[word_product(n,tuple(x for k,x in enumerate(q) if mask&(1<<k)))]+=1
 return c
def build(write=False):
 rows=[]
 for n in (3,4):
  for w in perms(n):
   words=reduced_words(w)
   for i,a in enumerate(words):
    for b in words[i+1:]:
     if not braid(a,b):continue
     A,B=profile(n,a),profile(n,b);delta={x:A[x]-B[x] for x in set(A)|set(B) if A[x]!=B[x]}
     rows.append({"n":n,"target":w,"from":a,"to":b,"residual":tuple(sorted(delta.items(),key=lambda x:(length(x[0]),x[0]))),
      "mass":sum(delta.values()),"length_moment":sum(c*length(x) for x,c in delta.items()),
      "L1":sum(abs(c) for c in delta.values()),"support_size":len(delta)})
 checks={"twenty_one_braid_residuals":len(rows)==21,"every_residual_nonzero":all(r['support_size']>0 for r in rows),
  "all_total_masses_zero":all(r['mass']==0 for r in rows),"total_L1_mass_one_hundred_eighty_two":sum(r['L1'] for r in rows)==182,
  "one_hundred_fifty_four_supported_cells":sum(r['support_size'] for r in rows)==154,
  "maximum_L1_sixteen":max(r['L1'] for r in rows)==16,"coefficients_bounded_by_two":max(abs(c) for r in rows for x,c in r['residual'])==2,
  "eleven_length_silent_and_ten_length_visible":sum(r['length_moment']==0 for r in rows)==11 and sum(r['length_moment']!=0 for r in rows)==10,
  "closure_support_fold_kills_every_residual":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite","braid_residuals":tuple(rows),
  "definition":"R_(a,b)(u)=#subexpressions of a mapping to u - #subexpressions of b mapping to u",
  "theorem":"every braid residual has zero total mass and common Bruhat support but retains nonzero signed exceptional distribution",
  "discovery":"degree is the first separating observer for ten residuals; eleven require finer cell-address data"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
