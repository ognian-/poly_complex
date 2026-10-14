"""Prove the v2 continuity delta is exactly the admitted terminology projection.
Reuses sealed v1 structural review. No mathematical or source execution replay.
"""
from pathlib import Path
from hashlib import sha256
import argparse,gzip,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D=str(O.relative_to(R))+'/'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):assert pin(p['path'])==p;p=p['path']
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def canon(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def freeze(stem,j):
 p=O/(stem+'-v2.json');b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
oldseal=read(O/'seal-v1.json')
for ref in oldseal['files']:assert pin(ref['path'])==ref,('Changed sealed v1 file',ref['path'])
prior_validation=read(O/'structural-validation-v1.json');assert prior_validation['status']=='PASS-ADVISORY'
a=read('campaign-code/theory409/root/selected-records-input-v1.json');b=read('campaign-code/theory409/root/selected-records-input-v2.json')
oldsel=pin('campaign-code/theory409/root/selected-records-input-v1.json');newsel=pin('campaign-code/theory409/root/selected-records-input-v2.json')
assert b['previous_revision']==oldsel and len(a['records'])==len(b['records'])==89
qualified=b['current_terminology_qualification'];affected=[21,24,32,33,51,80,81,86];assert qualified['affected_ordinals']==affected and qualified['new_mathematical_authority']is False
assert{key for key in b if key not in a}=={'previous_revision','revision_reason','current_terminology_qualification'}
for k in a:
 if k!='records':assert a[k]==b[k],k
statementmap={};guardmap={};actual=[]
for x,y in zip(a['records'],b['records']):
 if x==y:continue
 actual.append(x['ordinal']);assert{x for x in x if x in y}==set(y)
 assert{k for k in x if x[k]!=y[k]}=={'statement','guards'}
 assert y['statement']==x['statement'].replace('normalization rings','completed image rings')
 assert y['guards']==x['guards']+[qualified['qualified_statement']]
 statementmap[x['statement']]=y['statement'];guardmap[tuple(x['guards'])]=y['guards']
assert actual==affected
mapping={canon(oldsel):newsel};changed=[]
for p in sorted(O.glob('*-v2.json*')):
 if p.name in ['revision-validation-v2.json','independent-semantic-review-v2.json','seal-v2.json']:continue
 old=p.with_name(p.name.replace('-v2.json','-v1.json'));assert old.exists(),('Unexpected v2 role',p.name)
 mapping[canon(pin(old))]=pin(p);changed.append((old,p))
assert any(p.name=='advisory-packet-v2.json'for _,p in changed)
substitutions=dict(pins=0,statements=0,guard_lists=0)
def project(v):
 if isinstance(v,dict):
  if set(v)=={'path','bytes','sha256'}and canon(v)in mapping:
   substitutions['pins']+=1;return mapping[canon(v)]
  return{k:project(x)for k,x in v.items()}
 if isinstance(v,list):
  if all(isinstance(x,str)for x in v)and tuple(v)in guardmap:
   substitutions['guard_lists']+=1;return guardmap[tuple(v)]
  return[project(x)for x in v]
 if isinstance(v,str)and v in statementmap:
  substitutions['statements']+=1;return statementmap[v]
 return v
verified=[]
for old,p in changed:
 expected=project(read(old));now=read(p)
 if p.name=='advisory-packet-v2.json':
  expected.update(schema='Theory409ContinuityFinalAdvisory-v2',previous_revision=pin(old),selection_terminology_qualification=qualified)
 assert expected==now,('Unexpected continuity projection change',p.name)
 verified.append(dict(previous=pin(old),current=pin(p),only_qualified_projection_changes=True))
P=read(O/'advisory-packet-v2.json');Q=read(O/'advisory-packet-v1.json')
roles=['validation','complete_binding_supplement','residual_decisions','residual_handoff','local_debt_lifecycle','successor_test_portfolio','current_parent_passes','source_followups','source_action_addenda','successor_preservation']
for role in roles:assert pin(P[role]['path'])==P[role]
assert P['root_selected']==newsel and P['new_whole_binding_closures']==0
# Explicit conservation checks on every field whose authority must not move.
B1=read(Q['complete_binding_supplement']);B2=read(P['complete_binding_supplement']);assert len(B2['rows'])==2299
for x,y in zip(B1['rows'],B2['rows']):
 for key in ['binding_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','actual_primary_receiver_pass','current_watched_producer_passes']:
  assert x.get(key)==y.get(key),(key,x['commitment_id'],x['facet_id'])
 assert x['current_residual']['historical_full_unclosed_literal_predicate']==y['current_residual']['historical_full_unclosed_literal_predicate']
L1=read(Q['local_debt_lifecycle']);L2=read(P['local_debt_lifecycle']);assert L1['completed_bindings']==L2['completed_bindings']and len(L2['completed_bindings'])==131
F1=read(Q['source_followups']);F2=read(P['source_followups']);assert F1['source_actions']==F2['source_actions']and F1['additional_source_followups']==F2['additional_source_followups']
T1=read(Q['successor_test_portfolio']);T2=read(P['successor_test_portfolio']);assert len(T2['tests'])==89
for x,y in zip(T1['tests'],T2['tests']):
 for key in ['ordinal','id','current_exact_residuals','next_exact_test','preserved_current_next_exact_test','inherited_hostile_controls','source_action_ordinals','reopening_conditions','source_specific_consumer_followups','additional_discovery_questions']:
  assert project(x[key])==y[key],(key,x['ordinal'])
assert T2['successor_campaign']==410 and not T2['successor_opened']
out=dict(schema='Theory409ContinuityTerminologyRevisionValidation-v2',status='PASS-ADVISORY',advisory=pin(O/'advisory-packet-v2.json'),previous_advisory=pin(O/'advisory-packet-v1.json'),previous_seal=pin(O/'seal-v1.json'),previous_structural_validation=pin(O/'structural-validation-v1.json'),previous_seal_files_verified=len(oldseal['files']),selection_previous=oldsel,selection_current=newsel,qualified_ordinals=affected,qualification=qualified,changed_role_files=verified,reused_unchanged_advisory_roles={k:v for k,v in P.items()if isinstance(v,dict)and set(v)=={'path','bytes','sha256'}and k in Q and Q[k]==v},substitution_counts=substitutions,counts=prior_validation['counts'],whole_binding_closures=0,original_literal_predicates_and_contexts_unchanged=True,all_residuals_and_next_tests_unchanged=True,all_source_records_unchanged=True,all_consumer_investigations_reused=True,previous_evidence_not_rewritten=True,mathematical_replay=False,new_independent_execution_credit=0,root_authority_required=True,automatic_promotions=0)
ref=freeze('revision-validation',out);print(json.dumps(dict(status='PASS-ADVISORY',validation=ref,changed_role_files=len(verified),qualified_ordinals=affected,substitution_counts=substitutions),indent=2))
