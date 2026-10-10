"""Root-only append of actual reviewed passes and a full conservative successor."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def canon(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def freeze(p,x):
    b=canon(x);f=R/p;assert len(b)<100_000_000,p;f.parent.mkdir(parents=True,exist_ok=True)
    if f.exists():assert f.read_bytes()==b,p
    else:f.write_bytes(b)
    return pin(p)
scope=read('campaign-code/theory373/execution-scope-v1.json')
catalog_paths=['atlas-deltas/theory373/reviewed-records-v1.json','atlas-deltas/theory373/late/reviewed-records-v1.json']
records=[]; record_refs={}
for path in catalog_paths:
 for i,r in enumerate(read(path)['records']):
  records.append(r);record_refs[r['id']]=dict(**pin(path),json_pointer='/records/'+str(i))
coverage='campaign-code/theory373/root/complete-receiver-coverage-v1.json'; cp=pin(coverage); cv=read(coverage)
assert cv['root_adjudicated'] and cv['bindings']==1734 and cv['source_actions']==46
passes=cv['rows'];assert len(passes)==1734 and len({(r['commitment_id'],r['facet_id']) for r in passes})==1734
ledger=R/'discovery-frontier/commitments-v1.jsonl';raw=ledger.read_bytes();opening=len(raw.splitlines())
assert opening==1219 and len(raw)==scope['opening_prefix']['bytes'] and sha256(raw).hexdigest()==scope['opening_prefix']['sha256']
byparent={q['commitment_id']:[] for q in scope['questions']}
for i,r in enumerate(passes):byparent[r['commitment_id']].append(i)
assert len(byparent)==63
events=[dict(schema='ResearchCommitmentEvent-v1',sequence=opening+1,event='change',scope_id=scope['scope_id'],
    reason='Theory373 actual marked punctured carrier/deck, pair isometries, whole Gamma and original core producers; receiver-specific exact-source corrections and new hostile controls alter watched inputs.',
    evidence=[cp,pin('theory373-scoped-math-publication-v2.json')],changes=dict(lines=sorted({l for q in scope['questions'] for l in q['lines']}),inputs=['Theory373-root-reviewed-receiver-mathematics'],commitment_ids=sorted(byparent)),automatic_promotions=0)]
ars=[]
for q in scope['questions']:
    cid=q['commitment_id'];rs=[r for r in records if cid in r['parents']];ev=[dict(**cp,json_pointer='/rows/'+str(i)) for i in byparent[cid]]
    result=dict(original_question=q['question'],status='partial',current_scoped_record_ids=[r['id'] for r in rs if r['record_kind']=='scoped-result'],new_pending_question_ids=[r['id'] for r in rs if r['record_kind']=='pending-question'],complete_receiver_passes=len(ev),original_completion_test_not_closed=True)
    nxt=dict(original_next_action_retained=q['next_action'],full_receiver_feedback=ev,qualified_current_producers=[dict(id=r['id'],record_kind=r['record_kind'],record=record_refs[r['id']]) for r in rs],local_debt_lifecycle=pin('campaign-code/theory373/root/local-debt-lifecycle-v1.json'),residual_handoff=pin('campaign-code/theory373/root/residual-handoff-v2.json'))
    events.append(dict(schema='ResearchCommitmentEvent-v1',sequence=opening+1+len(events),event='attempt',commitment_id=cid,scope_id=scope['scope_id'],question_addressed=q['question'],outcome='partial',result=result,evidence=ev,next_action=nxt,atlas_disposition=dict(status='published' if rs else 'candidate',records=[r['id'] for r in rs],full_receiver_coverage=cp),changes=dict(lines=[],inputs=[],commitment_ids=[]),adjudicated_by='root',revisit_triggers=dict(watch_lines=q['watch_lines'],watch_inputs=q['watch_inputs'],additional='Actual changed producer, corrected source-role premises and binding-local residuals.'),original_completion_test=q['completion_test'],full_parent_closed=False,automatic_promotions=0))
    ars.append(dict(commitment_id=cid,question=q['question'],completion_test=q['completion_test'],result=result,next_action=nxt,evidence=ev,status='pending',full_original_parent_closed=False))
assert len(events)==64
freeze('campaign-code/theory373/root/ledger-append-proposal-v1.json',dict(original_prefix=pin('discovery-frontier/commitments-v1.jsonl'),events=events))
newraw=raw+b''.join(canon(e) for e in events);closing=opening+len(events)
freeze('theory373-commitment-adjudication-v1.json',dict(schema='Theory373CommitmentAdjudication-v1',adjudicated_by='root',rows=ars,coverage=cp,all63parents_pending=True,automatic_promotions=0))
draft=copy.deepcopy(scope);draft.update(scope_id='after-theory373-complete-scope-v1',opening_event_count=closing,opening_prefix=dict(bytes=len(newraw),sha256=sha256(newraw).hexdigest()),current_manual=pin('theory373-search-manual-v2.md'),current_search_configuration=pin('theory373-search-current-v2.json'),current_accepted_discovery_backlog=pin('theory373-discovery-backlog-v2.json'),root_finalization_pending=False,complete_successor_freeze_pending=False,successor_opened=False,execution_status='Complete successor frozen; actual clean Theory373 closure required before374')
draft['local_debt_lifecycle']=pin('campaign-code/theory373/root/local-debt-lifecycle-v1.json');draft['complete_theory373_record_catalog']=[pin(p) for p in catalog_paths];draft['actual_theory373_complete_receiver_review']=cp
draft['primary_frontier']='Construct radial normal-state/coefficient/deck maps and exact full heat/Gamma guards; any-time whole-T4 reset. Advance common finite Schwartz/congruence cover and actual rational surface images after explicit switch isometries. Continue actual GF4 ramification candidates, nodal sheaf/boundary/Rees source roles and exceptional-cycle/cubic/KS targets. Compute native Laurent first higher extension and Moore-loop comparison; practical full84 Work2 and whole initialized-state guards. Build cusp-aware Euler/sinc/whole-Gamma/Fox-H/EML comparisons with actual regularity and symmetrization guards. Preserve every original question, facet, literal source action and new source hostile.'
for q in draft['questions']:
    ar=next(r for r in ars if r['commitment_id']==q['commitment_id']);q['root_theory373_result']=ar['result'];q['root_theory373_next_action']=ar['next_action'];q['actual_theory373_receiver_passes']=ar['evidence']
    for i,r in enumerate(records):
        if r['record_kind']!='pending-question' or q['commitment_id'] not in r['parents']:continue
        q['current_facet_receiver_interpretations'].append(dict(facet_id=r['id'],current_remaining_operand=r['remaining_operand'],explicit_prospective_request=r['statement'],literal_registered_guards=r['guards'],literal_registered_completion_test=r['remaining_operand'],full_root_selected_record_ref=dict(manifest={k:v for k,v in record_refs[r['id']].items() if k!='json_pointer'},json_pointer=record_refs[r['id']]['json_pointer'],full_record_preserved=True),original_parent_question=q['question'],original_parent_completion_test=q['completion_test'],original_facet_or_broader_parent_closed=False,source_or_written_authority_is_not_native_execution=True,native_receiver_inferred=False,automatic_promotions=0))
late_path='campaign-code/theory373/root/equivariant-Work2-selector-question-v1.json'
late=read(late_path)
for b in late['bindings']:
    q=next(q for q in draft['questions'] if q['commitment_id']==b['commitment_id'])
    prior=next(f for f in reversed(q['current_facet_receiver_interpretations']) if f['facet_id']==b['facet_id'])
    previous=prior['current_remaining_operand']
    previous=previous if isinstance(previous,str) else json.dumps(previous,ensure_ascii=False,sort_keys=True)
    remaining=previous+' Additional accepted angle: '+late['remaining_operand']
    guards=list(prior.get('literal_registered_guards',[]))+late['guards']
    q['current_facet_receiver_interpretations'].append(dict(facet_id=b['facet_id'],current_remaining_operand=remaining,explicit_prospective_request=late['question']+' '+late['prospective_test'],literal_registered_guards=guards,literal_registered_completion_test=remaining,all_prior_facet_operands_and_guards_still_operative=True,full_accepted_prospective_question_ref=pin(late_path),original_parent_question=q['question'],original_parent_completion_test=q['completion_test'],original_facet_or_broader_parent_closed=False,native_receiver_inferred=False,automatic_promotions=0))
draft['late_accepted_binding_interpretation']=pin(late_path)
old={q['commitment_id']:q for q in scope['questions']}
for q in draft['questions']:
    b=old[q['commitment_id']]
    for key in ['question','completion_test','next_action','accepted_pending_source_actions_from_theory368']:assert q.get(key)==b.get(key),(q['commitment_id'],key)
    assert q['current_facet_receiver_interpretations'][:len(b['current_facet_receiver_interpretations'])]==b['current_facet_receiver_interpretations']
historical={(q['commitment_id'],f['facet_id']) for q in draft['questions'] for f in q['current_facet_receiver_interpretations']}
completed={(r['commitment_id'],r['facet_id']) for r in read('campaign-code/theory373/root/local-debt-lifecycle-v1.json')['completed_bindings']}
assert len(completed)==10 and completed<=historical
operative=historical-completed;assert {(r['commitment_id'],r['facet_id']) for r in passes}<=operative
view=freeze('campaign-code/theory373/root/operative-successor-view-v1.json',dict(schema='OperativeBindingView-v1',all_historical_pairs=[list(p) for p in sorted(historical)],completed_local_pairs=[list(p) for p in sorted(completed)],operative_pairs=[list(p) for p in sorted(operative)],historical_contexts_preserved=True,scoped_results_are_inputs=True,pending_record_ids=[r['id'] for r in records if r['record_kind']=='pending-question'],residual_handoff=pin('campaign-code/theory373/root/residual-handoff-v2.json'),local_lifecycle=draft['local_debt_lifecycle'],automatic_promotions=0))
contexts=sum(len(q['current_facet_receiver_interpretations']) for q in draft['questions'])
draft['operative_binding_view']=view;draft['actual_theory373_successor_freeze']=dict(root_adjudicated=True,operative_facets=len({f for c,f in operative}),operative_bindings=len(operative),historical_bindings=len(historical),completed_local_bindings=len(completed),full_context_occurrences=contexts,source_actions=46,all63originalparents_pending=True,all_old_context_prefixes_preserved=True)
sr=freeze('planning/after-theory373/scope-v1.json',draft)
executed=copy.deepcopy(scope);executed['closure_evidence']=dict(prospective_search=[pin('campaign-code/theory373/root/metadata/receipt.json')],source_mechanisms=[pin('theory373-source-context-manifest-v2.json')],atlas_publication=[pin('theory373-scoped-math-publication-v2.json'),cp],successor_scope=[sr]);freeze('campaign-code/theory373/executed-scope-v1.json',executed)
freeze('campaign-code/theory373/root/continuity-conservation-v1.json',dict(status='PASS',ledger_prefix_preserved=True,opening_events=opening,closing_events=closing,change_events=1,partial_attempts=63,inherited_parents=63,inherited_facets=435,inherited_bindings=1734,inherited_contexts=4665,successor=sr,operative_view=view,successor_facets=len({f for c,f in operative}),successor_bindings=len(operative),successor_contexts=contexts,completed_local_bindings=len(completed),literal_actions_preserved=46,new_pending_records=sum(r['record_kind']=='pending-question' for r in records),all_context_prefixes_preserved=True,automatic_promotions=0))
ledger.write_bytes(newraw)
print(json.dumps(dict(status='CONTINUITY-APPENDED',ledger_events=closing,successor=sr,facets=len({f for c,f in operative}),bindings=len(operative),contexts=contexts)))
