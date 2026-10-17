"""Bounded structural review of the staged429 closure; no install/replay."""
from pathlib import Path
from hashlib import sha256
import json

ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
def load(path):return json.loads((ROOT/path).read_bytes())
def pin(path):
    b=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def checked(p):
    assert pin(p['path'])==p,p['path']
    return load(p['path'])

stage_path='campaign-code/theory429/publication-engineering/closure-stage-v1.json'
m=load(stage_path);a=checked(m['root_admission']);assert a['root_adjudicated']is True
assert m['implementation']==a['implementation']==pin('campaign-code/theory429/publication-engineering/close_segmented_v1.py')
outputs={}
for row in m['outputs']:
    assert pin(row['staged']['path'])==row['staged']
    b=(ROOT/row['staged']['path']).read_bytes()
    assert dict(path=row['destination'],bytes=len(b),sha256=sha256(b).hexdigest())==row['expected']
    assert row['destination']not in outputs
    outputs[row['destination']]=(row,b)
assert 'discovery-frontier/commitments.jsonl'not in outputs
assert all('legacy'not in d for d in outputs)
successor=json.loads(outputs['planning/after-theory429/scope-v1.json'][1])
assert successor['campaign']=='Theory430'and successor['campaign_index']==3
assert successor['completed_campaigns']==successor['completed_campaigns_in_batch']==[428,429]
assert successor['remaining_authorized_campaigns']==[430,431,432,433]
assert successor['authorized_campaigns']==[428,429,430,431,432,433]
for key in ['goal_complete','goal_scope_achieved','campaign_scope_achieved','successor_opened','campaign_opened']:
    assert successor[key]is False,key
assert successor['enclosing_goal_still_active']is True
assert successor['current_search_configuration']==a['new_configuration']==pin('theory429-search-current-v2.json')
assert successor['current_manual']==a['new_manual']==pin('theory429-search-manual-v2.md')
assert successor['successor_campaign']==430
completed=checked(successor['completed_scoped_operand_metadata'])
opening=checked(a['opening_scope']);old=checked(opening['completed_scoped_operand_metadata'])
assert len(old['rows'])==110 and len(completed['rows'])==145 and completed['rows'][:110]==old['rows']
assert successor['counts']['completed_scoped_questions']==2 and successor['counts']['active_pending_questions']==1434
assert successor['counts']['historical_question_total']==1436 and successor['counts']['discovery_consumer_pairs']==8575
assert successor['counts']['pending_bindings']==2272 and successor['counts']['parents']==63
assert successor['counts']['qualifications']==949
life_pin=pin('campaign-code/theory429/root/discovery-lifecycle-successor-addendum-v1.json')
assert life_pin in successor['mandatory_successor_addenda']
life=checked(life_pin)
assert life['current_active_pending_questions']==1434 and life['original_parent_closures']==0
handoff=checked(successor['complete_current_inputs']['new_discovery_handoff'])
closed=[q for q in handoff['questions']if q['question_closed']]
assert len(closed)==2 and {q['id']for q in closed}==set(life['exact_completed_questions'])
assert sum(len(q['tests'])for q in closed)==5
assert all(q['full_parent_closed']is False and q['successor_research_mode']=='completed-local-operand-and-watched-reopening'for q in closed)
segments=[(r,b)for r,b in outputs.values()if r['ledger_output']and r['destination'].endswith('.jsonl')]
assert len(segments)==1
events=[json.loads(line)for line in segments[0][1].splitlines()]
assert len(events)==64 and events[0]['event']=='change'and all(e['event']=='attempt'for e in events[1:])
assert [e['sequence']for e in events]==list(range(opening['opening_event_count']+1,opening['opening_event_count']+65))
assert all(e['outcome']=='partial'and e['full_parent_closed']is False and e['automatic_promotions']==0 for e in events[1:])
assert len({e['commitment_id']for e in events[1:]})==63
assert set(e['commitment_id']for e in events[1:])==set(opening['carried_commitment_ids'])
assert successor['opening_event_count']==opening['opening_event_count']+64
conservation=json.loads(outputs['campaign-code/theory429/root/continuity-conservation-v1.json'][1])
legacy=conservation['legacy_immutable'];assert legacy['bytes']==99934546 and pin(legacy['path'])==legacy
assert legacy['path']not in outputs
assert conservation['change_events']==1 and conservation['partial_attempts']==63
assert conservation['new_whole_binding_closures']==0 and conservation['all_original_parents_pending']is True
assert load('discovery-frontier/commitments-current-v1.json')['manifest']==m['base_manifest']
assert m['actual_root_evidence_check_still_required']is True and m['clean_push_or_goal_completion_inferred']is False
for p in m['dependencies']:assert pin(p['path'])==p

report=dict(schema='Theory429ClosureStageIndependentReview-v1',status='PASS',stage=pin(stage_path),
 root_closure_admission=m['root_admission'],implementation=m['implementation'],
 current_configuration=a['new_configuration'],current_manual=a['new_manual'],
 successor=m['successor'],legacy_immutable=legacy,staged_outputs=len(outputs),
 findings=dict(successor_campaign=430,batch_index=3,completed=[428,429],remaining=[430,431,432,433],goal_active=True,successor_unopened=True,
 completed_operand_rows=145,exact_completed_operand_prefix=110,scoped_discovery_completions=2,active_discoveries=1434,historical_discoveries=1436,
 retained_discovery_consumers=8575,completed_discovery_consumers=5,lifecycle_projection_addendum_retained=True,
 change_events=1,partial_attempt_events=63,original_parent_closures=0,whole_binding_closures=0,legacy_bytes_unchanged=True),
 canonical_prepare_predicates=m['official_predicates'],automatic_promotions=0,root_adjudicated=False,
 scope='Structural review of exact staging. No canonical install, mathematical replay, authoritative mutation or clean-push inference.',
 remaining='Root installation followed by the actual canonical closure checker, final effort reconciliation, coherent commit and push.',
 incremental_review_effort=dict(active_attention_minute_equivalents=3,uncertainty_fraction=0.35,paper_to_execution_credit=0,prior_review_total=33,current_review_total=36,subprocess_waits_excluded=True))
path=OWN/'closure-stage-review-v1.json';raw=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode()
assert not path.exists()or path.read_bytes()==raw
path.write_bytes(raw)
print(json.dumps(dict(status='PASS',review=pin(str(path.relative_to(ROOT)))),indent=2))
