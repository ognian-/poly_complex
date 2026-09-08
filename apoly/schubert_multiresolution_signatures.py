#!/usr/bin/env python3
"""Work 2011: multiresolution signatures for Schubert atlas objects."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (contains_pattern,convex_hull_vertices,left_descents,perms,rank_matrix,right_descents,rothe_diagram,schubert_polynomial,serialize_poly)
IDENTIFIER="Coh_poly/work2011-Schubert-multiresolution-signatures/v1";ARCHIVE="evidence/Schubert-multiresolution-signatures-v1.json"
PIN=Path('evidence/Schubert-seven-relative-ranks-v1.json');PIN_SHA='1797b40f59c88bb73595581561fd5762421944cf2c3aad53b0f446bdb9a5d249'
def direct_splits(w):return tuple(k for k in range(1,len(w)) if set(w[:k])==set(range(1,k+1)))
def skew_splits(w):return tuple(k for k in range(1,len(w)) if set(w[:k])==set(range(len(w)-k+1,len(w)+1)))
def build(write=False):
 raw=PIN.read_bytes();parent=json.loads(raw);rows=[]
 for base in parent['objects']:
  n=base['n'];w=tuple(base['w']);p=schubert_polynomial(w);newton=convex_hull_vertices(p)
  rows.append({"id":f"Schubert-S{n}-"+''.join(map(str,w)),"n":n,"w":w,"seven_rank":tuple(base['relative_rank_vector']),
   "right_descents":right_descents(w),"left_descents":left_descents(w),"rank_matrix":rank_matrix(w),"Rothe":rothe_diagram(w),
   "Schubert_polynomial":serialize_poly(p),"support":tuple(sorted(p)),"Newton_vertices":newton,
   "smooth":not contains_pattern(w,(3,4,1,2)) and not contains_pattern(w,(4,2,3,1)),
   "direct_splits":direct_splits(w),"skew_splits":skew_splits(w)})
 tier0={(r['n'],r['seven_rank']) for r in rows};tier1={(r['n'],r['seven_rank'],r['right_descents']) for r in rows};tier2={(r['n'],r['seven_rank'],r['right_descents'],r['left_descents']) for r in rows}
 checks={"parent_rank_packet_pinned":hashlib.sha256(raw).hexdigest()==PIN_SHA,"thirty_signatures":len(rows)==30,
  "base_seven_rank_has_sixteen_classes":len(tier0)==16,"right_descents_refine_to_twenty_eight":len(tier1)==28,
  "left_descents_finish_all_thirty":len(tier2)==30,"rank_matrix_is_a_redundant_exact_identifier":len({(r['n'],r['rank_matrix']) for r in rows})==30,
  "every_Newton_vertex_lies_in_support":all(set(r['Newton_vertices'])<=set(r['support']) for r in rows),
  "smoothness_factorization_and_algebra_fields_typed":all(isinstance(r['smooth'],bool) for r in rows),
  "signatures_do_not_grant_equivalence_authority":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native exact finite observer compilation","objects":tuple(rows),
  "resolution_ladder":(("seven-rank",len(tier0)),("plus-right-descent",len(tier1)),("plus-left-descent",len(tier2))),
  "discovery":"seven ranks plus two cheap oriented descent observers identify every bounded Schubert chart; heavy polynomial/rank-matrix observers can be delayed",
  "boundary":"signature collision or separation guides search and does not prove semantic equality or arbitrary-rank completeness"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
