"""Root-only append of adjudicated full-scope attempts and complete successor."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def canon(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def freeze(p,x):
 b=canon(x);f=R/p;f.parent.mkdir(parents=True,exist_ok=True);assert len(b)<100_000_000,p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
sp='campaign-code/theory371/execution-scope-v1.json';scope=read(sp);inv=read('campaign-code/theory371/root/operative-inventory-v1.json')
records=read('atlas-deltas/theory371/reviewed-records-v1.json')['records'];admission=pin('campaign-code/theory371/root/scoped-math-admission-v1.json')
reviews=read('campaign-code/theory371/root/reviewed-mathematics-freeze-v1.json');assert reviews['root_adjudicated'] is True
passes=[];sourcepasses=[]
for lane in ['analytic','geometry','integral-history']:
 p=f'campaign-code/theory371/{lane}/receiver-passes-v1.json';rows=read(p)['rows'];ref=pin(p)
 for i,r in enumerate(rows):
  assert all(k in r for k in ['commitment_id','facet_id','receiver_local_result','next_probe','missing_operand','guards','prior_receiver'])
  passes.append(dict(**r,advisory_origin=dict(**ref,json_pointer=f'/rows/{i}'),root_adjudicated=True,original_target_execution_inferred=False,automatic_promotions=0))
 sourcepasses+=read(f'campaign-code/theory371/{lane}/source-action-passes-v1.json')['rows']
expected={(r['commitment_id'],r['facet_id']) for r in inv['incidences']};actual={(r['commitment_id'],r['facet_id']) for r in passes}
assert expected==actual and len(passes)==1421 and len(sourcepasses)==46
bykey={(r['commitment_id'],r['facet_id']):r for r in inv['incidences']}
for r in passes:
 old=bykey[r['commitment_id'],r['facet_id']]
 assert r['guards']==old['guards'],(r['commitment_id'],r['facet_id'],'literalguards')
 assert r['prior_receiver']==old['prior_receiver'],(r['commitment_id'],r['facet_id'],'literalreceiver')
cp=freeze('campaign-code/theory371/root/complete-receiver-coverage-v1.json',dict(schema='Theory371RootCompleteReceiverCoverage-v1',rows=passes,source_action_passes=sourcepasses,root_mathematics=pin('campaign-code/theory371/root/mathematical-adjudication-v1.md'),reviews=pin('campaign-code/theory371/root/reviewed-mathematics-freeze-v1.json'),original_scope=pin(sp),admission=admission,parents=63,facets=353,bindings=1421,source_actions=46,all_original_parents_pending=True,shared_proofs_not_independent_examples=True,automatic_promotions=0))
ledger=R/'discovery-frontier/commitments-v1.jsonl';raw=ledger.read_bytes();assert len(raw.splitlines())==1091 and sha256(raw).hexdigest()==scope['opening_prefix']['sha256']
byparent={q['commitment_id']:[] for q in scope['questions']}
for i,r in enumerate(passes):byparent[r['commitment_id']].append((i,r))
events=[dict(schema='ResearchCommitmentEvent-v1',sequence=1092,event='change',scope_id=scope['scope_id'],reason='New receiver-local Theory371 constructions and source feedback extend actual Theory370 producers; exact dependencies and bounds remain in coverage.',evidence=[cp,pin('theory371-scoped-math-publication-v1.json')],changes=dict(lines=sorted({l for q in scope['questions'] for l in q['lines']}),inputs=['Theory371-root-reviewed-receiver-mathematics'],commitment_ids=sorted(byparent)),automatic_promotions=0)]
ars=[]
for q in scope['questions']:
 cid=q['commitment_id'];rs=byparent[cid];local=[r for r in records if cid in r['parents']]
 ev=[dict(**cp,json_pointer=f'/rows/{i}') for i,r in rs]
 result=dict(original_question=q['question'],status='partial',current_scoped_record_ids=[r['id'] for r in local if r['record_kind']=='scoped-result'],new_pending_question_ids=[r['id'] for r in local if r['record_kind']=='pending-question'],complete_receiver_passes=len(rs),original_completion_test_not_closed=True)
 nxt=dict(original_next_action_retained=q['next_action'],full_receiver_feedback=ev,qualified_current_producers=[dict(id=r['id'],statement=r['statement'],remaining_operand=r['remaining_operand'],guards=r['guards']) for r in local],continuity_rule='Every unfinished facet/action survives; close local debt only at its stated receiver, retain broader original target and alternate routes.')
 events.append(dict(schema='ResearchCommitmentEvent-v1',sequence=1092+len(events),event='attempt',commitment_id=cid,scope_id=scope['scope_id'],question_addressed=q['question'],outcome='partial',result=result,evidence=ev,next_action=nxt,atlas_disposition=dict(status='published' if local else 'candidate',records=[r['id'] for r in local],full_receiver_coverage=cp),changes=dict(lines=[],inputs=[],commitment_ids=[]),adjudicated_by='root',revisit_triggers=dict(watch_lines=q['watch_lines'],watch_inputs=q['watch_inputs'],additional='Changed producer/guard or actual missing native target operand; see individual prospective probes.'),original_completion_test=q['completion_test'],full_parent_closed=False,automatic_promotions=0))
 ars.append(dict(commitment_id=cid,question=q['question'],completion_test=q['completion_test'],result=result,next_action=nxt,evidence=ev,status='pending',full_original_parent_closed=False))
assert len(events)==64 and events[-1]['sequence']==1155
freeze('campaign-code/theory371/root/ledger-append-proposal-v1.json',dict(original_prefix=pin('discovery-frontier/commitments-v1.jsonl'),events=events));newraw=raw+b''.join(canon(e) for e in events);ledger.write_bytes(newraw)
ap=freeze('theory371-commitment-adjudication-v1.json',dict(schema='Theory371CommitmentAdjudication-v1',adjudicated_by='root',rows=ars,coverage=cp,all63parents_pending=True,automatic_promotions=0))
draft=read('planning/after-theory370/scope-v2.json');draft['historical_operational_metadata_from371']=dict(scope_id=draft['scope_id'],opening_event_count=draft['opening_event_count'],opening_prefix=draft['opening_prefix'],primary_frontier=draft['primary_frontier'],current_manual=draft['current_manual'],current_search_configuration=draft['current_search_configuration'])
draft.update(scope_id='after-theory371-complete-scope-v1',opening_event_count=1155,opening_prefix=dict(bytes=len(newraw),sha256=sha256(newraw).hexdigest()),current_manual=pin('theory371-search-manual-v1.md'),current_search_configuration=pin('theory371-search-current-v1.json'),current_accepted_discovery_backlog=pin('theory371-discovery-backlog-v1.json'),root_finalization_pending=False,complete_successor_freeze_pending=False,successor_opened=False,execution_status='Complete successor frozen; next campaign requires actual clean Theory371 closure',primary_frontier=read('campaign-code/theory371/root/successor-frontier-v1.json')['primary_frontier'])
draft['actual_theory371_complete_receiver_review']=cp;draft['actual_theory371_root_commitment_adjudication']=ap;draft['complete_theory371_record_catalog']=pin('atlas-deltas/theory371/reviewed-records-v1.json')
for q in draft['questions']:
 ar=next(r for r in ars if r['commitment_id']==q['commitment_id']);q['root_theory371_result']=ar['result'];q['root_theory371_next_action']=ar['next_action'];q['actual_theory371_receiver_passes']=ar['evidence']
 for i,r in enumerate(records):
  if q['commitment_id'] not in r['parents']:continue
  ref=dict(manifest=pin('atlas-deltas/theory371/reviewed-records-v1.json'),json_pointer=f'/records/{i}',full_record_preserved=True)
  q['current_facet_receiver_interpretations'].append(dict(facet_id=r['id'],current_remaining_operand=r['remaining_operand'],explicit_prospective_request=r['remaining_operand'],literal_registered_guards=r['guards'],literal_registered_completion_test=r['remaining_operand'],full_root_selected_record_ref=ref,scope_of_completed_local_result=r['statement'],original_parent_question=q['question'],original_parent_completion_test=q['completion_test'],original_facet_or_broader_parent_closed=False,source_or_written_authority_is_not_native_execution=True,native_receiver_inferred=False,prospective_original_constructor_executed=False,root_finalization_pending=False,automatic_promotions=0))
  q.setdefault('accepted_actual_math_facets_from_theory371',[]).append(dict(facet_id=r['id'],record_kind=r['record_kind'],record=ref,remaining_operand=r['remaining_operand'],full_parent_closed=False))
  q.setdefault('complete_theory371_new_discovery_questions',[]).append(dict(facet_id=r['id'],question=r['remaining_operand'],completion_test=r['remaining_operand'],guards=r['guards'],record=ref,status='pending',local_example_closes_broader_parent=False))
oldset=expected;newset={(q['commitment_id'],f['facet_id']) for q in draft['questions'] for f in q['current_facet_receiver_interpretations']};assert oldset<=newset
draft['actual_theory371_successor_freeze']=dict(root_adjudicated=True,operative_facets=len({f for c,f in newset}),operative_bindings=len(newset),source_actions=46,all63originalparents_pending=True,current_feedback=cp,all_old_context_prefixes_preserved=True)
sr=freeze('planning/after-theory371/scope-v1.json',draft)
executed=copy.deepcopy(scope);executed['closure_evidence']=dict(prospective_search=[pin('campaign-code/theory371/root/metadata/receipt.json'),pin('campaign-code/theory371/root/reviewed-mathematics-freeze-v1.json')],source_mechanisms=[pin('theory371-source-context-manifest-v1.json')],atlas_publication=[pin('theory371-scoped-math-publication-v1.json'),cp],successor_scope=[sr]);freeze('campaign-code/theory371/executed-scope-v1.json',executed)
freeze('campaign-code/theory371/root/continuity-conservation-v1.json',dict(status='PASS',ledger_prefix_preserved=True,opening_events=1091,closing_events=1155,change_events=1,partial_attempts=63,inherited_parents=63,inherited_facets=353,inherited_bindings=1421,successor_facets=len({f for c,f in newset}),successor_bindings=len(newset),source_actions=46,successor=sr,automatic_promotions=0))
print(json.dumps(dict(status='APPENDED-COMPLETE-CONTINUITY',ledger_events=1155,successor=sr,facets=len({f for c,f in newset}),bindings=len(newset))))
