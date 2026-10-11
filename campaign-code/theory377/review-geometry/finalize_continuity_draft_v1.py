"""ADVISORY DRAFT: root must inspect/copy before execution; this file has not run.
Adapted minimally from Theory376 root/finalize_continuity_v1.py.
Theory377 has 20 scoped results, zero new questions and dynamic local completions.
All original parent fields and all 5307 context occurrences remain byte-value equal.
Only root execution may publish records or append the commitment ledger.
"""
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
scope=read('campaign-code/theory377/execution-scope-v1.json')
assert len(scope['questions'])==63
assert sum(len(q['current_facet_receiver_interpretations']) for q in scope['questions'])==5307
opening_operative={tuple(p) for p in read(scope['operative_binding_view']['path'])['operative_pairs']}
assert len(opening_operative)==2339 and len({f for c,f in opening_operative})==574
residual_decisions_path='campaign-code/theory377/root/root-residual-decisions-v1.json'
residual_decisions=read(residual_decisions_path)
residual_targets=residual_decisions['residual_targets']
assert residual_decisions['root_adjudicated'] and residual_decisions['automatic_promotions']==0
# Preserve the full root-decided target schema, including 3 cross-line guard
# bindings and 2 parent-question guards, by reference rather than duplicating it.
residual_bindings={(b['commitment_id'],b['facet_id']) for t in residual_targets.values()
    for key in ('existing_bindings','cross_line_guard_bindings') for b in t.get(key,[])}
assert len(residual_targets)==20 and len(residual_bindings)==84
assert residual_bindings<=opening_operative
assert all(not t.get('new_pending_records') and not t.get('full_parent_closed') for t in residual_targets.values())
catalog_paths=['atlas-deltas/theory377/reviewed-records-v1.json']
records=[]; record_refs={}
for path in catalog_paths:
 for i,r in enumerate(read(path)['records']):
  records.append(r);record_refs[r['id']]=dict(**pin(path),json_pointer='/records/'+str(i))
assert len(records)==20 and all(r['record_kind']=='scoped-result' for r in records)
assert set(residual_targets)=={r['id'] for r in records}
coverage='campaign-code/theory377/root/complete-receiver-coverage-v1.json'; cp=pin(coverage); cv=read(coverage)
assert cv['root_adjudicated'] and cv['bindings']==2339 and cv['source_actions']==46
passes=cv['rows'];assert len(passes)==2339 and len({(r['commitment_id'],r['facet_id']) for r in passes})==2339
assert {(r['commitment_id'],r['facet_id']) for r in passes}=={tuple(p) for p in read(scope['operative_binding_view']['path'])['operative_pairs']}
ledger=R/'discovery-frontier/commitments-v1.jsonl';raw=ledger.read_bytes();opening=len(raw.splitlines())
assert opening==1475 and len(raw)==scope['opening_prefix']['bytes'] and sha256(raw).hexdigest()==scope['opening_prefix']['sha256']
byparent={q['commitment_id']:[] for q in scope['questions']}
for i,r in enumerate(passes):byparent[r['commitment_id']].append(i)
assert len(byparent)==63
events=[dict(schema='ResearchCommitmentEvent-v1',sequence=opening+1,event='change',scope_id=scope['scope_id'],
    reason='Theory377 root-reviewed integral degree-two stabilizers and polarized-torus descent; completed literal cubic plane exclusion, global sufficient CM15 common Weil level, actual CM19 four-branch and finite-cover obstruction, full ruled weight-five jet module; receiver-local analytic and integral/history constructions refine 84 existing residual bindings without adding pending companion questions',
    evidence=[cp,pin('theory377-scoped-math-publication-v1.json')],changes=dict(lines=sorted({l for q in scope['questions'] for l in q['lines']}),inputs=['Theory377-root-reviewed-receiver-mathematics'],commitment_ids=sorted(byparent)),automatic_promotions=0)]
ars=[]
for q in scope['questions']:
    cid=q['commitment_id'];rs=[r for r in records if cid in r['parents']];ev=[dict(**cp,json_pointer='/rows/'+str(i)) for i in byparent[cid]]
    result=dict(original_question=q['question'],status='partial',current_scoped_record_ids=[r['id'] for r in rs if r['record_kind']=='scoped-result'],new_pending_question_ids=[r['id'] for r in rs if r['record_kind']=='pending-question'],complete_receiver_passes=len(ev),original_completion_test_not_closed=True)
    nxt=dict(precise_current_residual_decisions=pin(residual_decisions_path), original_next_action_retained=q['next_action'],full_receiver_feedback=ev,qualified_current_producers=[dict(id=r['id'],record_kind=r['record_kind'],record=record_refs[r['id']]) for r in rs],local_debt_lifecycle=pin('campaign-code/theory377/root/local-debt-lifecycle-v1.json'),residual_handoff=pin('campaign-code/theory377/root/residual-handoff-v1.json'))
    events.append(dict(schema='ResearchCommitmentEvent-v1',sequence=opening+1+len(events),event='attempt',commitment_id=cid,scope_id=scope['scope_id'],question_addressed=q['question'],outcome='partial',result=result,evidence=ev,next_action=nxt,atlas_disposition=dict(status='published' if rs else 'candidate',records=[r['id'] for r in rs],full_receiver_coverage=cp),changes=dict(lines=[],inputs=[],commitment_ids=[]),adjudicated_by='root',revisit_triggers=dict(watch_lines=q['watch_lines'],watch_inputs=q['watch_inputs'],additional='Actual changed producer, corrected source-role premises and binding-local residuals.'),original_completion_test=q['completion_test'],full_parent_closed=False,automatic_promotions=0))
    ars.append(dict(commitment_id=cid,question=q['question'],completion_test=q['completion_test'],result=result,next_action=nxt,evidence=ev,status='pending',full_original_parent_closed=False))
assert len(events)==64
freeze('campaign-code/theory377/root/ledger-append-proposal-v1.json',dict(original_prefix=pin('discovery-frontier/commitments-v1.jsonl'),events=events))
newraw=raw+b''.join(canon(e) for e in events);closing=opening+len(events)
freeze('theory377-commitment-adjudication-v1.json',dict(schema='Theory377CommitmentAdjudication-v1',adjudicated_by='root',rows=ars,coverage=cp,all63parents_pending=True,automatic_promotions=0))
draft=copy.deepcopy(scope);draft.update(scope_id='after-theory377-complete-scope-v1',opening_event_count=closing,opening_prefix=dict(bytes=len(newraw),sha256=sha256(newraw).hexdigest()),current_manual=pin('theory377-search-manual-v1.md'),current_search_configuration=pin('theory377-search-current-v1.json'),current_accepted_discovery_backlog=pin('theory377-discovery-backlog-v1.json'),root_finalization_pending=False,complete_successor_freeze_pending=False,successor_opened=False,execution_status='Complete successor frozen; actual clean Theory377 closure required before378')
draft['local_debt_lifecycle']=pin('campaign-code/theory377/root/local-debt-lifecycle-v1.json');draft['complete_theory377_record_catalog']=[pin(p) for p in catalog_paths];draft['actual_theory377_complete_receiver_review']=cp
draft['primary_frontier']=(R/'campaign-code/theory377/root/successor-primary-frontier-v1.txt').read_text().strip()
assert draft['primary_frontier']
draft['theory377_precise_existing_binding_residual_handoff']=pin(residual_decisions_path)
draft['theory377_residual_reuse_policy']=dict(scoped_results=20,new_pending_records=0,
    existing_residual_bindings=84,parent_question_guards=sum(len(t.get('parent_question_guards',[])) for t in residual_targets.values()),
    automatic_pending_companions=False,historical_operative_rows_not_rewritten=True,
    authority='Root mathematical decision; source/advisory proximity is not promotion')
for q in draft['questions']:
    ar=next(r for r in ars if r['commitment_id']==q['commitment_id']);q['root_theory377_result']=ar['result'];q['root_theory377_next_action']=ar['next_action'];q['actual_theory377_receiver_passes']=ar['evidence']
    # Newly refined next tests live in the pinned root decision, never in a
    # rewritten historical context or an automatically generated companion facet.
    relevant=[rid for rid,t in residual_targets.items() if
        any(b['commitment_id']==q['commitment_id'] for key in ('existing_bindings','cross_line_guard_bindings') for b in t.get(key,[]))
        or any(g['commitment_id']==q['commitment_id'] for g in t.get('parent_question_guards',[]))]
    q['root_theory377_precise_residual_record_ids']=sorted(relevant)
old={q['commitment_id']:q for q in scope['questions']}
for q in draft['questions']:
    b=old[q['commitment_id']]
    for key,value in b.items():
        assert key in q and q[key]==value,(q['commitment_id'],key)
    assert q['current_facet_receiver_interpretations']==b['current_facet_receiver_interpretations']
historical={(q['commitment_id'],f['facet_id']) for q in draft['questions'] for f in q['current_facet_receiver_interpretations']}
completed={(r['commitment_id'],r['facet_id']) for r in read('campaign-code/theory377/root/local-debt-lifecycle-v1.json')['completed_bindings']}
previous_completed={(r['commitment_id'],r['facet_id']) for r in read('campaign-code/theory376/root/local-debt-lifecycle-v1.json')['completed_bindings']}
assert len(previous_completed)==45 and previous_completed<=completed<=historical
previous_lifecycle=read('campaign-code/theory376/root/local-debt-lifecycle-v1.json')
current_lifecycle=read('campaign-code/theory377/root/local-debt-lifecycle-v1.json')
assert current_lifecycle['completed_bindings'][:len(previous_lifecycle['completed_bindings'])]==previous_lifecycle['completed_bindings']
assert current_lifecycle['adjudicated_by']=='root' and current_lifecycle['automatic_promotions']==0
assert not (residual_bindings & completed),'A surviving residual points to a completed whole local binding'
assert len(historical)==2339+45
assert historical-previous_completed==opening_operative
assert completed-previous_completed<={(r['commitment_id'],r['facet_id']) for r in passes}
operative=historical-completed;assert {(r['commitment_id'],r['facet_id']) for r in passes}<=historical
view=freeze('campaign-code/theory377/root/operative-successor-view-v1.json',dict(schema='OperativeBindingView-v1',all_historical_pairs=[list(p) for p in sorted(historical)],completed_local_pairs=[list(p) for p in sorted(completed)],operative_pairs=[list(p) for p in sorted(operative)],historical_contexts_preserved=True,scoped_results_are_inputs=True,pending_record_ids=[r['id'] for r in records if r['record_kind']=='pending-question'],residual_handoff=pin('campaign-code/theory377/root/residual-handoff-v1.json'),local_lifecycle=draft['local_debt_lifecycle'],automatic_promotions=0))
contexts=sum(len(q['current_facet_receiver_interpretations']) for q in draft['questions'])
assert contexts==5307
assert len(operative)==2339-len(completed-previous_completed)
draft['operative_binding_view']=view;draft['actual_theory377_successor_freeze']=dict(root_adjudicated=True,operative_facets=len({f for c,f in operative}),operative_bindings=len(operative),historical_bindings=len(historical),completed_local_bindings=len(completed),full_context_occurrences=contexts,source_actions=46,all63originalparents_pending=True,all_old_context_prefixes_preserved=True)
# The inherited compact scope is already about94MB. Retain references instead
# of embedding coverage rows, decisions, full records or old scopes here.
assert len(canon(draft))<100_000_000,'Successor exceeds the repository scope cap'
sr=freeze('planning/after-theory377/scope-v1.json',draft)
executed=copy.deepcopy(scope);executed['closure_evidence']=dict(prospective_search=[pin('campaign-code/theory377/root/metadata/receipt.json')],source_mechanisms=[pin('theory377-source-context-manifest-v1.json')],atlas_publication=[pin('theory377-scoped-math-publication-v1.json'),cp],successor_scope=[sr]);freeze('campaign-code/theory377/executed-scope-v1.json',executed)
freeze('campaign-code/theory377/root/continuity-conservation-v1.json',dict(status='PASS',ledger_prefix_preserved=True,opening_events=opening,closing_events=closing,change_events=1,partial_attempts=63,inherited_parents=63,inherited_facets=574,inherited_bindings=2339,inherited_contexts=5307,successor=sr,operative_view=view,successor_facets=len({f for c,f in operative}),successor_bindings=len(operative),successor_contexts=contexts,completed_local_bindings=len(completed),literal_actions_preserved=46,new_pending_records=sum(r['record_kind']=='pending-question' for r in records),all_context_prefixes_preserved=True,automatic_promotions=0))
# Recheck the prefix immediately before the only ledger mutation. A concurrent
# append must cause rejection, never overwrite another agent's events.
assert ledger.read_bytes()==raw,'Commitment ledger changed during finalization'
ledger.write_bytes(newraw)
print(json.dumps(dict(status='CONTINUITY-APPENDED',ledger_events=closing,successor=sr,facets=len({f for c,f in operative}),bindings=len(operative),contexts=contexts)))
