#!/usr/bin/env python3
"""Actual authorized root serialization, before final global publication."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,gzip,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/D/'publication-engineering'));sys.path.insert(0,str(R/D/'publication-prep'))
import whole_binding_closure_v1 as binding
from review_count_view_v2 import review_count_view
from compact_questions_v1 import context_inventory
from derive_context_counts_v1 import derive_counts
from finish_campaign_v7 import qualified_coverage_counts
cache={}
def read(p):
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return deepcopy(cache[p])
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def check(ref):assert pin(ref['path'])=={k:ref[k]for k in('path','bytes','sha256')},ref['path']
def get(ref):check(ref);return read(ref['path'])
roles=read(D+'root/input-versions-v1.json')['inputs'];scope=read(D+'root/execution-scope-v1.json');opening=get(scope['operative_binding_view']);old=get(scope['local_debt_lifecycle']);contract=read(D+'root/publication-contract-v1.json');decisions=get(contract['root_publication_decisions']);selected=roles['selected_records'];life=get(roles['local_debt_lifecycle']);res=get(roles['residual_decisions']);q=read(D+'root/count-semantics-qualification-v1.json');coverage=get(q['coverage']);qualified=get(q['qualified_coverage']);local=read(D+'root/local-binding-completion-v1.json')
ad=binding.validate_admission(decisions,selected,scope['operative_binding_view'],read,check);binding.validate_lifecycle(old['completed_bindings'],life['completed_bindings'],ad)
rv=get(decisions['local_binding_independent_review']);counted,projection=review_count_view(rv,decisions['local_binding_independent_review'],scope['operative_binding_view'],selected,read,pin)
contexts=context_inventory(scope);counts=derive_counts(contexts,coverage,opening,ad,life);assert qualified_coverage_counts(q,coverage,qualified,contexts,opening,life,ad)==counts
assert local['completed_bindings']==ad['completed_bindings'] and local['binding_completion_admission']==decisions['binding_completion_admission']
closed={(r['commitment_id'],r['facet_id'])for r in ad['completed_bindings']};pending=set(map(tuple,opening['operative_pairs']))-closed
binding.validate_residuals(res,set(map(tuple,opening['operative_pairs'])),closed)
assert len(coverage['rows'])==2275 and {(r['commitment_id'],r['facet_id'])for r in coverage['rows']if r['facet_closed']}==closed
assert coverage['root_adjudicated']is True and coverage['root_adoption_required']is False
check(coverage['root_authority'])
assert all(r['prospective_attempt_accepted']is True and r['root_substantive_attempt_adjudication_required']is False and r['root_mathematical_qualification']==coverage['root_authority'] and r['full_parent_closed']is False for r in coverage['rows'])
assert counts['successor_pending_bindings']==len(pending)==2272 and counts['successor_completed_bindings']==len(life['completed_bindings'])==158
checks=[]
def reject(n,f):
 try:f()
 except(ValueError,AssertionError,KeyError,TypeError)as e:checks.append(dict(name=n,passed=True,error=str(e)))
 else:raise AssertionError('hostile accepted: '+n)
for n,fn in [('missing context',lambda c:c['rows'][0]['all_context_indices'].pop()),('duplicate context',lambda c:c['rows'][0]['all_context_indices'].append(c['rows'][0]['all_context_indices'][0])),('closed investigations removed',lambda c:c.__setitem__('rows',[r for r in c['rows']if not r['facet_closed']]))]:
 def bad(fn=fn):
  c=deepcopy(coverage);fn(c);derive_counts(contexts,c,opening,ad,life)
 reject(n,bad)
for n,fn in [('inflated successor contexts',lambda j:j.__setitem__('successor_pending_contexts',j['successor_pending_contexts']+1)),('Boolean promotion zero',lambda j:j.__setitem__('automatic_promotions',False)),('missing qualification authority',lambda j:j.__setitem__('root_adjudicated',False))]:
 def bad(fn=fn):
  qq=deepcopy(q);fn(qq);qualified_coverage_counts(qq,coverage,qualified,contexts,opening,life,ad)
 reject(n,bad)
r=dict(schema='Theory417IndependentRootSerializationReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,actual_root_decisions=contract['root_publication_decisions'],root_input_versions=pin(D+'root/input-versions-v1.json'),root_count_qualification=pin(D+'root/count-semantics-qualification-v1.json'),root_lifecycle=roles['local_debt_lifecycle'],root_residuals=roles['residual_decisions'],actual_completed_prefix_exact=True,actual_completed_append_exact=True,full_opening_investigation_coverage=True,all_coverage_rows_root_adjudicated=True,broad_parent_closures=0,derived_counts=counts,review_projection=projection,hostile_checks=checks,actual_final_global_successor_checked=False,actual_final_public_validation_checked=False,remaining=['Exact serialized global successor, official closure/successor receipts, final public invocation review'],audit_program=pin(O+'audit_root_serialization_v1.py'),substantive_research_effort=0,protected_paper_to_execution_effort=0)
(R/O/'root-serialization-review-v1.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=r['status'],counts=counts,hostile_checks=len(checks))))
