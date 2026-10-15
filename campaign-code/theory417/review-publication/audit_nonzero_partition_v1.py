#!/usr/bin/env python3
"""Hostile tests of actual closure helpers using EXPLICIT NONAUTHORITATIVE fixtures.

Real opening identities/context arrays/literal predicates are used. Selected
producer, root admission, and mathematical verdict are synthetic and establish
no real completion. Every mutation is repinned in memory to reach content guards.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from collections import defaultdict
import json,sys,gzip,importlib.util
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/D/'publication-engineering'));sys.path.insert(0,str(R/D/'publication-prep'))
import whole_binding_closure_v1 as binding
from derive_context_counts_v1 import derive_counts
from review_count_view_v2 import review_count_view
from compact_questions_v1 import context_inventory

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def need(x,s):
 if not x:raise ValueError(s)
def put(p,j):
 assert p.startswith(O);(R/p).write_text(json.dumps(j,sort_keys=True,indent=2)+'\n');return pin(p)
scope=read(D+'root/execution-scope-v1.json');opref=scope['operative_binding_view'];opening=read(opref['path'])
oldref=scope['local_debt_lifecycle'];old=read(oldref['path']);literalpath=D+'review-continuity/literal-closure-predicates-v1.json';literal=read(literalpath);litref=pin(literalpath)
contexts=context_inventory(scope);occ=defaultdict(list)
for i,r in enumerate(contexts['contexts']):occ[r['commitment_id'],r['facet_id']].append(i)
for r in literal['rows']:need(occ[r['commitment_id'],r['facet_id']]==r['all_context_indices'],'actual occurrence index differs')
checks=[]
def accept(n,fn):
 result=fn();checks.append(dict(name=n,expectation='accept',passed=True));return result
def reject(n,fn):
 try:fn()
 except (AssertionError,ValueError,KeyError,TypeError)as e:checks.append(dict(name=n,expectation='reject',passed=True,error=str(e)))
 else:raise AssertionError('hostile accepted: '+n)
def fixture():
 virtual={O+'fixture-selected-v1.json':dict(records=[dict(id='AUDIT-FIXTURE-ONLY')])}
 def vp(p):
  if p not in virtual:return pin(p)
  b=json.dumps(virtual[p],sort_keys=True).encode();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 def vr(p):return deepcopy(virtual[p])if p in virtual else read(p)
 def ck(ref):need(vp(ref['path'])=={k:ref[k]for k in ('path','bytes','sha256')},'changed fixture/file pin')
 sref=vp(O+'fixture-selected-v1.json')
 rows=[]
 for i,r in enumerate(literal['rows']):
  rows.append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],literal_reference=dict(**litref,json_pointer='/rows/'+str(i)),literal_facet_question=r['literal_facet_question'],literal_completion_test=r['literal_completion_test'],literal_guards=r['guards'],proof_evidence=[pin(D+'review-continuity/literal-semantic-predecision-v1.json')],dependency_evidence=[opref],reopening_conditions=['Fixture only: all true mathematical and root authorization conditions remain pending.'],record_ids=['AUDIT-FIXTURE-ONLY'],full_literal_predicate_proved=True,full_parent_closed=False))
 rv=dict(schema='Theory417IndependentExactBindingReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,recommendation='ACCEPT-EXACT-LITERAL-BINDINGS',selected_records=sref,opening_operative_view=opref,literal_questions=litref,accepted_bindings=deepcopy(rows),new_whole_binding_closures=len(rows),broad_parent_closures=0,completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True)
 virtual[O+'fixture-review-v1.json']=rv
 ad=dict(schema='Theory417ExactBindingCompletionAdmission-v1',automatic_promotions=0,root_adjudicated=True,adjudicated_by='root',full_parent_closed=False,all_broad_original_parents_pending=True,selected_records=sref,opening_operative_view=opref,literal_questions=litref,independent_review=vp(O+'fixture-review-v1.json'),completed_bindings=rows)
 virtual[O+'fixture-admission-v1.json']=ad
 de=dict(new_whole_binding_closures=len(rows),new_exact_local_discharges=len(rows),binding_completion_admission=vp(O+'fixture-admission-v1.json'))
 return virtual,vp,vr,ck,sref,rv,ad,de

def admission_case(which=None,mutation=None,stale=False):
 virtual,vp,vr,ck,sref,rv,ad,de=fixture()
 targets={'review':rv,'admission':ad,'decisions':de}
 if which:mutation(targets[which])
 if not stale:
  ad['independent_review']=vp(O+'fixture-review-v1.json');de['binding_completion_admission']=vp(O+'fixture-admission-v1.json')
 return binding.validate_admission(de,sref,opref,vr,ck)
admitted=accept('three real literal identities with explicit in-memory authority fixtures',admission_case)
for which,key,value in [('decisions','new_whole_binding_closures',False),('decisions','new_exact_local_discharges',False),('decisions','new_whole_binding_closures',2),('admission','schema','Theory416ExactBindingCompletionAdmission-v1'),('admission','automatic_promotions',False),('admission','root_adjudicated',False),('admission','adjudicated_by','reviewer'),('admission','full_parent_closed',True),('admission','all_broad_original_parents_pending',False),('admission','selected_records',opref),('review','automatic_promotions',False),('review','status','PASS'),('review','independent_of_primary',False),('review','recommendation','PRESERVE-EXACT-COMPLETED-PREFIX'),('review','broad_parent_closures',False)]:
 reject(which+'/'+key,lambda w=which,k=key,v=value:admission_case(w,lambda j:j.__setitem__(k,v)))
for field,value in [('literal_facet_question','changed'),('literal_completion_test','weaker'),('literal_guards',[]),('full_literal_predicate_proved',False),('full_parent_closed',True),('record_ids',[]),('record_ids',['unselected']),('proof_evidence',[]),('dependency_evidence',[]),('reopening_conditions',[])]:
 reject('admitted row/'+field,lambda k=field,v=value:admission_case('admission',lambda j:j['completed_bindings'][0].__setitem__(k,v)))
reject('duplicate literal binding',lambda:admission_case('admission',lambda j:j['completed_bindings'].append(j['completed_bindings'][0])))
reject('independent review changed literal predicate',lambda:admission_case('review',lambda j:j['accepted_bindings'][0].__setitem__('literal_completion_test','changed')))
reject('changed admission stale digest',lambda:admission_case('admission',lambda j:j.__setitem__('root_adjudicated',False),True))
virtual,vp,vr,ck,sref,review,admission,decisions=fixture()
counted,projection=accept('nonzero review count projection from exact real opening sets',lambda:review_count_view(review,vp(O+'fixture-review-v1.json'),opref,sref,vr,vp))
life=deepcopy(old);life['completed_bindings']=binding.expected_lifecycle(old['completed_bindings'],admission)
new={(r['commitment_id'],r['facet_id'])for r in admission['completed_bindings']};pend={tuple(p)for p in opening['operative_pairs']}
succ=deepcopy(opening);succ['operative_pairs']=[p for p in opening['operative_pairs']if tuple(p)not in new];succ['completed_local_pairs']=opening['completed_local_pairs']+[list(p)for p in sorted(new)]
local=dict(automatic_promotions=0,root_adjudicated=True,adjudicated_by='root',full_parent_closed=False,remaining_broader_questions_retained=True,completed_bindings=admission['completed_bindings'],new_whole_binding_closures=len(new),binding_completion_admission=vp(O+'fixture-admission-v1.json'),record_ids=['AUDIT-FIXTURE-ONLY'],old_completed_inputs=len(old['completed_bindings']),new_completed_inputs=len(life['completed_bindings']),prospective_binding_investigations=len(pend))
residual=dict(automatic_promotions=0,root_adjudicated=True,residual_targets={'AUDIT-FIXTURE-ONLY':dict(full_parent_closed=False,new_pending_records=[],existing_bindings=[dict(commitment_id=c,facet_id=f)for c,f in sorted(pend-new)],cross_line_guard_bindings=[])})
def partition(which=None,mut=None):
 docs=deepcopy([old,life,opening,succ,local,counted,residual])
 if which is not None:mut(docs[which])
 return binding.exact_partition(*docs)
part=accept('exact prospective nonzero partition and completed byte-evidence prefix',partition)
for i,label,fn in [(1,'changed old completion evidence',lambda j:j['completed_bindings'][0].__setitem__('hostile',True)),(1,'dropped old completion',lambda j:j['completed_bindings'].pop(0)),(3,'dropped pending',lambda j:j['operative_pairs'].pop()),(3,'historical reordered',lambda j:j['all_historical_pairs'].reverse()),(3,'closed row reopened',lambda j:j['operative_pairs'].append(j['completed_local_pairs'][-1])),(4,'wrong appended completed count',lambda j:j.__setitem__('new_completed_inputs',999)),(4,'parent closure',lambda j:j.__setitem__('full_parent_closed',True)),(6,'discharged row retained as residual',lambda j:j['residual_targets']['AUDIT-FIXTURE-ONLY']['existing_bindings'].append(dict(zip(('commitment_id','facet_id'),next(iter(new))))))]:
 reject(label,lambda i=i,fn=fn:partition(i,fn))
coverage=dict(rows=[dict(commitment_id=c,facet_id=f,all_context_indices=occ[c,f])for c,f in sorted(pend)])
counts=accept('context occurrence retirement derived from actual historical arrays',lambda:derive_counts(contexts,coverage,opening,admission,life))
for label,fn in [('duplicate context occurrence',lambda c:c['rows'][0]['all_context_indices'].append(c['rows'][0]['all_context_indices'][0])),('missing context occurrence',lambda c:c['rows'][0]['all_context_indices'].pop()),('missing binding coverage',lambda c:c['rows'].pop()),('duplicate binding coverage',lambda c:c['rows'].append(c['rows'][0]))]:
 def bad(fn=fn):
  c=deepcopy(coverage);fn(c);return derive_counts(contexts,c,opening,admission,life)
 reject(label,bad)
receipt=dict(schema='Theory417IndependentNonzeroClosureFixtureReview-v1',status='PASS-ADVISORY-FIXTURES-ONLY',automatic_promotions=0,root_adjudicated=False,actual_mathematical_admission=False,actual_campaign_closure_executed=False,fixture_kind=__doc__,checks=checks,positive_checks=sum(c['expectation']=='accept'for c in checks),hostile_checks=sum(c['expectation']=='reject'for c in checks),conditional_partition=part,conditional_context_counts=counts,conditional_local_identities=[dict(commitment_id=c,facet_id=f,actual_historical_context_indices=occ[c,f])for c,f in sorted(new)],opening_operative_view=opref,literal_questions=litref,helpers=[pin(D+'publication-engineering/'+p)for p in ('whole_binding_closure_v1.py','review_count_view_v2.py','derive_context_counts_v1.py')],audit_program=pin(O+'audit_nonzero_partition_v1.py'),pending=['Actual root-selected records, full mathematical independent review and admission','Actual serialized root lifecycle/local/residual/successor','Official commitment closure and complete coverage'],substantive_research_effort=0,protected_paper_to_execution_effort=0)
put(O+'nonzero-closure-fixture-review-v1.json',receipt)
print(json.dumps({k:receipt[k]for k in ('status','positive_checks','hostile_checks','conditional_partition','conditional_context_counts')}))
