"""Check addressing/conservation only; neither attempts nor math promotion."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json, sys
from read_inventory_v1 import Adapter, BUNDLE, EXPECTED_COUNTS
from read_successor_inventory_draft_v1 import LANES, canonical
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
import research_commitments as rc

a=Adapter();inv=a.inventory;reader=a.reader
scope=reader.load(a.documents['opening_scope'])
base=reader.load(a.documents['predecessor_scope'])
assert scope['questions']==base['questions']
raw=(ROOT/rc.EVENTS).read_bytes(); events=[json.loads(x) for x in raw.splitlines()]
assert scope['opening_event_count']==1540
rc.validate_scope(events,scope,raw)
assert all(inv['counts'][k]==v for k,v in EXPECTED_COUNTS.items())
view=reader.load(scope['operative_binding_view'])
operative={tuple(p) for p in view['operative_pairs']}; completed={tuple(p) for p in view['completed_local_pairs']}
assert not operative&completed and len(operative)==2298 and len(completed)==86
assert operative|completed==set(a.entries)
for pair,entry in a.entries.items():
 original,chain=reader.original_operative(entry,a.documents)
 assert (original['commitment_id'],original['facet_id'])==pair
 assert entry['operative_assignment_required']==(pair in operative)
 assert entry['completed_local_input_only']==(pair in completed)
 for i in entry['context_indices']:
  r=a.contexts[i];c=reader.resolve(r,a.documents)
  assert r['commitment_id']==pair[0] and r['facet_id']==c['facet_id']==pair[1]
owned=[];sources=[];parents=[];lane_counts={}
for lane in LANES:
 assignment=a.assignment(lane)
 owned.extend(assignment['owned_incidence_indices'])
 sources.extend(assignment['owned_source_action_indices'])
 parents.extend(assignment['primary_parent_ids'])
 lane_counts[lane]=a.counts(lane)
assert len(set(owned))==len(owned)==2298
assert {tuple((inv['incidences'][i]['commitment_id'],inv['incidences'][i]['facet_id'])) for i in owned}==operative
assert sorted(sources)==list(range(46)) and len(set(parents))==len(parents)==63
for action in a.actions:
 assert reader.resolve(action['full_action_ref'],a.documents)==action['literal_action']
supplements=[]
for ref in scope['accepted_discussion_supplements_for_theory378']:
 supplement=reader.load(ref)
 assert set(supplement['cross_line_parent_ids'])<=set(parents)
 assert all((r['commitment_id'],r['facet_id']) in operative for r in supplement['existing_bindings'])
 supplements.append(ref)
budget=scope['paper_to_execution_allocation']
assert len(budget['units'])==budget['planned_primary_substantive_units']==12
assert Counter(u['lane'] for u in budget['units'])==Counter({x:4 for x in LANES})
assert Counter(u['lane'] for u in budget['units'] if u['paper_to_execution'])==Counter({x:2 for x in LANES})
assert sum(u['paper_to_execution'] for u in budget['units'])==budget['minimum_paper_to_execution_units']==6
assert budget['planned_substantive_units']==16
verified=reader.verify_loaded_documents()
result={'schema':'Theory378OpeningContinuityEngineeringCheck-v1','status':'PASS','scope':a.documents['opening_scope'],'bundle':BUNDLE,'opening_event_count':1540,'opening_prefix':scope['opening_prefix'],'inherited_question_records_equal':True,'counts':a.counts(),'lane_counts':lane_counts,'all2384_original_bindings_and5307_contexts_resolved':True,'primary_ownership_partition_and46_source_actions_preserved':True,'supplements':supplements,'protected_allocation':{'planned_units':16,'paper_units':6,'fraction':'3/8','actual_reconciliation_required':True},'verified_loaded_documents':verified,'source_mirror_reads':0,'new_attempts':0,'new_mathematical_results':0,'automatic_promotions':0,'root_adoption_required':True}
p=Path(__file__).with_name('structural-checks-v1.json')
p.write_bytes(canonical(result)+b'\n')
print(json.dumps({'status':'PASS','path':str(p.relative_to(ROOT)),'lane_counts':lane_counts},sort_keys=True))
