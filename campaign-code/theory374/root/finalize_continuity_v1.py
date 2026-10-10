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
scope=read('campaign-code/theory374/execution-scope-v1.json')
catalog_paths=['atlas-deltas/theory374/reviewed-records-v1.json']
records=[]; record_refs={}
for path in catalog_paths:
 for i,r in enumerate(read(path)['records']):
  records.append(r);record_refs[r['id']]=dict(**pin(path),json_pointer='/records/'+str(i))
coverage='campaign-code/theory374/root/complete-receiver-coverage-v1.json'; cp=pin(coverage); cv=read(coverage)
assert cv['root_adjudicated'] and cv['bindings']==1838 and cv['source_actions']==46
passes=cv['rows'];assert len(passes)==1838 and len({(r['commitment_id'],r['facet_id']) for r in passes})==1838
assert {(r['commitment_id'],r['facet_id']) for r in passes}=={tuple(p) for p in read(scope['operative_binding_view']['path'])['operative_pairs']}
ledger=R/'discovery-frontier/commitments-v1.jsonl';raw=ledger.read_bytes();opening=len(raw.splitlines())
assert opening==1283 and len(raw)==scope['opening_prefix']['bytes'] and sha256(raw).hexdigest()==scope['opening_prefix']['sha256']
byparent={q['commitment_id']:[] for q in scope['questions']}
for i,r in enumerate(passes):byparent[r['commitment_id']].append(i)
assert len(byparent)==63
events=[dict(schema='ResearchCommitmentEvent-v1',sequence=opening+1,event='change',scope_id=scope['scope_id'],
    reason='Theory374 primitive native Laurent extension, exact integral orbit and normal-state lift, full radial forms/metric, coefficient-mixing whole Gamma, common Schwartz inputs and primitive CM19 higher supports; receiver-local source corrections and exact hostiles alter watched producers.',
    evidence=[cp,pin('theory374-scoped-math-publication-v1.json')],changes=dict(lines=sorted({l for q in scope['questions'] for l in q['lines']}),inputs=['Theory374-root-reviewed-receiver-mathematics'],commitment_ids=sorted(byparent)),automatic_promotions=0)]
ars=[]
for q in scope['questions']:
    cid=q['commitment_id'];rs=[r for r in records if cid in r['parents']];ev=[dict(**cp,json_pointer='/rows/'+str(i)) for i in byparent[cid]]
    result=dict(original_question=q['question'],status='partial',current_scoped_record_ids=[r['id'] for r in rs if r['record_kind']=='scoped-result'],new_pending_question_ids=[r['id'] for r in rs if r['record_kind']=='pending-question'],complete_receiver_passes=len(ev),original_completion_test_not_closed=True)
    nxt=dict(original_next_action_retained=q['next_action'],full_receiver_feedback=ev,qualified_current_producers=[dict(id=r['id'],record_kind=r['record_kind'],record=record_refs[r['id']]) for r in rs],local_debt_lifecycle=pin('campaign-code/theory374/root/local-debt-lifecycle-v1.json'),residual_handoff=pin('campaign-code/theory374/root/residual-handoff-v1.json'))
    events.append(dict(schema='ResearchCommitmentEvent-v1',sequence=opening+1+len(events),event='attempt',commitment_id=cid,scope_id=scope['scope_id'],question_addressed=q['question'],outcome='partial',result=result,evidence=ev,next_action=nxt,atlas_disposition=dict(status='published' if rs else 'candidate',records=[r['id'] for r in rs],full_receiver_coverage=cp),changes=dict(lines=[],inputs=[],commitment_ids=[]),adjudicated_by='root',revisit_triggers=dict(watch_lines=q['watch_lines'],watch_inputs=q['watch_inputs'],additional='Actual changed producer, corrected source-role premises and binding-local residuals.'),original_completion_test=q['completion_test'],full_parent_closed=False,automatic_promotions=0))
    ars.append(dict(commitment_id=cid,question=q['question'],completion_test=q['completion_test'],result=result,next_action=nxt,evidence=ev,status='pending',full_original_parent_closed=False))
assert len(events)==64
freeze('campaign-code/theory374/root/ledger-append-proposal-v1.json',dict(original_prefix=pin('discovery-frontier/commitments-v1.jsonl'),events=events))
newraw=raw+b''.join(canon(e) for e in events);closing=opening+len(events)
freeze('theory374-commitment-adjudication-v1.json',dict(schema='Theory374CommitmentAdjudication-v1',adjudicated_by='root',rows=ars,coverage=cp,all63parents_pending=True,automatic_promotions=0))
draft=copy.deepcopy(scope);draft.update(scope_id='after-theory374-complete-scope-v1',opening_event_count=closing,opening_prefix=dict(bytes=len(newraw),sha256=sha256(newraw).hexdigest()),current_manual=pin('theory374-search-manual-v1.md'),current_search_configuration=pin('theory374-search-current-v1.json'),current_accepted_discovery_backlog=pin('theory374-discovery-backlog-v1.json'),root_finalization_pending=False,complete_successor_freeze_pending=False,successor_opened=False,execution_status='Complete successor frozen; actual clean Theory374 closure required before375')
draft['local_debt_lifecycle']=pin('campaign-code/theory374/root/local-debt-lifecycle-v1.json');draft['complete_theory374_record_catalog']=[pin(p) for p in catalog_paths];draft['actual_theory374_complete_receiver_review']=cp
draft['primary_frontier']='Advance semilinear native power maps and higher-extension naturality with actual Jacobian/period/Gamma guards; test positive all-input period preservation against intrinsic and signed cochain heat. Extend full radial closed forms and the actual sine-shear metric, coefficient-mixing Gamma, complete faithful word observers, seam-compatible integral orbit states and moving contact spectral laws. Compute finite Weil levels/phases and actual rational H1 surface maps/nonzero ordered periods after common Schwartz inputs, and pursue the six primitive CM19 higher exceptional Hodge supports without dropping CM15/cubic/KS targets. Preserve bounded GF4 closures with other residue/Eisenstein reopening routes, every native poly/object-per-dimension/EML/Fold/Work2/recorder facet, all coefficient-specific source roles and all46 literal actions. Every broader original question and exact guard remains operative.'
draft['primary_frontier']+=' Test minimum invariant integral-choice entropy, the normal free-radial adjacency resolvent floor and whole Gamma reset, and the actual CM19 degree6-subfield weight3 norm tensor with its graded cycle/correspondence obligations. These are explicit accepted commitments, not optional side projects.'
for q in draft['questions']:
    ar=next(r for r in ars if r['commitment_id']==q['commitment_id']);q['root_theory374_result']=ar['result'];q['root_theory374_next_action']=ar['next_action'];q['actual_theory374_receiver_passes']=ar['evidence']
    for i,r in enumerate(records):
        if r['record_kind']!='pending-question' or q['commitment_id'] not in r['parents']:continue
        q['current_facet_receiver_interpretations'].append(dict(facet_id=r['id'],current_remaining_operand=r['remaining_operand'],explicit_prospective_request=r['statement'],literal_registered_guards=r['guards'],literal_registered_completion_test=r['remaining_operand'],full_root_selected_record_ref=dict(manifest={k:v for k,v in record_refs[r['id']].items() if k!='json_pointer'},json_pointer=record_refs[r['id']]['json_pointer'],full_record_preserved=True),original_parent_question=q['question'],original_parent_completion_test=q['completion_test'],original_facet_or_broader_parent_closed=False,source_or_written_authority_is_not_native_execution=True,native_receiver_inferred=False,automatic_promotions=0))
old={q['commitment_id']:q for q in scope['questions']}
for q in draft['questions']:
    b=old[q['commitment_id']]
    for key in ['question','completion_test','next_action','accepted_pending_source_actions_from_theory368']:assert q.get(key)==b.get(key),(q['commitment_id'],key)
    assert q['current_facet_receiver_interpretations'][:len(b['current_facet_receiver_interpretations'])]==b['current_facet_receiver_interpretations']
historical={(q['commitment_id'],f['facet_id']) for q in draft['questions'] for f in q['current_facet_receiver_interpretations']}
completed={(r['commitment_id'],r['facet_id']) for r in read('campaign-code/theory374/root/local-debt-lifecycle-v1.json')['completed_bindings']}
assert len(completed)==10 and completed<=historical
operative=historical-completed;assert {(r['commitment_id'],r['facet_id']) for r in passes}<=operative
view=freeze('campaign-code/theory374/root/operative-successor-view-v1.json',dict(schema='OperativeBindingView-v1',all_historical_pairs=[list(p) for p in sorted(historical)],completed_local_pairs=[list(p) for p in sorted(completed)],operative_pairs=[list(p) for p in sorted(operative)],historical_contexts_preserved=True,scoped_results_are_inputs=True,pending_record_ids=[r['id'] for r in records if r['record_kind']=='pending-question'],residual_handoff=pin('campaign-code/theory374/root/residual-handoff-v1.json'),local_lifecycle=draft['local_debt_lifecycle'],automatic_promotions=0))
contexts=sum(len(q['current_facet_receiver_interpretations']) for q in draft['questions'])
draft['operative_binding_view']=view;draft['actual_theory374_successor_freeze']=dict(root_adjudicated=True,operative_facets=len({f for c,f in operative}),operative_bindings=len(operative),historical_bindings=len(historical),completed_local_bindings=len(completed),full_context_occurrences=contexts,source_actions=46,all63originalparents_pending=True,all_old_context_prefixes_preserved=True)
sr=freeze('planning/after-theory374/scope-v1.json',draft)
executed=copy.deepcopy(scope);executed['closure_evidence']=dict(prospective_search=[pin('campaign-code/theory374/root/metadata/receipt.json')],source_mechanisms=[pin('theory374-source-context-manifest-v1.json')],atlas_publication=[pin('theory374-scoped-math-publication-v1.json'),cp],successor_scope=[sr]);freeze('campaign-code/theory374/executed-scope-v1.json',executed)
freeze('campaign-code/theory374/root/continuity-conservation-v1.json',dict(status='PASS',ledger_prefix_preserved=True,opening_events=opening,closing_events=closing,change_events=1,partial_attempts=63,inherited_parents=63,inherited_facets=464,inherited_bindings=1838,inherited_contexts=4771,successor=sr,operative_view=view,successor_facets=len({f for c,f in operative}),successor_bindings=len(operative),successor_contexts=contexts,completed_local_bindings=len(completed),literal_actions_preserved=46,new_pending_records=sum(r['record_kind']=='pending-question' for r in records),all_context_prefixes_preserved=True,automatic_promotions=0))
ledger.write_bytes(newraw)
print(json.dumps(dict(status='CONTINUITY-APPENDED',ledger_events=closing,successor=sr,facets=len({f for c,f in operative}),bindings=len(operative),contexts=contexts)))
