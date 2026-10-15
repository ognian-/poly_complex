#!/usr/bin/env python3
"""Append exact watched-consumer routing to the sealed opening inventory."""
from pathlib import Path
import collections
import gzip
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent

def read(p):
    b=(ROOT/p).read_bytes()
    return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)

def pin(p):
    b=(ROOT/p).read_bytes()
    return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def write(n,d):
    p=OUT/n
    assert not p.exists(), 'Append-only output already exists: '+n
    p.write_text(json.dumps(d,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
    return pin(p.relative_to(ROOT))

B='campaign-code/theory414/review-continuity/complete-binding-supplement-v3.json.gz'
H='campaign-code/theory414/review-continuity/historical-analytic-current-peer-handoff-v1.json'
V='campaign-code/theory414/root/operative-successor-view-v1.json'
pending=set(map(tuple,read(V)['operative_pairs']))
data=read(B)
rows=[]
roles=collections.Counter()
owners=collections.Counter()
for i,r in enumerate(data['rows']):
    pair=(r['commitment_id'],r['facet_id'])
    if pair not in pending:continue
    owners[r['lane']]+=1
    if not r['current_watched_producer_passes']:continue
    for w in r['current_watched_producer_passes']:roles[w['role']]+=1
    rows.append({'commitment_id':pair[0],'facet_id':pair[1],
      'predecessor_operative_array_index':i,'historical_array_index':r['current_array_index'],
      'historical_execution_owner':r['lane'],
      'full_original_watched_passes':r['current_watched_producer_passes'],
      'all_parent_level_current_producers':r['all_parent_level_new_producers'],
      'current_crosslane_join':r['current_crosslane_join'],
      'all_context_indices':r['all_context_indices']})
assert sum(owners.values())==2275
historical=read(H)['rows']
assert len(historical)==31
assert all((r['commitment_id'],r['facet_id'])in pending for r in historical)
w=write('watched-consumer-inventory-v1.json',{
  'schema':'Theory415AdvisoryWatchedConsumerInventory-v1','automatic_promotions':0,
  'root_adoption_required':True,'source':pin(B),'historical_owner_current_peer':pin(H),
  'all_original_watched_passes_retained':True,'historical_owner_is_not_exclusive_current_producer':True,
  'pending_literal_owner_counts':dict(owners),'watched_binding_count':len(rows),
  'watched_pass_occurrences_by_role':dict(roles),'historical_owner_current_peer_rows':31,
  'rows':rows,'execution_credit':0,
  'qualification':'Frozen predecessor array indices are provenance only. Resolve every415 binding by exact(commitment_id,facet_id); retain all31 historical-analytic/current-peer joins and all watched occurrences. A current producer does not silently change an old literal receiver or close its broader parent.'})
a=read('campaign-code/theory415/opening-continuity/advisory-packet-v1.json')
a.update(schema='Theory415OpeningContinuityInventory-v2',previous_advisory=pin('campaign-code/theory415/opening-continuity/advisory-packet-v1.json'),watched_consumer_inventory=w)
a['counts'].update(watched_pending_bindings=len(rows),watched_pass_occurrences=sum(roles.values()),historical_owner_current_peer_rows=31)
advisory=write('advisory-packet-v2.json',a)
files=[pin(p.relative_to(ROOT))for p in sorted(OUT.iterdir())if p.is_file() and p.name!='seal-v2.json']
seal=write('seal-v2.json',{'schema':'Theory415AdvisoryInventorySeal-v2','automatic_promotions':0,'root_adoption_required':True,'files':files})
print(json.dumps({'advisory':advisory,'seal':seal,'watched_binding_count':len(rows),'watched_pass_occurrences_by_role':dict(roles),'pending_literal_owner_counts':dict(owners)},indent=2))
