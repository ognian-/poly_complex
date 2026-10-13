"""Independent conservation audit of frozen primary packets, before root admission."""
from common_v1 import *
from collections import Counter

S=read('campaign-code/theory397/execution-scope-v1.json')
Q=read(OUT/'literal-producer-questions-v1.json.gz')['rows']
files={'analytic':'analytic/binding-handoff-v1.json','geometry':'geometry/binding-followups-v1.json','integral-history':'integral-history/complete-binding-handoff-v1.json.gz'}
owners={i:lane for lane,p in S['assignments'].items() for i in read(p)['binding_row_indices']}
profiles=read('campaign-code/theory397/integral-history/facet-producer-guard-passes-v1.json')['profiles']
rows=[];errors=[];seen=set()
for lane,tail in files.items():
 path='campaign-code/theory397/'+tail
 for j,r in enumerate(read(path)['rows']):
  i=r['binding_index'];q=Q[i]
  assert i not in seen;seen.add(i)
  assert owners[i]==lane
  assert (r['commitment_id'],r['facet_id'],r['all_context_indices'])==(q['commitment_id'],q['facet_id'],q['all_historical_context_indices'])
  assert r['original_question']==q['literal_facet_question']
  assert r.get('original_completion_test',r.get('literal_completion_test'))==q['literal_completion_test']
  assert r['original_parent_question']==q['original_parent_question']
  assert r['original_parent_completion_test']==q['original_parent_completion_test']
  if lane=='analytic':
   arg=r['producer_guard_pass'];ns=arg['new_test_ordinals'];remaining=arg['precise_remaining_operand'];nxt=r['next_exact_test']
   assert r['literal_guards']==q['guards']
  elif lane=='geometry':
   arg=r['receiver_local_argument'];ns=[a['ordinal'] for a in r['changed_receiver_followups']]
   remaining=[a['remaining_transport'] for a in r['changed_receiver_followups']];nxt=r['reopening_conditions']
  else:
   prof=profiles[int(r['current_changed_facet_pass']['json_pointer'].split('/')[-1])]
   assert prof['facet_id']==q['facet_id']
   arg=r['new_substantive_producer_argument'];ns=sorted({n for a in prof['new_producer_assessments'] for n in a['producer_tests']})
   remaining=r['remaining_operand'];nxt=r['next_exact_test']
  assert arg and remaining and nxt
  for k in ('whole_binding_closed','broader_parent_closed','facet_closed','original_parent_closed','original_predicate_satisfied','original_literal_guard_executed'):
   assert not r.get(k,False),(i,k)
  rows.append(dict(binding_index=i,commitment_id=q['commitment_id'],facet_id=q['facet_id'],lane=lane,primary_receiver_pass=ptr(path,'/rows/'+str(j)),matched_primary_test_ordinals=sorted(set(ns)),current_argument_present=True,exact_question_completion_parent_context_match=True,independent_binding_experiment=False,source_policy_only=not ns,root_current_qualification_required=True))
assert seen==set(range(2290));rows.sort(key=lambda r:r['binding_index'])
source_files=[('analytic','analytic/source-actions-v1.json','rows'),('geometry','geometry/source-actions-v1.json','source_actions'),('integral-history','integral-history/literal-source-coverage-v1.json','source_actions')]
sources=[]
for lane,tail,key in source_files:
 path='campaign-code/theory397/'+tail
 for i,r in enumerate(read(path)[key]):
  sources.append(dict(source_action_ordinal=r['source_action_ordinal'],lane=lane,primary_pass=ptr(path,'/'+key+'/'+str(i)),status=r.get('status',r.get('pass_type','changed-receiver-advisory')),literal_source_closed=False,current_qualification_required=True))
assert sorted(x['source_action_ordinal']for x in sources)==list(range(46));sources.sort(key=lambda x:x['source_action_ordinal'])
supp=[]
for lane,tail,key in [('analytic','analytic/source-actions-v1.json','supplemental_rows'),('geometry','geometry/source-actions-v1.json','supplemental_sources'),('integral-history','integral-history/supplemental-source-coverage-v1.json','sources')]:
 path='campaign-code/theory397/'+tail
 for i,r in enumerate(read(path)[key]):supp.append(dict(id=r['id'],lane=lane,primary_pass=ptr(path,'/'+key+'/'+str(i))))
old=read(S['complete_inputs']['literal_and_supplemental_sources'])
root_needed=[x['id']for x in old['additional_source_followups']if x['id']not in {r['id']for r in supp}]
assert len(supp)==15 and len(root_needed)==8
policy=[r['binding_index']for r in rows if r['source_policy_only']]
save('primary-binding-associations-v1.json',dict(schema='Theory397IndependentPrimaryBindingAssociations-v1',rows=rows,primary_binding_counts=Counter(r['lane']for r in rows),mathematical_association_count=2290-len(policy),source_policy_binding_indices=policy,source_policy_requires_actual_current_runtime=True,automatic_promotions=0))
save('primary-conservation-audit-v1.json',dict(schema='Theory397IndependentPrimaryConservationAudit-v1',status='PASS-PRELIMINARY-NOT-ADMISSION',scope=pin('campaign-code/theory397/execution-scope-v1.json'),literal_questions=pin(OUT/'literal-producer-questions-v1.json.gz'),bindings=2290,facets=len({r['facet_id']for r in rows}),parents=len({r['commitment_id']for r in rows}),active_contexts=len({x for r in Q for x in r['all_historical_context_indices']}),literal_source_actions=sources,inherited_supplemental_primary_passes=supp,root_supplemental_passes_required=root_needed,policy_binding_indices=policy,original_predicates_and_contexts_unchanged=True,whole_binding_closures=0,independent_binding_experiments_claimed=0,mathematical_admission_pending=True,root_selected_and_operative_corrections_pending=True,automatic_promotions=0))
print('PASS preliminary conservation:',len(rows),'bindings;',len(policy),'source-policy-only;',len(sources),'literal sources;',len(supp),'supplemental passes +',len(root_needed),'root pending')
