"""Independent semantic continuity reconstruction, without importing a campaign gate."""
from pathlib import Path
from hashlib import sha256
import json,argparse,copy
R=Path(__file__).resolve().parents[3];P=Path(__file__).resolve().parent
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def verify_pins(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=pin(x['path']);assert all(p[k]==x[k] for k in p),x['path']
  for v in x.values():verify_pins(v)
 elif isinstance(x,list):
  for v in x:verify_pins(v)
def reconstruct():
 m=read('discovery-frontier/commitment-segments/manifest-v000026.json');reg={};state={};n=0;h=sha256();size=0
 for ref in m['segments']:
  b=(R/ref['path']).read_bytes();assert len(b)==ref['bytes'] and sha256(b).hexdigest()==ref['sha256'];h.update(b);size+=len(b)
  for line in b.splitlines():
   e=json.loads(line);n+=1;assert e['sequence']==n
   if e['event']=='register':assert e['commitment_id'] not in reg;reg[e['commitment_id']]=e;state[e['commitment_id']]=e['status']
   elif e['event']=='attempt':state[e['commitment_id']]='closed' if e['outcome']=='closed' else 'partial'
   elif e['event']=='reopen':state[e['commitment_id']]='pending'
   else:assert e['event']=='change'
 assert m['logical']==dict(events=n,bytes=size,sha256=h.hexdigest()) and n==6065
 return reg,state
def validate(plan,opening,facets,successor,prior,registrations,status):
 active=set(opening['active_commitment_ids']);deferred=set(opening['deferred_commitment_ids'])
 assert len(active)==3 and len(deferred)==275 and not active&deferred
 pending={k for k,v in status.items() if v!='closed'};assert active|deferred==pending and len(status)==492
 assert set(plan['attempts'])==active and plan['new_questions']==[]
 assert type(plan['automatic_promotions']) is int and plan['automatic_promotions']==0
 assert set(facets['facets'])==active and facets['full_parent_closed'] is False
 old=read('campaign-code/theory438/root/facet-handoff-v2.json')
 assert sum(len(v) for v in facets['facets'].values())==19
 for cid in active:
  before=old['facets'][cid];after=facets['facets'][cid]
  assert [f['facet'] for f in before]==[f['facet'] for f in after]
  for f in after:
   assert f['substantive_pass'] is True and f['parent_closed'] is False and f['status'] in ('partial','proved-scoped')
   assert all(type(f[k]) is str and f[k].strip() for k in ('result','residual','next_test','guard'))
   assert f['evidence']
  att=plan['attempts'][cid]; assert att['outcome']=='partial' and att['atlas_disposition']['full_parent_closed'] is False
  assert att['original_completion_test_reference']==registrations[cid]['completion_test']
  assert att['revisit_triggers']==[f['next_test'] for f in after]
  succ=next(x for x in successor['active'] if x['commitment_id']==cid)
  assert succ['facets']==after and succ['original_completion_test']==registrations[cid]['completion_test']
 assert set(successor['deferred_commitment_ids'])==deferred
 assert successor['inherited_deferred_watch_changes']==opening['inherited_deferred_watch_changes']==prior['inherited_deferred_watch_changes']
 assert successor['activated_operational_watch']==opening['activated_from_deferred_watch_changes']==prior['activated_from_deferred_watch_changes']
 assert set(successor['inherited_deferred_watch_changes'])==deferred
 assert successor['paper_acceptance'] is False and successor['full_frontier_execution_claimed'] is False
 assert type(successor['deferred_execution_credit']) is int and successor['deferred_execution_credit']==0
 assert successor['return_condition']==opening['return_condition']==prior['return_condition']
 assert successor['inherited_full_return_scope']==opening['inherited_complete_scope']==prior['inherited_complete_scope']
 effort=plan['paper_to_execution'];assert all(type(effort[k]) is int for k in ('actual_units','implementation_units'))
 assert effort['actual_units']==43 and effort['implementation_units']==16 and 4*effort['implementation_units']>=effort['actual_units']
 changes=plan['change']['changes'];affected=[]
 for cid in deferred:
  item=registrations[cid]
  if (set(item['watch_lines'])&set(changes['lines']) or ('all-lines' in item['watch_lines'] and (changes['lines'] or changes['inputs'])) or set(item['watch_inputs'])&set(changes['inputs']) or set(item['dependencies'])&set(changes['commitment_ids']) or cid in changes['commitment_ids']):affected.append(cid)
 return sorted(affected)
def main():
 a=argparse.ArgumentParser();a.add_argument('--plan',default='campaign-code/theory439/continuity/closure-plan-candidate-v1.json');a.add_argument('--output',default='continuity-candidate-review-v1.json');args=a.parse_args()
 reg,state=reconstruct();plan=read(args.plan);opening=read('campaign-code/theory439/continuity/execution-scope-v1.json');facets=read('campaign-code/theory439/root/facet-handoff-v1.json');succ=read('campaign-code/theory439/continuity/successor-mathematical-scope-v1.json');prior=read('campaign-code/theory438/continuity/staged-v2/successor-execution-scope.json')
 for x in (plan,facets,succ):verify_pins(x)
 affected=validate(plan,opening,facets,succ,prior,reg,state)
 # Independent semantic negative controls, not calls into the author gate.
 hostile=[]
 for name in ('drop-facet','close-parent','drop-watch','credit-deferred','underfund-paper'):
  p,f,s=copy.deepcopy(plan),copy.deepcopy(facets),copy.deepcopy(succ)
  if name=='drop-facet':f['facets'][next(iter(f['facets']))].pop()
  elif name=='close-parent':p['attempts'][next(iter(p['attempts']))]['outcome']='closed'
  elif name=='drop-watch':s['inherited_deferred_watch_changes'].pop(next(iter(s['inherited_deferred_watch_changes'])))
  elif name=='credit-deferred':s['deferred_execution_credit']=True
  elif name=='underfund-paper':p['paper_to_execution']['implementation_units']=10
  try:validate(p,opening,f,s,prior,reg,state)
  except AssertionError:hostile.append(name)
  else:raise AssertionError('Hostile accepted: '+name)
 trajectory=read('campaign-code/theory439/continuity/trajectory-evaluation-v2.json')
 assert trajectory['training_run'] is False and trajectory['effective_sample_size_for_learned_evaluation']==0 and trajectory['native_additions']==0
 result={'schema':'Theory439IndependentContinuityReview-v1','status':'PASS-CANDIDATE-SEMANTICS-NOT-FINAL-INSTALLATION','automatic_promotions':0,
 'opening_events':6065,'commitments':492,'closed':214,'pending':278,'active':3,'deferred':275,'facets':19,
 'new_registration_count':0,'new_parent_closures':0,'proposed_change_count':1,'proposed_partial_attempts':3,'predicted_new_events':6069,
 'inherited_watch_sets_preserved':275,'new_change_affects_deferred_count':len(affected),'new_change_affects_deferred_ids':affected,
 'activated_operational_watch_preserved':succ['activated_operational_watch'],'all_active_original_completion_tests_preserved':True,
 'source_effort_numerator':16,'source_effort_denominator':43,'training_or_holdout_credit':0,
 'hostile_controls_rejected':hostile,'post_closure_backlog_and_staged_watch_merge_review_pending':True,
 'input_pins':[pin(p) for p in (args.plan,'campaign-code/theory439/root/facet-handoff-v1.json','campaign-code/theory439/continuity/successor-mathematical-scope-v1.json','campaign-code/theory439/continuity/trajectory-evaluation-v2.json','discovery-frontier/commitment-segments/manifest-v000026.json')]}
 (P/args.output).write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k] for k in ('status','facets','new_change_affects_deferred_count','predicted_new_events')}))
if __name__=='__main__':main()
