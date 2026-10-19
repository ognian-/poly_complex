#!/usr/bin/env python3
"""Independently inspect actual frozen435 handoff without repeating historical gate I/O."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
D=ROOT/'campaign-code/theory435/closure-engineering/staged-v1'
def read(path):return json.loads((ROOT/path).read_text())
def pin(path):
 raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def check_pins(v):
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=v.keys():
   p={k:v[k]for k in ['path','bytes','sha256']};target=ROOT/p['path']
   if target.is_file():assert pin(p['path'])==p,p['path']
   else:
    staged=D/'staged-publication'/p['path'];raw=staged.read_bytes();assert len(raw)==p['bytes'] and sha256(raw).hexdigest()==p['sha256']
  else:
   for c in v.values():check_pins(c)
 elif isinstance(v,list):
  for c in v:check_pins(c)
plan=read('campaign-code/theory435/root/closure-plan-v1.json');opening=read(plan['opening_scope']['path'])
manifest=json.loads((D/'staging-manifest.json').read_text());executed=json.loads((D/'executed-detour-scope.json').read_text());succ=json.loads((D/'successor-execution-scope.json').read_text());cons=json.loads((D/'successor-conservation-scope.json').read_text());gate=json.loads((D/'closure-gate-receipt.json').read_text())
for doc in [plan,manifest,executed,succ,cons]:check_pins(doc)
events=[json.loads(line)for line in (D/'events.jsonl').read_text().splitlines()]
assert len(events)==6 and [e['sequence']for e in events]==list(range(6042,6048))
assert [e['event']for e in events]==['register','change']+['attempt']*4
new='paper-detour-octic-orbit-lattice-marking';closed='paper-detour-octic-nonplane-nonvanishing'
assert events[0]['commitment_id']==new and events[0]['completion_test']==plan['new_question']['completion_test']
assert events[1]['changes']==plan['change']['changes']
for e in events[2:]:
 cid=e['commitment_id'];assert e['outcome']==plan['attempts'][cid]['outcome'] and e['result']==plan['attempts'][cid]['result']
 assert e['changes']==dict(lines=[],inputs=[],commitment_ids=[])
 if cid==closed:assert e['outcome']=='closed' and e['residual_commitment_ids']==[new]
 else:assert e['outcome']=='partial'
records=read('atlas-deltas/theory435/reviewed-records-v1.json')['records'];ids={r['id']for r in records}
for e in events[2:]:assert set(e['atlas_disposition']['record_ids'])<=ids
assert set(succ['active_commitment_ids'])==(set(opening['active_commitment_ids'])-{closed})|{new}
assert succ['deferred_commitment_ids']==opening['deferred_commitment_ids'] and len(succ['deferred_commitment_ids'])==275
assert set(cons['carried_commitment_ids'])==set(succ['active_commitment_ids'])|set(succ['deferred_commitment_ids'])
assert len(cons['carried_commitment_ids'])==278 and cons['opening_event_count']==succ['opening_event_count']==6047
for key in ['authorized_detour','inherited_complete_scope','return_condition']:assert succ[key]==opening[key]
assert succ['inherited_deferred_watch_changes']==executed['closure']['deferred_watch_changes']
assert len(succ['inherited_deferred_watch_changes'])==243 and all(c in succ['deferred_commitment_ids']for c in succ['inherited_deferred_watch_changes'])
assert all(v==[6043]for v in succ['inherited_deferred_watch_changes'].values())
assert executed['closure']['deferred_execution_credit']==0 and succ['full_frontier_execution_claimed'] is False
assert succ['continuation_gate_required'] is True and succ['user_acceptance_recorded'] is False and succ['detour_status']=='continuing'
assert gate['status']=='PASS' and gate['active_attempted']==4 and gate['deferred_without_execution_credit']==275 and gate['complete_frontier_conserved'] is True
assert gate['full_frontier_executed'] is False and gate['user_paper_acceptance'] is False
r=dict(schema='Theory435IndependentActualClosureReview-v1',status='PASS-SCOPED-CONSERVATION-AND-HANDOFF',advisory_only=True,reviewed=[pin(p)for p in ['campaign-code/theory435/root/closure-plan-v1.json','campaign-code/theory435/closure-engineering/staged-v1/staging-manifest.json','campaign-code/theory435/closure-engineering/staged-v1/events.jsonl','campaign-code/theory435/closure-engineering/staged-v1/executed-detour-scope.json','campaign-code/theory435/closure-engineering/staged-v1/successor-execution-scope.json','campaign-code/theory435/closure-engineering/staged-v1/successor-conservation-scope.json','campaign-code/theory435/closure-engineering/staged-v1/closure-gate-receipt.json']],six_event_suffix_verified=True,actual_attempts=4,one_exact_target_closed=closed,unfinished_active=3,deferred_preserved=275,pending_conserved=278,watched_deferred_changes_preserved=243,historical_gate_replayed_by_this_review=False,historical_positive_gate='Root staging ran the full canonical projection and Theory435 gate; exact receipt and builder are pinned.',public_service_failure_separate='An inherited AGENTS root-marker pin currently blocks435v1 public services. This review approves mathematical continuity only; runtime repair and public retesting remain required before campaign closure.',user_paper_acceptance=False,automatic_promotions=0)
(HERE/'actual-closure-review-v1.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(dict(status=r['status'],pending=278,deferred=275,watched_changes=243)))
