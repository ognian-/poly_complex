"""Root correction: make the accepted403 discussion union operative explicitly."""
from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory403');R=D/'root'
def read(p):return json.loads(Path(p).read_bytes())
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,x):
 p=Path(p);raw=json.dumps(x,indent=2,sort_keys=True)+'\n'
 if p.exists():assert p.read_text()==raw,p
 else:p.write_text(raw)
 return pin(p)
s=read(D/'execution-scope-v1.json');old=read(s['operative_binding_view']['path']);proposal=read(D/'continuity-opening/discussion-integration-proposal-v1.json')
newpairs=[tuple(p) for t in proposal['tests']for p in t['proposed_new_binding_pairs']]
assert len(newpairs)==len(set(newpairs))==37
assert not set(newpairs)&set(map(tuple,old['all_historical_pairs']))
v=dict(old,parent=pin(s['operative_binding_view']['path']),root_adjudicated=True,adjudicated_by='root',current_campaign=403,accepted_discussion=pin(D/'continuity-opening/discussion-integration-proposal-v1.json'))
v['all_historical_pairs']=sorted(old['all_historical_pairs']+[list(p)for p in newpairs]);v['operative_pairs']=sorted(old['operative_pairs']+[list(p)for p in newpairs]);v['pending_record_ids']=sorted(set(old['pending_record_ids'])|{f for c,f in newpairs})
assert len(v['operative_pairs'])==2293 and len(v['completed_local_pairs'])==128
op=write(R/'operative-opening-view-v1.json',v)
rows=[]
for q in s['questions']:
 c=q['commitment_id'];contexts=[]
 for i,t in enumerate(proposal['tests']):
  if c not in t['parent_ids']:continue
  contexts.append(dict(facet_id=t['id'],explicit_prospective_request=t['question'],current_remaining_operand=t['missing_registered_producer'],bounded_completion_predicate=t['bounded_completion_predicate'],next_exact_test=t['next_exact_test'],hostile_controls=t['hostile_controls'],reopening_inputs=t['reopening_inputs'],request_origin=t['source_question'],actual_current_receipt=dict(manifest=pin(D/'continuity-opening/discussion-integration-proposal-v1.json'),json_pointer='/tests/'+str(i),full_record_preserved=True),interpretation_notes=['Accepted discussion binding added at403; no execution or closure is inferred by this context projection.'],full_raw_facet_preserved=True,automatic_promotions=0))
 rows.append(dict(commitment_id=c,additions=dict(root_theory403_discussion_contexts=contexts)))
assert sum(len(r['additions']['root_theory403_discussion_contexts'])for r in rows)==37
add=write(R/'discussion-context-addenda-v1.json',dict(schema='AppendOnlyQuestionAddenda-v1',campaign=403,original_complete_scope=s['inherited_complete_scope'],prior_addenda=s['question_addenda'],root_adjudicated=True,automatic_promotions=0,rows=rows))
s['question_addenda'].append(add);s['operative_binding_view']=op;s['operative_view']=op
s['historical_theory403_opening_v1']=pin(D/'execution-scope-v1.json');s['scope_id']='theory403-complete-execution-v2'
s['opening_evidence']=dict(root_adjudicated=True,authorized_campaigns=[403],requested_campaign_count=1,goal=pin(R/'active-goal-receipt-v1.json'),baseline_observation=pin(R/'baseline-observation-v1.json'),blind_adjudication=pin(R/'blind-adjudication-v1.json'),blind_seal=pin(D/'blind/freeze-manifest-v1.json'),routing=pin(R/'routing-adjudication-v1.json'),prospective_effort_budget=pin(R/'prospective-effort-budget-v1.json'),mathematical_scope=s['mathematical_scope'],assignments=pin(R/'execution-test-portfolio-v1.json'),automatic_promotions=0)
s['current_context_projection']=dict(schema='HistoricalContextsWithAppendOnlyDiscussion-v1',historical_field='current_facet_receiver_interpretations',append_only_fields=['root_theory403_discussion_contexts'],historical_contexts=5307,additional_contexts=37,total_contexts=5344,pending_contexts=5162,completed_contexts=182,never_overwrite_historical_field=True)
s['counts'].update(contexts=5344,pending_contexts=5162,completed_contexts=182)
sp=write(D/'execution-scope-v2.json',s)
qualification=write(R/'opening-qualification-v1.json',dict(schema='Theory403RootOpeningQualification-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_scope=pin(D/'execution-scope-v1.json'),current_scope=sp,current_operative_view=op,discussion_context_addendum=add,reason='V1 had correctly accepted403discussioncounts/tests/event3144 but retained402 operative/opening aliases. This explicit current union repairs those pointers while retaining old bytes and historical fields.',no_new_registration_event=True,existing_registration_event=3144,old_pairs_preserved=True,completed_pairs_unchanged=True,accepted_discussion_pairs=37,original_questions_unchanged=True))
p=Path('research-frontier-current.json');cur=read(p)
cur['theory403_current_execution_scope']=sp;cur['theory403_opening_qualification']=qualification
for k in ['scope','execution_scope','current_scope']:
 if isinstance(cur.get(k),dict)and cur[k].get('path')=='campaign-code/theory403/execution-scope-v1.json':cur[k]=sp
p.write_text(json.dumps(cur,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(current_scope=sp,operative=2293,facets=561,contexts=5344,pending_contexts=5162)))
