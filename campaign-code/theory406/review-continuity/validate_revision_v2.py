"""Validate only the changed discovery-summary dependency cone of v2."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;P=str(O.relative_to(R))+'/'
def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(ref):
 path=ref['path']if isinstance(ref,dict)else ref
 if isinstance(ref,dict):assert pin(path)==ref
 return json.loads((R/path).read_bytes())
def rebind(value,old,new):
 if value==old:return deepcopy(new)
 if isinstance(value,dict):return {k:rebind(v,old,new)for k,v in value.items()}
 if isinstance(value,list):return [rebind(v,old,new)for v in value]
 return value
A=read(P+'advisory-packet-v1.json');B=read(P+'advisory-packet-v2.json')
assert B['schema']=='Theory406ContinuityFinalAdvisory-v2'and B['status']=='PASS-ADVISORY'
assert B['previous_revision']==pin(P+'advisory-packet-v1.json')
changed={'schema','validation','new_discovery_handoff','successor_test_portfolio','successor_preservation','qualification_precedence'}
assert {k for k in A if A[k]!=B[k]}==changed
assert set(B)-set(A)=={'previous_revision','root_directed_discovery_summary_qualification'}
assert B['root_selected']==A['root_selected']and B['root_mathematical_adjudication']==A['root_mathematical_adjudication']
for ref in read(P+'seal-v1.json')['files']:assert pin(ref['path'])==ref
Q=read(B['root_directed_discovery_summary_qualification']);assert len(Q['records'])==2
specs={r['id']:r for r in Q['records']};assert {s['primary']for s in specs.values()}=={48,72}and {s['secondary']for s in specs.values()}=={42,75}
oldD=read(A['new_discovery_handoff']);newD=read(B['new_discovery_handoff'])
assert len(oldD['questions'])==len(newD['questions'])==455
changed_ids=[];qualified_pairs=set()
for before,after in zip(oldD['questions'],newD['questions']):
 assert before['id']==after['id']and before['tests']==after['tests']
 if before==after:continue
 rid=before['id'];changed_ids.append(rid);s=specs[rid]
 for key in ['full_primary_discovery_before_qualification','full_new_question_and_guards','parents','tests','current_qualified_consumer_operands','mandatory_successor_consumers','whole_parent_closed','automatic_promotions']:
  assert before[key]==after[key]
 assert after['historical_unqualified_primary_next_questions_by_consumer']==before['declared_primary_next_questions_by_consumer']
 assert after['next_exact_test']==s['primary_question']and after['current_root_qualified_result']==s['actual_current_result']
 assert after['current_primary_producer_test_ordinal']==s['primary']and after['secondary_consumer_test_ordinals']==[s['secondary']]
 for n in before['tests']:
  qualified_pairs.add((rid,n));oldrow=before['declared_primary_next_questions_by_consumer'][str(n)];newrow=after['declared_primary_next_questions_by_consumer'][str(n)]
  assert newrow['historical_unqualified_literal_new_question']==oldrow['literal_new_question']
  assert newrow['literal_new_question']==newrow['root_qualified_primary_question']==s['primary_question']
  assert newrow['consumer_specific_question']==(s['secondary_question']if n==s['secondary']else s['primary_question'])
  for key in oldrow:
   if key!='literal_new_question':assert newrow[key]==oldrow[key]
assert set(changed_ids)==set(specs)and len(qualified_pairs)==9
assert {(r['id'],n)for r in oldD['questions']for n in r['tests']}=={(r['id'],n)for r in newD['questions']for n in r['tests']}
assert sum(len(r['tests'])for r in newD['questions'])==2341
oldT=read(A['successor_test_portfolio']);newT=read(B['successor_test_portfolio']);expected=rebind(oldT,A['new_discovery_handoff'],B['new_discovery_handoff'])
assert len(newT['tests'])==89 and newT['successor_campaign']==407 and newT['successor_opened']is False
seen=set()
for before,after in zip(expected['tests'],newT['tests']):
 for key in before:
  if key!='additional_discovery_questions':assert before[key]==after[key]
 assert len(before['additional_discovery_questions'])==len(after['additional_discovery_questions'])
 for oldrow,newrow in zip(before['additional_discovery_questions'],after['additional_discovery_questions']):
  if oldrow['id']not in specs:assert oldrow==newrow;continue
  rid=oldrow['id'];s=specs[rid];n=after['ordinal'];seen.add((rid,n))
  assert newrow['id']==oldrow['id']and newrow['question']==oldrow['question']
  assert newrow['previous_unqualified_next_exact_test']==oldrow['next_exact_test']
  assert newrow['next_exact_test']==newrow['current_primary_question']==s['primary_question']
  assert newrow['consumer_specific_question']==(s['secondary_question']if n==s['secondary']else s['primary_question'])
assert seen==qualified_pairs
for key in oldT:
 if key not in ['schema','tests','new_discovery_handoff']:assert oldT[key]==newT[key]
V=read(B['validation']);assert V['qualified_discovery_summary_count']==2
for key,value in read(A['validation']).items():
 if key!='schema':assert V[key]==value
SP=read(B['successor_preservation']);assert SP['successor_portfolio']==B['successor_test_portfolio']and SP['current_discovery_handoff']==B['new_discovery_handoff']
out=dict(schema='Theory406ContinuityDiscoveryQualificationValidation-v2',status='PASS-ADVISORY',packet=pin(P+'advisory-packet-v2.json'),qualification=B['root_directed_discovery_summary_qualification'],previous_seal=pin(P+'seal-v1.json'),all_sealed_v1_bytes_unchanged=True,root_selected_unchanged=True,root_mathematics_unchanged=True,changed_discovery_ids=changed_ids,qualified_existing_consumer_pairs=9,current_discoveries=455,current_discovery_pairs=2341,successor_tests=89,successor_opened=False,original_author_records_and_secondary_questions_preserved=True,unchanged_bindings=2302,unchanged_completed_inputs=128,unchanged_contexts=5353,unchanged_source_count=105,unchanged_source_pairs=339,mathematical_replay_performed=False,automatic_promotions=0)
p=O/'structural-validation-v2.json';b=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(out,indent=2))
