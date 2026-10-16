from campaign_context_v2 import load_baseline, execution_scope_path
"""Root-reviewed complete continuity finalization; conservative residual reuse."""
from pathlib import Path
from successor_frontier_input_v1 import successor_frontier_path
from hashlib import sha256
import json,re
import sys
sys.path.insert(0,str(next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())/"campaign-code/theory423/publication-engineering"))
from whole_binding_closure_v1 import validate_admission,validate_lifecycle
from compact_ledger_events_v1 import compact_event, validate_suffix, expand_event
from ledger_encoding_admission_v1 import validate_ledger_encoding_admission
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
from publication_io_v1 import read, pin, freeze, data, compact, canon, raw_bytes, exists, require_runner, stage_ledger
require_runner()
from input_versions_v1 import input_path
from campaign_context_v2 import predecessor_input_path
from compact_questions_v1 import current_contexts, resolve_questions, preserve_successor_history, semantic_ref
from preflight_v3 import validate as publication_preflight
publication_preflight('continuity')
scope=read(execution_scope_path())
questions=resolve_questions(scope)
parent_count=len(scope['questions'])
context_count=sum(len(current_contexts(q)) for q in questions)
assert len({q['commitment_id'] for q in questions})==parent_count
opening_operative={tuple(p) for p in read(scope['operative_binding_view']['path'])['operative_pairs']}
opening_binding_count=len(opening_operative)
opening_facet_count=len({f for c,f in opening_operative})
residual_decisions_path=input_path('residual_decisions')
residual_decisions=read(residual_decisions_path)
residual_targets=residual_decisions['residual_targets']
assert residual_decisions['root_adjudicated'] and residual_decisions['automatic_promotions']==0
# Preserve the full root-decided target schema, including cross-line and
# parent-question guards, by reference rather than duplicating it.
residual_bindings={(b['commitment_id'],b['facet_id']) for t in residual_targets.values()
    for key in ('existing_bindings','cross_line_guard_bindings') for b in t.get(key,[])}
assert residual_targets
assert residual_bindings<=opening_operative
assert all(not t.get('new_pending_records') and not t.get('full_parent_closed') for t in residual_targets.values())
catalog_paths=['atlas-deltas/theory423/reviewed-records-v1.json']
records=[]; record_refs={}
for path in catalog_paths:
 for i,r in enumerate(read(path)['records']):
  records.append(r);record_refs[r['id']]=dict(**pin(path),json_pointer='/records/'+str(i))
assert records and all(r['record_kind']=='scoped-result' for r in records),'New pending facets require an explicit root schema path; no automatic companion facets'
record_count=len(records)
assert set(residual_targets)=={r['id'] for r in records}
coverage='campaign-code/theory423/root/complete-receiver-coverage-v1.json.gz'; cp=pin(coverage); cv=read(coverage)
assert cv['root_adjudicated'] and cv['bindings']==opening_binding_count
for path in ['campaign-code/theory423/root/continuity-change-reason-v1.txt',successor_frontier_path(),'theory423-source-context-manifest-v1.json','theory423-search-manual-v1.md','theory423-search-current-v1.json','theory423-discovery-backlog-v1.json','theory423-scoped-math-publication-v1.json',input_path('local_debt_lifecycle'),input_path('residual_handoff')]:
    assert exists(path),path
assert (R/'campaign-code/theory423/root/continuity-change-reason-v1.txt').read_text().strip()
assert (R/successor_frontier_path()).read_text().strip()
baseline=load_baseline()
assert cv['source_actions']==baseline['counts']['source_actions']
def validate_source_review_role(contract, coverage, selected_ref, source_manifest, read_input, pin_input):
    """Exact explicit source role; no fallback to advisory field presence."""
    def need(ok, why):
        if not ok: raise ValueError(why)
    for value, label in ((contract, 'contract'), (coverage, 'coverage')):
        need(value.get('root_adjudicated') is True and type(value.get('automatic_promotions')) is int and value['automatic_promotions'] == 0, 'Unadmitted ' + label)
    decision_ref = contract.get('root_publication_decisions')
    need(type(decision_ref) is dict and set(decision_ref) == {'path','bytes','sha256'}, 'Explicit root decision pin required')
    need(type(decision_ref['path']) is str and re.fullmatch(r'campaign-code/theory423/root/publication-decisions-v[1-9][0-9]*\.json', decision_ref['path']), 'Versioned current root decision role required')
    need(pin_input(decision_ref['path']) == decision_ref, 'Changed root decision pin')
    decisions = read_input(decision_ref['path'])
    need(decisions.get('schema') == 'Theory423PublicationDecisions-v1' and decisions.get('root_adjudicated') is True and type(decisions.get('automatic_promotions')) is int and decisions['automatic_promotions'] == 0, 'Unadmitted source decisions')
    need(coverage.get('current_selected') == selected_ref, 'Coverage selected role differs')
    need(coverage.get('adjudicated_by') == 'root' and source_manifest.get('automatic_promotions') == 0, 'Current source/coverage authority differs')
    need(source_manifest.get('schema') == 'Theory423SourceContext-v1' and source_manifest.get('mathematical_adjudication') == contract.get('mathematical_adjudication'), 'Published source mathematical role differs')
    context = decisions.get('source_context')
    need(type(context) is dict, 'Explicit root source context required')
    reviews = context.get('phase_evidence')
    need(type(reviews) is list and len(reviews) > 0 and all(type(ref) is dict and set(ref) == {'path','bytes','sha256'} for ref in reviews), 'Exact root phase-evidence pins required')
    need(len({ref['path'] for ref in reviews}) == len(reviews), 'Duplicate phase-evidence role')
    need(source_manifest.get('phase_evidence') == reviews, 'Published phase-evidence pins differ from exact root decision')
    need(source_manifest.get('literal_source_actions') == context.get('literal_source_actions') == coverage.get('source_actions') == baseline['counts']['source_actions'], 'Literal source action count differs')
    for ref in reviews:
        need(type(ref['path']) is str and ref['path'].startswith('campaign-code/theory423/') and '..' not in Path(ref['path']).parts and type(ref['bytes']) is int and ref['bytes'] >= 0, 'Invalid source packet path or length')
        need(pin_input(ref['path']) == ref, 'Changed root source packet pin: ' + ref['path'])
    inherited = coverage.get('root_adoption_required')
    need(type(inherited) is bool, 'Explicit inherited advisory adoption field required')
    return dict(schema='Theory423ContinuitySourceRoleQualification-v2', root_adjudicated=True, adjudicated_by='root', automatic_promotions=0, root_publication_decisions=decision_ref, phase_evidence=reviews, selected=selected_ref, coverage_advisory_flag_preserved=inherited, current_root_adjudication_verified=True, qualification='The inherited root_adoption_required field records the advisory-stage request and is preserved verbatim. Current coverage root_adjudicated/adjudicated_by, exact selected role and the contract-pinned root decision supply the present authority. Phase pins come from explicit source_context.phase_evidence roles; source execution is separately classified and administrative reviews do not count as literature execution.', mathematical_authority_expansion=False, coverage_bytes_rewritten=False)
source_role_qualification=validate_source_review_role(read('campaign-code/theory423/root/publication-contract-v1.json'),cv,pin(input_path('selected_records')),read('theory423-source-context-manifest-v1.json'),read,pin)
source_role_qualification['coverage']=cp
source_role_qualification_ref=freeze('campaign-code/theory423/root/continuity-source-role-qualification-v1.json',source_role_qualification)
assert cv['automatic_promotions']==0 and cv['adjudicated_by']=='root'
passes=cv['rows'];assert len(passes)==opening_binding_count and len({(r['commitment_id'],r['facet_id']) for r in passes})==opening_binding_count
assert {(r['commitment_id'],r['facet_id']) for r in passes}=={tuple(p) for p in read(scope['operative_binding_view']['path'])['operative_pairs']}
ledger=R/'discovery-frontier/commitments-v1.jsonl';raw=raw_bytes('discovery-frontier/commitments-v1.jsonl');opening=len(raw.splitlines())
assert opening==scope['opening_event_count'] and len(raw)==scope['opening_prefix']['bytes'] and sha256(raw).hexdigest()==scope['opening_prefix']['sha256']
byparent={q['commitment_id']:[] for q in questions}
for i,r in enumerate(passes):byparent[r['commitment_id']].append(i)
assert len(byparent)==parent_count
events=[dict(schema='ResearchCommitmentEvent-v1',sequence=opening+1,event='change',scope_id=scope['scope_id'],
    reason=(R/'campaign-code/theory423/root/continuity-change-reason-v1.txt').read_text().strip(),
    evidence=[cp,pin('theory423-scoped-math-publication-v1.json')],changes=dict(lines=sorted({l for q in questions for l in q['lines']}),inputs=['Theory423-root-reviewed-receiver-mathematics'],commitment_ids=sorted(byparent)),automatic_promotions=0)]
ars=[]
for qi,q in enumerate(questions):
    cid=q['commitment_id'];rs=[r for r in records if cid in r['parents']];ev=[dict(**cp,json_pointer='/rows/'+str(i)) for i in byparent[cid]]
    result=dict(original_question=q['question'],status='partial',current_scoped_record_ids=[r['id'] for r in rs if r['record_kind']=='scoped-result'],new_pending_question_ids=[r['id'] for r in rs if r['record_kind']=='pending-question'],complete_receiver_passes=len(ev),original_completion_test_not_closed=True)
    nxt=dict(precise_current_residual_decisions=pin(residual_decisions_path), original_next_action_retained=semantic_ref(scope['inherited_complete_scope'],'/questions/'+str(qi)+'/next_action'),full_receiver_feedback=ev,qualified_current_producers=[dict(id=r['id'],record_kind=r['record_kind'],record=record_refs[r['id']]) for r in rs],local_debt_lifecycle=pin(input_path('local_debt_lifecycle')),residual_handoff=pin(input_path('residual_handoff')))
    events.append(dict(schema='ResearchCommitmentEvent-v1',sequence=opening+1+len(events),event='attempt',commitment_id=cid,scope_id=scope['scope_id'],question_addressed=q['question'],outcome='partial',result=result,evidence=ev,next_action=nxt,atlas_disposition=dict(status='published' if rs else 'candidate',records=[r['id'] for r in rs],full_receiver_coverage=cp),changes=dict(lines=[],inputs=[],commitment_ids=[]),adjudicated_by='root',revisit_triggers=dict(watch_lines=q['watch_lines'],watch_inputs=q['watch_inputs'],additional='Actual changed producer, corrected source-role premises and binding-local residuals.'),original_completion_test=q['completion_test'],full_parent_closed=False,automatic_promotions=0))
    ars.append(dict(commitment_id=cid,question=q['question'],completion_test=q['completion_test'],result=result,next_action=nxt,evidence=ev,status='pending',full_original_parent_closed=False))
assert len(events)==parent_count+1
encoding_admission=validate_ledger_encoding_admission(read,pin,raw)
proposal_ref=freeze('campaign-code/theory423/root/ledger-append-proposal-v1.json',dict(original_prefix=pin('discovery-frontier/commitments-v1.jsonl'),events=events))
encoded_events=[compact_event(e,i,proposal_ref) for i,e in enumerate(events)]
encoding_validation,suffix=validate_suffix(raw,proposal_ref,encoded_events,R,read_bytes=raw_bytes)
assert [expand_event(e,R,read_bytes=raw_bytes) for e in encoded_events]==events
encoding_validation.update(schema='Theory423ActualLedgerEncodingValidation-v1',root_admission=encoding_admission,implementation=pin('campaign-code/theory423/publication-engineering/compact_ledger_events_v1.py'),all_full_events_exactly_reconstructed=True)
encoding_receipt=freeze('campaign-code/theory423/root/ledger-encoding-validation-v1.json',encoding_validation)
newraw=raw+suffix;closing=opening+len(events)
adjudication_ref=freeze('theory423-commitment-adjudication-v1.json',dict(schema='Theory423CommitmentAdjudication-v1',adjudicated_by='root',rows=ars,coverage=cp,all_original_parents_pending=True,inherited_parent_count=parent_count,automatic_promotions=0))
draft=dict(scope);draft.update(goal_complete=False,goal_scope_achieved=False,campaign_goal_status='awaiting-actual-clean-closure-and-push',scope_id='after-theory423-complete-scope-v1',opening_event_count=closing,opening_prefix=dict(bytes=len(newraw),sha256=sha256(newraw).hexdigest()),current_manual=pin('theory423-search-manual-v1.md'),current_search_configuration=pin('theory423-search-current-v1.json'),current_accepted_discovery_backlog=pin('theory423-discovery-backlog-v1.json'),root_finalization_pending=False,complete_successor_freeze_pending=False,successor_opened=False,execution_status='Complete Theory424 successor frozen; actual clean Theory423 closure and final documentary push still required; Theory424 is not opened')
if 'multi_campaign_goal_status' in draft:
    draft['historical_multi_campaign_goal_status'] = draft.pop('multi_campaign_goal_status')
draft['campaign_goal'] = baseline['goal']
if draft.get('active_goal') != draft['campaign_goal']:
    draft['historical_active_goal'] = draft.get('active_goal')
draft['active_goal'] = draft['campaign_goal']
draft['requested_campaign_count'] = scope['requested_campaign_count']
draft['authorized_campaigns'] = scope['authorized_campaigns']
draft['enclosing_goal_still_active'] = True
draft['successor_campaign'] = 424
# Campaign424 is conserved but outside the authorized single423 campaign.
draft['campaign_index'] = scope['campaign_index'] + 1
draft['successor_authorized_in_current_batch'] = draft['successor_campaign'] in scope['authorized_campaigns']
draft['successor_requires_new_authorization'] = not draft['successor_authorized_in_current_batch']
previous_batch_status = scope.get('completed_campaigns_in_batch', [])
if any(c not in scope['authorized_campaigns'] for c in previous_batch_status):
    draft['historical_predecessor_batch_completions'] = previous_batch_status
draft['completed_campaigns_in_batch'] = [c for c in previous_batch_status if c in scope['authorized_campaigns']] + [423]
draft['enclosing_goal_completion_requires_aggregate_review'] = False
draft['theory423_root_input_versions']=pin('campaign-code/theory423/root/input-versions-v1.json')
draft['local_debt_lifecycle']=pin(input_path('local_debt_lifecycle'));draft['complete_theory423_record_catalog']=[pin(p) for p in catalog_paths];draft['actual_theory423_complete_receiver_review']=cp
draft['primary_frontier']=(R/successor_frontier_path()).read_text().strip()
assert draft['primary_frontier']
portfolio_path=input_path('successor_portfolio')
portfolio=read(portfolio_path);assert portfolio['root_adjudicated'] is True and portfolio['automatic_promotions']==0
draft['root_theory423_successor_test_portfolio']=pin(portfolio_path)
draft['complete_current_inputs']=dict(root_input_versions=pin('campaign-code/theory423/root/input-versions-v1.json'),
    portfolio=pin(portfolio_path),source_followups=portfolio['source_followups'],
    current_coverage=cp,local_debt_lifecycle=pin(input_path('local_debt_lifecycle')),
    residual_handoff=pin(input_path('residual_handoff')),residual_decisions=pin(residual_decisions_path))
draft['complete_current_inputs']['source_role_qualification']=source_role_qualification_ref
draft['theory423_precise_existing_binding_residual_handoff']=pin(residual_decisions_path)
draft['theory423_residual_reuse_policy']=dict(scoped_results=record_count,new_pending_records=0,
    existing_residual_bindings=len(residual_bindings),parent_question_guards=sum(len(t.get('parent_question_guards',[])) for t in residual_targets.values()),
    automatic_pending_companions=False,historical_operative_rows_not_rewritten=True,
    authority='Root mathematical decision; source/advisory proximity is not promotion')
question_additions=[]
for qi,q in enumerate(questions):
    ar=ars[qi];assert ar['commitment_id']==q['commitment_id']
    relevant=[rid for rid,t in residual_targets.items() if
        any(b['commitment_id']==q['commitment_id'] for key in ('existing_bindings','cross_line_guard_bindings') for b in t.get(key,[]))
        or any(g['commitment_id']==q['commitment_id'] for g in t.get('parent_question_guards',[]))]
    additions=dict(root_theory423_result=dict(**adjudication_ref,json_pointer='/rows/'+str(qi)+'/result'),
        root_theory423_next_action=dict(**adjudication_ref,json_pointer='/rows/'+str(qi)+'/next_action'),
        actual_theory423_receiver_passes=dict(**adjudication_ref,json_pointer='/rows/'+str(qi)+'/evidence'),
        root_theory423_precise_residual_record_ids=sorted(relevant))
    question_additions.append(dict(commitment_id=q['commitment_id'],additions=additions))
addon=freeze('campaign-code/theory423/root/question-continuity-addenda-v1.json',dict(schema='AppendOnlyQuestionAddenda-v1',campaign=423,
    original_complete_scope=scope['inherited_complete_scope'],prior_addenda=scope.get('question_addenda',[]),
    rows=question_additions,root_adjudicated=True,automatic_promotions=0))
draft['question_addenda']=[*scope.get('question_addenda',[]),addon]
draft['question_resolution']='Use campaign-code/theory423/publication-prep/compact_questions_v1.py resolve_questions for the exact original question records and pinned append-only current annotations.'
draft['question_resolver']=pin('campaign-code/theory423/publication-prep/compact_questions_v1.py')
successor_questions=preserve_successor_history(scope,draft)
historical={(q['commitment_id'],f['facet_id']) for q in successor_questions for f in current_contexts(q)}
completed={(r['commitment_id'],r['facet_id']) for r in read(input_path('local_debt_lifecycle'))['completed_bindings']}
previous_completed={(r['commitment_id'],r['facet_id']) for r in read(predecessor_input_path('local_debt_lifecycle'))['completed_bindings']}
contract=read('campaign-code/theory423/root/publication-contract-v1.json')
from preflight_v3 import check_refs,read_document
check_refs(contract['root_publication_decisions'])
decisions=read(contract['root_publication_decisions']['path'])
admission=validate_admission(decisions,pin(input_path('selected_records')),scope['operative_binding_view'],read_document,check_refs)
validate_lifecycle(read(predecessor_input_path('local_debt_lifecycle'))['completed_bindings'],read(input_path('local_debt_lifecycle'))['completed_bindings'],admission)
assert completed-previous_completed==set()if admission is None else completed-previous_completed=={(r['commitment_id'],r['facet_id'])for r in admission['completed_bindings']}
assert completed<=historical
previous_lifecycle=read(predecessor_input_path('local_debt_lifecycle'))
current_lifecycle=read(input_path('local_debt_lifecycle'))
assert current_lifecycle['completed_bindings'][:len(previous_lifecycle['completed_bindings'])]==previous_lifecycle['completed_bindings']
assert current_lifecycle['adjudicated_by']=='root' and current_lifecycle['automatic_promotions']==0
assert not (residual_bindings & completed),'A surviving residual points to a completed whole local binding'
assert len(historical)==opening_binding_count+len(previous_completed)
assert historical-previous_completed==opening_operative
assert completed-previous_completed<={(r['commitment_id'],r['facet_id']) for r in passes}
operative=historical-completed;assert {(r['commitment_id'],r['facet_id']) for r in passes}<=historical
view=freeze('campaign-code/theory423/root/operative-successor-view-v1.json',dict(schema='OperativeBindingView-v1',all_historical_pairs=[list(p) for p in sorted(historical)],completed_local_pairs=[list(p) for p in sorted(completed)],operative_pairs=[list(p) for p in sorted(operative)],historical_contexts_preserved=True,scoped_results_are_inputs=True,pending_record_ids=[r['id'] for r in records if r['record_kind']=='pending-question'],residual_handoff=pin(input_path('residual_handoff')),local_lifecycle=draft['local_debt_lifecycle'],automatic_promotions=0))
contexts=sum(len(current_contexts(q)) for q in successor_questions)
active_contexts=sum(1 for q in successor_questions for f in current_contexts(q)if(q['commitment_id'],f['facet_id'])in operative)
assert contexts==context_count
assert len(operative)==opening_binding_count-len(completed-previous_completed)
draft['operative_binding_view']=view;draft['operative_view']=view;draft['actual_theory423_successor_freeze']=dict(root_adjudicated=True,operative_facets=len({f for c,f in operative}),operative_bindings=len(operative),historical_bindings=len(historical),completed_local_bindings=len(completed),full_context_occurrences=contexts,active_context_occurrences=active_contexts,new_whole_binding_closures=len(completed-previous_completed),source_actions=cv['source_actions'],all_original_parents_pending=True,inherited_parent_count=parent_count,all_old_context_prefixes_preserved=True)
# Derive actual successor headers before their immutable pin; opening prose stays historical.
from successor_headers_v1 import qualify as qualify_successor_headers
from root_contract_v1 import contract_input_path
header_contexts=[dict(commitment_id=q['commitment_id'],facet_id=f['facet_id']) for q in successor_questions for f in current_contexts(q)]
qualify_successor_headers(scope,draft,pin(portfolio_path),pin(contract_input_path('reviewed_record_qualifications')),header_contexts,[q['commitment_id'] for q in successor_questions],read,pin)
# Keep the original compact projection; annotations are separate pinned addenda.
assert len(canon(draft))<1_000_000,'Successor exceeds the reviewed compact-scope bound'
sr=freeze('planning/after-theory423/scope-v1.json',draft)
executed=dict(scope);executed['closure_evidence']=dict(prospective_search=read('theory423-source-context-manifest-v1.json')['phase_evidence'],source_mechanisms=[pin('theory423-source-context-manifest-v1.json')],atlas_publication=[pin('theory423-scoped-math-publication-v1.json'),cp],successor_scope=[sr]);freeze('campaign-code/theory423/executed-scope-v1.json',executed)
freeze('campaign-code/theory423/root/continuity-conservation-v1.json',dict(status='PASS',ledger_encoding_validation=encoding_receipt,ledger_prefix_preserved=True,opening_events=opening,closing_events=closing,change_events=1,partial_attempts=parent_count,inherited_parents=parent_count,inherited_facets=opening_facet_count,inherited_bindings=opening_binding_count,inherited_contexts=context_count,successor=sr,operative_view=view,successor_facets=len({f for c,f in operative}),successor_bindings=len(operative),successor_contexts=contexts,successor_active_contexts=active_contexts,new_whole_binding_closures=len(completed-previous_completed),completed_local_bindings=len(completed),literal_actions_preserved=cv['source_actions'],new_pending_records=sum(r['record_kind']=='pending-question' for r in records),all_context_prefixes_preserved=True,question_addenda=addon,original_compact_questions_unchanged=True,successor_scope_bytes=sr['bytes'],automatic_promotions=0))
# The runner commits immutable artifacts before its guarded atomic ledger replacement.
stage_ledger(raw,newraw)
print(json.dumps(dict(status='CONTINUITY-STAGED',ledger_events=closing,successor=sr,facets=len({f for c,f in operative}),bindings=len(operative),contexts=contexts)))
