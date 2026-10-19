#!/usr/bin/env python3
"""Prepare a populated, unapproved closure candidate from frozen actual evidence."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3]; B=Path('campaign-code/theory439'); D=B/'continuity'
def load(p):return json.loads((R/p).read_text())
def pin(p):
 p=Path(p);raw=(R/p).read_bytes();return dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def write(p,v):
 raw=(json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode();q=R/p
 if q.exists() and q.read_bytes()!=raw:raise ValueError('Choose a new immutable version: '+str(q))
 q.write_bytes(raw);return pin(p)
plan=load(D/'closure-plan-template-v1.json')
scope=load(D/'successor-mathematical-scope-v1.json')
records=load(B/'root/selected-records-v2.json')['records']
publication=pin('theory439-scoped-math-publication-v1.json')
math=pin(B/'root/mathematical-adjudication-v1.json')
facets=pin(B/'root/facet-handoff-v1.json')
search=pin(B/'root/research-search/receipt-v1.json')
source=pin(B/'root/source-context-v1.json')
plan['adjudicated_by']='pending root approval of this populated candidate'
plan['approved']=False
plan['template_only']=False
plan['preparation_status']='POPULATED-CANDIDATE-NOT-AUTHORIZED-TO-STAGE'
plan['new_questions']=[]
plan['new_question_reason']='All new constructions, obstructions and residuals refine the nineteen existing active facets; no distinct parent completion predicate is introduced. Deferred obligations retain their exact existing identity and watches.'
plan['change']=dict(reason='Actual cyclic-three Kummer identification and old donor comparison, restricted actual octic descent image with primitive rank38 extension, denominator128 moving recipe with eight original markings and resolved degree64 inverse supply new guarded producers. The shared full-character first-order cancellation and singular-boundary operands preserve their precise residuals. Eleven written results and three separately callable services are published; no full parent closes.',changes=dict(commitment_ids=[x['commitment_id'] for x in scope['active']],inputs=[x['id'] for x in records],lines=['hodge','compiler','geometric-compiler','literature','search']),evidence=[math,publication,facets,pin(B/'root/publication-admission-v2.json')])
for active in scope['active']:
 cid=active['commitment_id'];a=plan['attempts'][cid]
 lane='k3' if '-k3-' in cid else 'octic' if cid=='paper-detour-octic-orbit-lattice-marking' else 'moving'
 qs=B/'root/k3/question-freeze-v1.json' if lane=='k3' else B/lane/'question-freeze-v1.json'
 sm=B/'root/k3/source-adapters-v1.json' if lane=='k3' else B/lane/('source-adapters-v1.json' if lane=='octic' else 'source-to-execution-v1.json')
 evidence=[facets,math,pin(B/f'review-{lane}/manifest-v1.json')]
 if lane=='k3':evidence += [pin(B/'root/k3/integral-abelian-identification-v2.md'),pin(B/'root/k3/old-marking-comparison-v1.md')]
 elif lane=='octic':evidence += [pin(B/'octic/arithmetic-and-geometry-proof-v1.md'),pin(B/'octic/facet-receipts-v1.json')]
 else:evidence += [pin(B/'moving/moving-advances-proof-v1.md'),pin(B/'moving/inverse-resolution-proof-v1.md')]
 a.update(outcome='partial',result=active['latest_result'],next_action=active['next_action']+' Preserve every remaining facet in the pinned handoff.',evidence=evidence,prospective_search=[pin(qs),search],source_mechanisms=[pin(sm),source],atlas_publication=[publication,pin(B/'root/publication-admission-v2.json')],root_adjudication=[math,pin(B/'root/scoped-math-publication-admission-v1.json')],atlas_disposition=dict(status='published-written-scoped-results-and-separately-callable-checked-service; no new native constructor',record_ids=[x['id'] for x in records if cid in x['paper_commitment_ids']],full_parent_closed=False),revisit_triggers=[x['next_test'] for x in active['facets']])
plan['four_client_halo']=[pin(B/'blind-halo/manifest-v1.json'),pin(B/'root/campaign-lanes-v1.json')]
plan['fresh_source_readers']=[source,pin(B/'root/k3/source-adapters-v1.json'),pin(B/'octic/source-adapters-v1.json'),pin(B/'moving/source-to-execution-v1.json')]
plan['skeptical_review']=[pin(B/f'review-{x}/manifest-v1.json') for x in ['k3','octic','moving','paper']]+[pin(B/'review-runtime/service-runtime-review-v2.json')]
plan['trajectory_evaluation']=[pin(D/'trajectory-evaluation-v2.json')]
effort=load(B/'root/effort-v1.json')
plan['paper_to_execution']=dict(actual_units=effort['actual_units'],implementation_units=effort['implementation_units'],administration_and_writing_excluded=True,evidence=[pin(B/'root/effort-v1.json'),source],rationale=effort['reconciliation'])
plan['facet_handoff']=facets
plan['mathematical_successor']=pin(D/'successor-mathematical-scope-v1.json')
plan['runtime_boundary']='This closure candidate pins actual written publication and independently executed wrappers. Final configured-current dispatch qualification is a separate required publication receipt and is not preclaimed here.'
print(json.dumps(dict(status='POPULATED-ROOT-APPROVAL-REQUIRED',plan=write(D/'closure-plan-candidate-v1.json',plan),events_proposed=4,new_registrations=0,parent_closures=0,active_parents=3,deferred=275,facets=19),indent=2))
