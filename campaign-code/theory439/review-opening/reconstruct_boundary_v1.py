#!/usr/bin/env python3
"""Independent Theory438 boundary reconstruction; evidence consistency only."""
from pathlib import Path
import json, hashlib, collections
R=Path(__file__).resolve().parents[3]
H=Path(__file__).resolve().parent

def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def load(p):return json.loads((R/p).read_text())
manifest_path='discovery-frontier/commitment-segments/manifest-v000026.json'
m=load(manifest_path)
status={}; registrations={}; sequence=0; whole=hashlib.sha256(); types=collections.Counter(); actual_bytes=0
for seg in m['segments']:
 raw=(R/seg['path']).read_bytes(); assert len(raw)==seg['bytes'] and hashlib.sha256(raw).hexdigest()==seg['sha256']
 assert len(raw)<100000000
 whole.update(raw);actual_bytes+=len(raw)
 for ln in raw.splitlines():
  e=json.loads(ln);sequence+=1;assert e['sequence']==sequence
  typ=e['event'];types[typ]+=1
  if typ=='register':
   cid=e['commitment_id'];assert cid not in status;status[cid]=e['status'];registrations[cid]=e
  elif typ=='attempt':
   cid=e['commitment_id'];assert status[cid]!='closed'
   if e['outcome']=='closed':
    assert e['adjudicated_by']=='root'
    assert e['completion_test_addressed']==registrations[cid]['completion_test']
   status[cid]='closed' if e['outcome']=='closed' else 'partial'
  elif typ=='reopen':status[e['commitment_id']]='pending'
  else:assert typ=='change'
assert m['logical']==dict(bytes=actual_bytes,events=sequence,sha256=whole.hexdigest())
prior_path='campaign-code/theory438/continuity/staged-v2/successor-execution-scope.json'
p=load(prior_path); c=load(p['conservation_scope']['path']); f=load('campaign-code/theory438/root/facet-handoff-v2.json');backlog=load('theory438-discovery-backlog-v1.json')
active=set(p['active_commitment_ids']);deferred=set(p['deferred_commitment_ids']);pending={k for k,v in status.items() if v!='closed'}
assert len(status)==492 and sequence==6065 and len(pending)==278
assert len(active)==3 and len(deferred)==275 and not active&deferred and active|deferred==pending
assert set(c['carried_commitment_ids'])==pending==set(c['must_attempt_commitment_ids'])
assert set(f['facets'])==active and sum(len(v) for v in f['facets'].values())==19
assert set(p['inherited_deferred_watch_changes'])==deferred
assert all(p['inherited_deferred_watch_changes'][cid]==backlog['original_watch_handoff'][cid]+[6061] for cid in deferred)
assert set(backlog['original_deferred_ids'])==deferred
assert p['activated_from_deferred_watch_changes']==backlog['activated_operational_watch']
assert status['search-native-policy-migration-437']=='closed'
assert set(p['activated_from_deferred_watch_changes'])=={'search-native-policy-migration-437'}
assert p['user_acceptance_recorded'] is False and p['full_frontier_execution_claimed'] is False
for cid in active:
 assert status[cid]!='closed'
 assert registrations[cid]['completion_test']
result=dict(schema='Theory439IndependentBoundary-v1',status='PASS',events=sequence,commitments=len(status),closed=len(status)-len(pending),pending=len(pending),active=len(active),deferred=len(deferred),facets=sum(len(v) for v in f['facets'].values()),event_kinds=dict(types),manifest=pin(manifest_path),prior_execution_scope=pin(prior_path),facets_pin=pin('campaign-code/theory438/root/facet-handoff-v2.json'),original_watches_preserved=275,activated_closed_watch_preserved=p['activated_from_deferred_watch_changes'],all_active_completion_tests_retained=True,mathematics_replayed=False,campaign_executed=False,authority='independent reconstruction of evidence boundary only',automatic_promotions=0)
(H/'independent-boundary-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(result,indent=2,sort_keys=True))
