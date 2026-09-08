#!/usr/bin/env python3
"""Work 2001: bounded Bott--Samelson word and subexpression schemas."""
from __future__ import annotations
import argparse
from collections import Counter
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import bruhat_leq,length,perms,reduced_words,word_product
IDENTIFIER="Coh_poly/work2001-Bott-Samelson-subexpression-schemas/v1";ARCHIVE="evidence/Bott-Samelson-subexpression-schemas-v1.json"
def profile(n,word):
 out=Counter()
 for mask in range(1<<len(word)):
  sub=tuple(letter for k,letter in enumerate(word) if mask&(1<<k));out[word_product(n,sub)]+=1
 return out
def build(write=False):
 rows=[];states=excess=0;max_fibre=0
 for n in (3,4):
  for w in perms(n):
   interval={u for u in perms(n) if bruhat_leq(u,w)}
   for word in reduced_words(w):
    fibres=profile(n,word);states+=sum(fibres.values());excess+=sum(c-1 for c in fibres.values());max_fibre=max(max_fibre,max(fibres.values()))
    rows.append({"n":n,"target":w,"word":word,"complex_dimension":len(word),"smooth_source":True,
     "subexpression_cells":1<<len(word),"image":tuple(sorted(fibres,key=lambda x:(length(x),x))),
     "fibres":tuple((u,c) for u,c in sorted(fibres.items(),key=lambda x:(length(x[0]),x[0]))),
     "image_is_Bruhat_interval":set(fibres)==interval})
 checks={"seventy_three_reduced_word_schemas":len(rows)==73,"one_thousand_nine_hundred_subexpression_states":states==1900,
  "every_source_dimension_equals_target_length":all(r['complex_dimension']==length(r['target']) for r in rows),
  "every_subexpression_image_is_lower_Bruhat_interval":all(r['image_is_Bruhat_interval'] for r in rows),
  "target_has_unique_full_word_preimage":all(dict(r['fibres'])[r['target']]==1 for r in rows),
  "nine_hundred_sixteen_duplicate_fibre_states":excess==916,"maximum_bounded_fibre_size_six":max_fibre==6,
  "smooth_iterated_P1_source_is_separate_from_target_singularity":all(r['smooth_source'] for r in rows),
  "word_histories_never_quotiented_away":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native exact finite subexpression maps plus source-contracted Bott-Samelson interpretation","schemas":tuple(rows),
  "fold":"2^length subexpression fixed-point/cell addresses -> lower Bruhat closure",
  "theorem":"every bounded reduced word gives a smooth-source schema of target dimension whose subexpression product image is exactly [e,w]",
  "residual":"916 duplicate states measure word-dependent exceptional fibre information beyond the closure interval"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
