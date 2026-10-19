"""Read-only independent audit of the staged Theory439 append and final handoff."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];P=Path(__file__).resolve().parent
S=R/'campaign-code/theory439/continuity/staged-v1';O=S/'staged-publication'
cache={}
def raw(path):
 path=str(path)
 if path not in cache:
  p=O/path if (O/path).is_file() else R/path
  cache[path]=p.read_bytes()
 return cache[path]
def read(p):return json.loads(raw(p))
def pin(p):
 b=raw(p);return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def pins(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=pin(x['path']);assert all(p[k]==x[k] for k in p),x['path']
  for v in x.values():pins(v)
 elif isinstance(x,list):
  for v in x:pins(v)
stage=read('campaign-code/theory439/continuity/staged-v1/staging-manifest.json');pins(stage)
old=read('discovery-frontier/commitment-segments/manifest-v000026.json')
new=read(stage['proposed_manifest']['path'])
assert new['parent_manifest']==stage['baseline_manifest']
assert new['segments'][:-1]==old['segments'] and len(new['segments'])==len(old['segments'])+1
tail=[json.loads(line) for line in raw('campaign-code/theory439/continuity/staged-v1/events.jsonl').splitlines()]
assert raw(new['segments'][-1]['path'])==raw('campaign-code/theory439/continuity/staged-v1/events.jsonl')
assert [e['sequence'] for e in tail]==[6066,6067,6068,6069]
assert [e['event'] for e in tail]==['change','attempt','attempt','attempt']
h=sha256();size=0;seq=0;registered={};state={}
for seg in new['segments']:
 b=raw(seg['path']);assert len(b)==seg['bytes'] and sha256(b).hexdigest()==seg['sha256'];h.update(b);size+=len(b)
 for line in b.splitlines():
  e=json.loads(line);seq+=1;assert e['sequence']==seq
  if e['event']=='register':registered[e['commitment_id']]=e;state[e['commitment_id']]=e['status']
  elif e['event']=='attempt':state[e['commitment_id']]='closed' if e['outcome']=='closed' else 'partial'
  elif e['event']=='reopen':state[e['commitment_id']]='pending'
  else:assert e['event']=='change'
assert new['logical']==dict(bytes=size,events=seq,sha256=h.hexdigest()) and seq==6069
assert len(state)==492 and sum(v=='closed' for v in state.values())==214
opening=read('campaign-code/theory439/continuity/execution-scope-v1.json')
successor=read(stage['successor_execution_scope']['path']);conservation=read(stage['successor_conservation_scope']['path'])
executed=read(stage['executed_scope']['path']);backlog=read('campaign-code/theory439/continuity/discovery-backlog-v1.json')
summary=read('campaign-code/theory439/continuity/successor-coverage-summary-v1.json');facets=read('campaign-code/theory439/root/facet-handoff-v1.json')
plan=read(stage['root_plan']['path']);assert plan['adjudicated_by']=='root' and plan['approved'] is True
for x in (successor,conservation,executed,backlog,summary,plan):pins(x)
active=set(opening['active_commitment_ids']);deferred=set(opening['deferred_commitment_ids']);pending={k for k,v in state.items() if v!='closed'}
assert set(successor['active_commitment_ids'])==active and set(successor['deferred_commitment_ids'])==deferred
assert pending==active|deferred==set(conservation['carried_commitment_ids'])==set(conservation['must_attempt_commitment_ids'])
assert len(active)==3 and len(deferred)==275 and len(pending)==278
assert set(e['commitment_id'] for e in tail[1:])==active
for e in tail[1:]:
 cid=e['commitment_id'];a=plan['attempts'][cid]
 assert e['outcome']=='partial' and e['adjudicated_by']=='root' and e['question_addressed']==registered[cid]['question']
 assert e['result']==a['result'] and e['next_action']==a['next_action'] and e['revisit_triggers']==a['revisit_triggers']
 assert e['atlas_disposition']['full_parent_closed'] is False
 assert all(not v for v in e['changes'].values())
changes=tail[0]['changes'];affected=set()
for cid in deferred:
 q=registered[cid]
 if (set(q['watch_lines'])&set(changes['lines']) or ('all-lines' in q['watch_lines'] and (changes['lines'] or changes['inputs'])) or set(q['watch_inputs'])&set(changes['inputs']) or set(q['dependencies'])&set(changes['commitment_ids']) or cid in changes['commitment_ids']):affected.add(cid)
assert affected==deferred
expected={cid:opening['inherited_deferred_watch_changes'][cid]+[6066] for cid in deferred}
assert successor['inherited_deferred_watch_changes']==executed['closure']['deferred_watch_changes']==backlog['current_deferred_watch_handoff']==expected
assert executed['closure']['new_deferred_watch_changes']==backlog['new_deferred_watch_changes']=={cid:[6066] for cid in deferred}
assert successor['activated_from_deferred_watch_changes']==opening['activated_from_deferred_watch_changes']==backlog['activated_operational_watch']=={'search-native-policy-migration-437':[6055]}
assert set(backlog['original_deferred_ids'])==deferred
for cid,oldw in backlog['original_watch_handoff'].items():assert expected[cid][:len(oldw)]==oldw
for key in ('inherited_complete_scope','authorized_detour','return_condition'):assert successor[key]==opening[key]
assert backlog['inherited_full_return_scope']==opening['inherited_complete_scope'] and backlog['return_condition']==opening['return_condition']
assert successor['continuation_gate_required'] is True and successor['closure'] is None
assert successor['full_frontier_execution_claimed'] is False and successor['user_acceptance_recorded'] is False
assert backlog['full_frontier_execution_claimed'] is False and backlog['user_acceptance'] is False
assert type(backlog['deferred_execution_credit']) is int and backlog['deferred_execution_credit']==0
assert type(executed['closure']['deferred_execution_credit']) is int and executed['closure']['deferred_execution_credit']==0
assert backlog['new_parent_closures']==0 and backlog['new_registrations']==0
assert len(backlog['active'])==3
for a in backlog['active']:
 assert a['status']=='partial' and a['facets']==facets['facets'][a['commitment_id']]
assert sum(len(a['facets']) for a in backlog['active'])==19
assert summary['proposed_events']==6069 and summary['new_closures']==0 and summary['conserved_watch_sets']==275
receipt={'schema':'Theory439IndependentStagedClosureReview-v1','status':'PASS','automatic_promotions':0,'root_installation_permitted_within_authorized_campaign':True,
 'installation_performed_by_reviewer':False,'canonical_ledger_reconstructed_without_campaign_gate':True,
 'events':6069,'commitments':492,'closed':214,'pending':278,'active':3,'deferred':275,'facets':19,
 'new_change_sequence':6066,'new_partial_attempts':[6067,6068,6069],'new_registrations':0,'new_parent_closures':0,
 'all275_inherited_watch_sets_append_exactly6066':True,'activated6055_watch_preserved':True,
 'post_closure_backlog_equals_staged_successor':True,'original_return_conditions_preserved':True,
 'deferred_execution_credit':0,'user_acceptance_recorded':False,'successor_opening_authorized_by_this_review':False,
 'synthesis_mathematical_overclaims_found':False,'synthesis_review_scope':'Written mathematical synthesis compared with root-admitted proofs and independent lane reviews; final configured-public execution remains separately reviewed by runtime lane.',
 'final_configuration_v2_receipt_still_required':True,
 'input_pins':[pin(p) for p in ('campaign-code/theory439/continuity/staged-v1/staging-manifest.json','campaign-code/theory439/root/closure-plan-v1.json','campaign-code/theory439/continuity/discovery-backlog-v1.json','campaign-code/theory439/continuity/successor-coverage-summary-v1.json','campaign-code/theory439/root/facet-handoff-v1.json','campaign-code/theory439/root/receiver-qualifications-v3.json','theory439-synthesis-v1.md')]}
(P/'closure-review-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ('status','events','pending','facets','all275_inherited_watch_sets_append_exactly6066')}))
