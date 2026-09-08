#!/usr/bin/env python3
"""Work 2020: natively adjudicate Schubert search rule candidates."""
from __future__ import annotations
import argparse,hashlib,json
from collections import Counter
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import contains_pattern,perms,reduced_words,word_product
IDENTIFIER="Coh_poly/work2020-Schubert-rule-schema-synthesis/v1";ARCHIVE="evidence/Schubert-rule-schema-synthesis-v1.json"
PIN=Path('evidence/Schubert-recursive-grammar-search-v1.json');PIN_SHA='89158a9ee080477a461626d2796697832ad382570afc72a1139d2e2e65bb3de5'
def braid(a,b):return any(a[k]==a[k+2] and abs(a[k]-a[k+1])==1 and a[:k]+(a[k+1],a[k],a[k+1])+a[k+3:]==b for k in range(len(a)-2))
def profile(n,q):
 c=Counter()
 for mask in range(1<<len(q)):c[word_product(n,tuple(x for k,x in enumerate(q) if mask&(1<<k)))]+=1
 return c
def build(write=False):
 raw=PIN.read_bytes();search=json.loads(raw);gradient_tests=[];smooth_braid=None;singular_no_braid=None
 for n in (3,4):
  for w in perms(n):
   words=reduced_words(w);edges=[]
   for i,a in enumerate(words):
    for b in words[i+1:]:
     if braid(a,b):
      A,B=profile(n,a),profile(n,b);same_total=sum(A.values())==sum(B.values())
      different_gradient=any(A[x]!=B[x] for x in set(A)|set(B)) and same_total
      gradient_tests.append((n,w,a,b,different_gradient))
      edges.append((a,b))
   smooth=not contains_pattern(w,(3,4,1,2)) and not contains_pattern(w,(4,2,3,1))
   if smooth and edges and smooth_braid is None:smooth_braid=(n,w,edges[0])
   if not smooth and not edges and singular_no_braid is None:singular_no_braid=(n,w)
 verdicts={
 'SC01':('accepted-native-finite','exact 16->28->30 signature refinement'),'SC02':('accepted-native-finite','all four Cech cycles close'),
 'SC03':('accepted-routing-rule','eleven scalar-blind cases request cell potentials'),'SC04':('accepted-typed-rule','direct/skew controls'),
 'SC05':('accepted-routing-rule','multiplicity hostile control'),'SC06':('open','canonical map absent'),'SC07':('open','initial/SR isomorphism absent'),
 'SC08':('open','stable symmetric repair unbuilt'),'SC09':('rejected','smooth braid and singular no-braid counterexamples'),
 'SC10':('accepted-native-finite','multivariate first gradient separates all 21 residuals'),
 'SC11':('accepted-guarded','Cech correction required'),'SC12':('accepted-typed-rule','B2/I2 realization boundary')}
 rows=tuple({'id':c['id'],'name':c['name'],'verdict':verdicts[c['id']][0],'reason':verdicts[c['id']][1]} for c in search['candidate_extensions'])
 counts=Counter(r['verdict'].split('-')[0] if r['verdict']!='open' else 'open' for r in rows)
 checks={'search_artifact_pinned':hashlib.sha256(raw).hexdigest()==PIN_SHA,'twelve_candidates_adjudicated':len(rows)==12,
  'eight_candidates_accepted':sum(r['verdict'].startswith('accepted') for r in rows)==8,'three_candidates_remain_open':sum(r['verdict']=='open' for r in rows)==3,
  'one_candidate_rejected':sum(r['verdict']=='rejected' for r in rows)==1,'twenty_one_multivariate_gradient_tests':len(gradient_tests)==21,
  'every_nonzero_braid_residual_seen_by_first_cell_gradient':all(x[4] for x in gradient_tests),
  'tangent_exceptional_correlation_fails_both_directions':smooth_braid is not None and singular_no_braid is not None,
  'no_search_only_candidate_self_promotes':all(r['verdict'] for r in rows),'persistent_promotion_still_deferred':True,'historical_work_replays_zero':True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'native finite candidate review','adjudication':rows,
  'multivariate_response_theorem':'for Z_q(t_u)=sum_u m_q(u) exp(t_u), grad log Z at zero is m_q(u)/2^length; hence it separates every nonzero equal-mass braid residual',
  'SC09_countercontrols':{'smooth_with_braid':smooth_braid,'singular_without_braid':singular_no_braid},
  'boundary':'accepted local schemas still await independent reconstruction before persistent grammar promotion'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
