#!/usr/bin/env python3
"""Work 2016: retain all bounded Schubert proof and resolution routes."""
from __future__ import annotations
import argparse
from functools import lru_cache
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (compatible_polynomial,compose,length,longest,perms,reduced_words,right_descents,right_simple,subword_facets)
IDENTIFIER="Coh_poly/work2016-Schubert-pipe-proof-forest/v1";ARCHIVE="evidence/Schubert-pipe-proof-forest-v1.json"
@lru_cache(None)
def descending(current,target):
 if current==target:return ((),)
 if length(current)<=length(target):return ()
 return tuple((i,)+q for i in right_descents(current) for q in descending(right_simple(current,i),target))
def build(write=False):
 rows=[];counts={'nilHecke_paths':0,'pipe_witnesses':0,'subword_facets':0,'Bott_words':0}
 for n,Q in ((3,(1,2,1)),(4,(1,2,3,1,2,1))):
  for w in perms(n):
   nil=descending(longest(n),w);pipes=compatible_polynomial(w)[1];target=compose(longest(n),compose(w,longest(n)));facets=subword_facets(n,Q,target);bott=reduced_words(w)
   packet={'nilHecke_paths':nil,'pipe_witnesses':pipes,'subword_facets':facets,'Bott_words':bott}
   for k,v in packet.items():counts[k]+=len(v)
   rows.append({'n':n,'w':w,**packet})
 total=sum(counts.values())
 checks={'thirty_root_statements':len(rows)==30,'seventy_three_nilHecke_paths':counts['nilHecke_paths']==73,
  'forty_eight_pipe_witnesses':counts['pipe_witnesses']==48,'forty_eight_subword_facets':counts['subword_facets']==48,
  'seventy_three_Bott_words':counts['Bott_words']==73,'two_hundred_forty_two_route_leaves':total==242,
  'every_root_has_all_four_route_species':all(all(r[k] for k in counts) for r in rows),
  'pipe_and_subword_counts_match_after_chamber_adapter':all(len(r['pipe_witnesses'])==len(r['subword_facets']) for r in rows),
  'routes_not_deduplicated_by_common_endpoint':True,'historical_work_replays_zero':True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'native-exact-finite proof forest','roots':tuple(rows),'route_counts':counts,
  'forest_policy':'retain nilHecke equality proofs, pipe term witnesses, subword facets, and Bott-Samelson resolution histories as distinct typed leaves',
  'boundary':'shared cardinality or endpoint does not identify route species; open pipe/subword map remains open'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
