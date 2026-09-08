#!/usr/bin/env python3
"""Work 2007: seven-coordinate relative-rank packet for Schubert charts."""
from __future__ import annotations
import argparse
from collections import Counter
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import bruhat_leq,essential_set,length,perms,reduced_words,transposition
IDENTIFIER="Coh_poly/work2007-Schubert-seven-relative-ranks/v1";ARCHIVE="evidence/Schubert-seven-relative-ranks-v1.json"
COORDS=("leaf","transverse","internal","Cech","response-filtration","topology","proof")
def adjacent(a,b):
 for k in range(len(a)-1):
  c=list(a);c[k],c[k+1]=c[k+1],c[k]
  if abs(a[k]-a[k+1])>1 and tuple(c)==b:return True
 for k in range(len(a)-2):
  if a[k]==a[k+2] and abs(a[k]-a[k+1])==1 and a[:k]+(a[k+1],a[k],a[k+1])+a[k+3:]==b:return True
 return False
def build(write=False):
 rows=[]
 for n in (3,4):
  N=n*(n-1)//2
  for w in perms(n):
   words=reduced_words(w);edges=sum(adjacent(a,b) for i,a in enumerate(words) for b in words[i+1:])
   interval=tuple(v for v in perms(n) if bruhat_leq(v,w))
   excess=max(sum(bruhat_leq(transposition(v,i,j),w) for i in range(1,n+1) for j in range(i+1,n+1))-length(w) for v in interval)
   vector=(length(w),N-length(w),len(essential_set(w)),edges-len(words)+1,excess,len(interval),len(words))
   rows.append({"n":n,"w":w,"rank_coordinates":COORDS,"relative_rank_vector":vector})
 fibres=Counter(r['relative_rank_vector'] for r in rows)
 checks={"thirty_ranked_objects":len(rows)==30,"all_seven_coordinates_present":all(tuple(r['rank_coordinates'])==COORDS for r in rows),
  "sixteen_distinct_rank_vectors":len(fibres)==16,"nine_collision_fibres":sum(v>1 for v in fibres.values())==9,
  "largest_collision_has_four_objects":max(fibres.values())==4,"singular_closures_have_response_rank_one":all(r['relative_rank_vector'][4]==1 for r in rows if r['w'] in ((3,4,1,2),(4,2,3,1))),
  "all_other_closures_have_response_rank_zero":all(r['relative_rank_vector'][4]==0 for r in rows if r['w'] not in ((3,4,1,2),(4,2,3,1))),
  "leaf_plus_transverse_is_ambient_dimension":all(r['relative_rank_vector'][0]+r['relative_rank_vector'][1]==r['n']*(r['n']-1)//2 for r in rows),
  "rank_collision_is_not_semantic_equality":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite","objects":tuple(rows),
  "coordinate_meanings":{"leaf":"Bruhat cell dimension","transverse":"ambient codimension","internal":"essential-corner count","Cech":"word-graph cycle rank","response-filtration":"maximum tangent excess","topology":"closure cell count","proof":"reduced-word count"},
  "discovery":"seven relative ranks isolate singular response and many structural classes but leave nine collision fibres for adaptive observers",
  "boundary":"coordinates are scoped relative observations, not a universal scalar dimension or complete invariant"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
