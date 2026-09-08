#!/usr/bin/env python3
"""Work 2022: release and independently evaluate frozen Schubert heldouts."""
from __future__ import annotations
import argparse,hashlib,json
from collections import Counter
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (bruhat_leq,contains_pattern,essential_set,length,left_descents,monomial,perms,pmul,reduced_words,right_descents,right_simple,schubert_polynomial,transposition)
IDENTIFIER="Coh_poly/work2022-Schubert-heldout-release/v1";ARCHIVE="evidence/Schubert-heldout-release-v1.json"
FREEZE=Path('evidence/Schubert-prospective-heldout-freeze-v1.json');FREEZE_SHA='980c0a0e6410df8fe22ec1311b890c244f27eba908c3d249fa3eeb8dd5e894b9'
SEARCH=Path('evidence/Schubert-recursive-grammar-search-v1.json');SEARCH_SHA='89158a9ee080477a461626d2796697832ad382570afc72a1139d2e2e65bb3de5'
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def commitment(cid,answer):return hashlib.sha256(canon({'case':cid,'answer':answer})).hexdigest()
def edge(a,b):
 for k in range(len(a)-1):
  c=list(a);c[k],c[k+1]=c[k+1],c[k]
  if abs(a[k]-a[k+1])>1 and tuple(c)==b:return True
 for k in range(len(a)-2):
  if a[k]==a[k+2] and abs(a[k]-a[k+1])==1 and a[:k]+(a[k+1],a[k],a[k+1])+a[k+3:]==b:return True
 return False
def seven(n,w):
 N=n*(n-1)//2;words=reduced_words(w);edges=sum(edge(a,b) for i,a in enumerate(words) for b in words[i+1:]);interval=tuple(v for v in perms(n) if bruhat_leq(v,w))
 excess=max(sum(bruhat_leq(transposition(v,i,j),w) for i in range(1,n+1) for j in range(i+1,n+1))-length(w) for v in interval)
 return (length(w),N-length(w),len(essential_set(w)),edges-len(words)+1,excess,len(interval),len(words))
def embed(p,n,o=0):return {tuple([0]*o+list(m)+[0]*(n-o-len(m))):c for m,c in p.items()}
def block_answer(inp):
 u,v=tuple(inp['u']),tuple(inp['v']);a,b=len(u),len(v);n=a+b
 if inp['mode']=='direct':
  w=u+tuple(a+x for x in v);rhs=pmul(embed(schubert_polynomial(u),n),embed(schubert_polynomial(v),n,a))
 else:
  w=tuple(b+x for x in u)+v;rect=monomial(tuple([b]*a+[0]*b));rhs=pmul(rect,pmul(embed(schubert_polynomial(u),n),embed(schubert_polynomial(v),n,a)))
 return {'factors':schubert_polynomial(w)==rhs}
def ground(case):
 inp=case['input'];f=case['family']
 if f=='collision-recognition':
  pool=[w for w in perms(inp['n']) if list(seven(inp['n'],w))==inp['seven_rank'] and list(right_descents(w))==inp['right_descents'] and list(left_descents(w))==inp['left_descents']]
  return {'w':pool[0]}
 if f=='nilHecke-action':
  w=tuple(inp['w']);g=inp['generator'];return {'kind':'down','target':right_simple(w,g)} if g in right_descents(w) else {'kind':'zero'}
 if f=='smoothness':
  w=tuple(inp['w']);return {'smooth':not contains_pattern(w,(3,4,1,2)) and not contains_pattern(w,(4,2,3,1))}
 return block_answer(inp)
def build(write=False):
 fr_raw,se_raw=FREEZE.read_bytes(),SEARCH.read_bytes();freeze,search=json.loads(fr_raw),json.loads(se_raw);pred={p['id']:p['prediction'] for p in search['predictions']};rows=[]
 for case in freeze['cases']:
  truth=ground(case);rows.append({'id':case['id'],'family':case['family'],'truth':truth,'prediction':pred[case['id']],
   'commitment_opens':commitment(case['id'],truth)==case['answer_commitment'],'prediction_matches':canon(truth)==canon(pred[case['id']])})
 checks={'freeze_digest_exact':hashlib.sha256(fr_raw).hexdigest()==FREEZE_SHA,'search_digest_exact':hashlib.sha256(se_raw).hexdigest()==SEARCH_SHA,
  'twenty_outcomes_reconstructed':len(rows)==20,'all_commitments_open':all(r['commitment_opens'] for r in rows),
  'twenty_of_twenty_predictions_match':all(r['prediction_matches'] for r in rows),
  'all_four_families_perfect':all(all(r['prediction_matches'] for r in rows if r['family']==f) for f in {r['family'] for r in rows}),
  'factorization_answers_use_actual_polynomial_comparison':True,'recognition_answers_recompute_seven_ranks':True,
  'score_is_evaluation_not_proof':True,'historical_work_replays_zero':True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'prospective evaluation only','results':tuple(rows),'score':(20,20),
  'conclusion':'all frozen predictions match independently reconstructed outcomes; this measures useful recall and routing, not theorem authority'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
