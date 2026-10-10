"""Append root-adjudicated attempts; conserve literal contexts and local lifecycle."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import copy,gzip,json,sys
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory372/continuity-prep'))
from read_inventory_v1 import lane_payload
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if b.startswith(b'\x1f\x8b') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def canon(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def freeze(p,x):
 b=canon(x);f=R/p;assert len(b)<100_000_000,p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
scope=read('campaign-code/theory372/execution-scope-v1.json');inv=read('campaign-code/theory372/continuity-prep/operative-inventory-v1.json')
records=read('atlas-deltas/theory372/reviewed-records-v1.json')['records']
assert read('campaign-code/theory372/root/reviewed-mathematics-freeze-v1.json')['root_adjudicated']
lane_specs=[('analytic','receiver-passes-v1.json.gz','receivers'),('geometry','receiver-passes-v1.json','rows'),('integral-history','all589-receiver-binding-passes-v1.json.gz','rows')]
passes=[]
for lane,filename,key in lane_specs:
 p='campaign-code/theory372/'+lane+'/'+filename;rs=read(p)[key];actual_inputs=lane_payload(lane)['incidences']
 originals={(r['original_operative_row']['commitment_id'],r['original_operative_row']['facet_id']):r for r in actual_inputs}
 for i,r in enumerate(rs):
  b=r.get('original_operative_row',r.get('binding',r));cid=b['commitment_id'];fid=b['facet_id'];old=originals[cid,fid]
  assert len(old['all_context_refs'])==len(r.get('all_context_refs',r.get('complete_context_occurrence_refs',[])))
  if lane!='analytic':assert r['original_operative_row']==old['original_operative_row']
  else:
   assert r['full_original_literal_guards']==old['original_operative_row']['guards']
   assert r['full_original_remaining_operand']==old['original_operative_row']['remaining_operand']
  passes.append(dict(commitment_id=cid,facet_id=fid,full_advisory_pass=dict(**pin(p),json_pointer='/'+key+'/'+str(i)),all_literal_context_refs=old['all_context_refs'],new_receiver_or_source_investigation=True,root_adjudicated=True,original_target_execution_inferred=False,automatic_promotions=0))
expected={(r['commitment_id'],r['facet_id']) for r in inv['incidences']};actual={(r['commitment_id'],r['facet_id']) for r in passes}
assert actual==expected and len(passes)==1609
sources=read('campaign-code/theory372/continuity-prep/all-literal-source-actions-v1.json')['source_actions'];smap={r['full_action_ref']['canonical_sha256']:i for i,r in enumerate(sources)};sourcepasses=[]
for lane,p,key,refkey in [('analytic','campaign-code/theory372/analytic/source-passes-v1.json','source_passes',None),('geometry','campaign-code/theory372/geometry/source-action-passes-v1.json','source_actions','full_source_action_ref'),('integral-history','campaign-code/theory372/review-integral/corrected-source-action-query-bindings-v1.json','rows','whole_literal_action_ref')]:
 for i,r in enumerate(read(p)[key]):
  ref=r[refkey] if refkey else r['full_literal_action']['full_action_ref'];idx=smap[ref['canonical_sha256']]
  assert r['commitment_id']==sources[idx]['commitment_id']
  sourcepasses.append(dict(commitment_id=r['commitment_id'],global_literal_action_index=idx,full_literal_action_ref=ref,actual_adjudicated_pass=dict(**pin(p),json_pointer='/'+key+'/'+str(i)),literal_action_closed=False,source_extent_qualified=lane=='integral-history',automatic_promotions=0))
assert len(sourcepasses)==46 and {r['global_literal_action_index'] for r in sourcepasses}==set(range(46))
cp=freeze('campaign-code/theory372/root/complete-receiver-coverage-v1.json',dict(schema='Theory372RootCompleteReceiverCoverage-v1',rows=passes,source_action_passes=sourcepasses,parents=63,facets=402,bindings=1609,contexts=4525,source_actions=46,root_mathematics=pin('campaign-code/theory372/root/mathematical-adjudication-v1.md'),reviews=pin('campaign-code/theory372/root/reviewed-mathematics-freeze-v1.json'),independent_complete_coverage=pin('campaign-code/theory372/review-publication/full-context-conservation-v3.json'),automatic_promotions=0))
ledger=R/'discovery-frontier/commitments-v1.jsonl';raw=ledger.read_bytes();assert len(raw.splitlines())==1155 and len(raw)==scope['opening_prefix']['bytes'] and sha256(raw).hexdigest()==scope['opening_prefix']['sha256']
byparent={q['commitment_id']:[] for q in scope['questions']}
for i,r in enumerate(passes):byparent[r['commitment_id']].append(i)
events=[dict(schema='ResearchCommitmentEvent-v1',sequence=1156,event='change',scope_id=scope['scope_id'],reason='Theory372 actual new geometric, integral, analytic and history producers plus reviewed corrections change the watched frontier.',evidence=[cp,pin('theory372-scoped-math-publication-v1.json')],changes=dict(lines=sorted({l for q in scope['questions'] for l in q['lines']}),inputs=['Theory372-root-reviewed-receiver-mathematics'],commitment_ids=sorted(byparent)),automatic_promotions=0)]
ars=[]
for q in scope['questions']:
 cid=q['commitment_id'];rs=[r for r in records if cid in r['parents']];ev=[dict(**cp,json_pointer='/rows/'+str(i)) for i in byparent[cid]]
 result=dict(original_question=q['question'],status='partial',current_scoped_record_ids=[r['id'] for r in rs if r['record_kind']=='scoped-result'],new_pending_question_ids=[r['id'] for r in rs if r['record_kind']=='pending-question'],complete_receiver_passes=len(ev),original_completion_test_not_closed=True)
 nxt=dict(original_next_action_retained=q['next_action'],full_receiver_feedback=ev,qualified_current_producers=[dict(id=r['id'],record_kind=r['record_kind'],record=dict(**pin('atlas-deltas/theory372/reviewed-records-v1.json'),json_pointer='/records/'+str(records.index(r)))) for r in rs],local_debt_lifecycle=pin('campaign-code/theory372/root/local-debt-lifecycle-v1.json'),residual_handoff=pin('campaign-code/theory372/root/residual-handoff-v1.json'))
 events.append(dict(schema='ResearchCommitmentEvent-v1',sequence=1156+len(events),event='attempt',commitment_id=cid,scope_id=scope['scope_id'],question_addressed=q['question'],outcome='partial',result=result,evidence=ev,next_action=nxt,atlas_disposition=dict(status='published' if rs else 'candidate',records=[r['id'] for r in rs],full_receiver_coverage=cp),changes=dict(lines=[],inputs=[],commitment_ids=[]),adjudicated_by='root',revisit_triggers=dict(watch_lines=q['watch_lines'],watch_inputs=q['watch_inputs'],additional='Changed actual producer/guard and binding-local residuals.'),original_completion_test=q['completion_test'],full_parent_closed=False,automatic_promotions=0))
 ars.append(dict(commitment_id=cid,question=q['question'],completion_test=q['completion_test'],result=result,next_action=nxt,evidence=ev,status='pending',full_original_parent_closed=False))
assert len(events)==64 and events[-1]['sequence']==1219
freeze('campaign-code/theory372/root/ledger-append-proposal-v1.json',dict(original_prefix=pin('discovery-frontier/commitments-v1.jsonl'),events=events))
newraw=raw+b''.join(canon(e) for e in events)
ap=freeze('theory372-commitment-adjudication-v1.json',dict(schema='Theory372CommitmentAdjudication-v1',adjudicated_by='root',rows=ars,coverage=cp,all63parents_pending=True,automatic_promotions=0))
draft=copy.deepcopy(scope);draft.update(scope_id='after-theory372-complete-scope-v1',opening_event_count=1219,opening_prefix=dict(bytes=len(newraw),sha256=sha256(newraw).hexdigest()),current_manual=pin('theory372-search-manual-v1.md'),current_search_configuration=pin('theory372-search-current-v1.json'),current_accepted_discovery_backlog=pin('theory372-discovery-backlog-v1.json'),root_finalization_pending=False,complete_successor_freeze_pending=False,successor_opened=False,execution_status='Complete successor frozen; actual clean Theory372 closure required before opening373')
draft['local_debt_lifecycle']=pin('campaign-code/theory372/root/local-debt-lifecycle-v1.json');draft['complete_theory372_record_catalog']=pin('atlas-deltas/theory372/reviewed-records-v1.json');draft['actual_theory372_complete_receiver_review']=cp
draft['primary_frontier']='Consume completed full integral lattices, log7, full84 certificates, formal kernel, metric/prism and corners. Advance actual exceptional cycles/common-surface maps and native odd-Fermat periods; accurate whole-clock approximation and original state/core/history; generic rational Work2/new cones; original object/deck/forcing/response and guarded Fold/group/prismatic interfaces; every inherited unfinished facet and literal source action. Investigate symmetric products and W_d effectivity with primary proofs.'
for q in draft['questions']:
 ar=next(r for r in ars if r['commitment_id']==q['commitment_id']);q['root_theory372_result']=ar['result'];q['root_theory372_next_action']=ar['next_action'];q['actual_theory372_receiver_passes']=ar['evidence']
 for i,r in enumerate(records):
  if r['record_kind']!='pending-question' or q['commitment_id'] not in r['parents']:continue
  q['current_facet_receiver_interpretations'].append(dict(facet_id=r['id'],current_remaining_operand=r['remaining_operand'],explicit_prospective_request=r['statement'],literal_registered_guards=r['guards'],literal_registered_completion_test=r['remaining_operand'],full_root_selected_record_ref=dict(manifest=pin('atlas-deltas/theory372/reviewed-records-v1.json'),json_pointer='/records/'+str(i),full_record_preserved=True),original_parent_question=q['question'],original_parent_completion_test=q['completion_test'],original_facet_or_broader_parent_closed=False,source_or_written_authority_is_not_native_execution=True,native_receiver_inferred=False,automatic_promotions=0))
old={q['commitment_id']:q for q in scope['questions']}
for q in draft['questions']:
 before=old[q['commitment_id']];assert q['question']==before['question'] and q['completion_test']==before['completion_test'] and q['next_action']==before['next_action']
 assert q['current_facet_receiver_interpretations'][:len(before['current_facet_receiver_interpretations'])]==before['current_facet_receiver_interpretations']
 assert q.get('accepted_pending_source_actions_from_theory368')==before.get('accepted_pending_source_actions_from_theory368')
historical={(q['commitment_id'],f['facet_id']) for q in draft['questions'] for f in q['current_facet_receiver_interpretations']}
completed={(r['commitment_id'],r['facet_id']) for r in read('campaign-code/theory372/root/local-debt-lifecycle-v1.json')['completed_bindings']};assert len(completed)==10 and completed<=expected
operative=historical-completed;assert expected-completed<=operative
view=freeze('campaign-code/theory372/root/operative-successor-view-v1.json',dict(schema='OperativeBindingView-v1',all_historical_pairs=[list(p) for p in sorted(historical)],completed_local_pairs=[list(p) for p in sorted(completed)],operative_pairs=[list(p) for p in sorted(operative)],historical_contexts_preserved=True,scoped_results_are_inputs=True,pending_record_ids=[r['id'] for r in records if r['record_kind']=='pending-question'],residual_handoff=pin('campaign-code/theory372/root/residual-handoff-v1.json'),local_lifecycle=draft['local_debt_lifecycle'],automatic_promotions=0))
draft['operative_binding_view']=view;draft['actual_theory372_successor_freeze']=dict(root_adjudicated=True,operative_facets=len({f for c,f in operative}),operative_bindings=len(operative),historical_bindings=len(historical),completed_local_bindings=10,full_context_occurrences=sum(len(q['current_facet_receiver_interpretations']) for q in draft['questions']),source_actions=46,all63originalparents_pending=True,all_old_context_prefixes_preserved=True)
sr=freeze('planning/after-theory372/scope-v1.json',draft)
executed=copy.deepcopy(scope);executed['closure_evidence']=dict(prospective_search=[pin('campaign-code/theory372/root/metadata/receipt.json')],source_mechanisms=[pin('theory372-source-context-manifest-v1.json')],atlas_publication=[pin('theory372-scoped-math-publication-v1.json'),cp],successor_scope=[sr]);freeze('campaign-code/theory372/executed-scope-v1.json',executed)
con=freeze('campaign-code/theory372/root/continuity-conservation-v1.json',dict(status='PASS',ledger_prefix_preserved=True,opening_events=1155,closing_events=1219,change_events=1,partial_attempts=63,inherited_parents=63,inherited_facets=402,inherited_bindings=1609,inherited_contexts=4525,successor=sr,operative_view=view,successor_facets=len({f for c,f in operative}),successor_bindings=len(operative),completed_local_bindings=10,literal_actions_preserved=46,new_pending_records=37,all_context_prefixes_preserved=True,automatic_promotions=0))
ledger.write_bytes(newraw)
print(json.dumps(dict(status='COMPLETE-CONTINUITY-APPENDED',ledger_events=1219,successor=sr,operative_facets=len({f for c,f in operative}),operative_bindings=len(operative),conservation=con)))
