"""Advisory compact opening preparation. Writes only below this prep directory.

No mathematical execution, ledger append, current activation, goal mutation,
commit or push occurs. Root reviews the preview and owns authoritative writes.
"""
from __future__ import annotations
import argparse
import importlib.util
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASE = '5dc4d17b275a5bd3177c2b86f37c056fd8bcc695'
_spec=importlib.util.spec_from_file_location('research_commitments',ROOT/'apoly/research_commitments.py')
_commitments=importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_commitments)
validate_scope,closure_check=_commitments.validate_scope,_commitments.closure_check

def need(ok, why):
    if not ok:
        raise ValueError(why)

def encode(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)+'\n').encode()

def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT/path
    need(path.resolve().is_relative_to(ROOT), 'Reference outside repository')
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def read(ref):
    if isinstance(ref, dict):
        need(pin(ref['path']) == {k:ref[k] for k in ('path','bytes','sha256')}, 'Changed pin: '+ref['path'])
        ref = ref['path']
    return json.loads((ROOT/ref).read_bytes())

def save(name, value):
    path = OUT/name
    need(path.resolve().is_relative_to(OUT), 'Only prep outputs are permitted')
    raw = encode(value)
    need(len(raw)<100_000_000, 'Artifact cap')
    need(not path.exists() or path.read_bytes()==raw, 'Immutable prep output differs: '+name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return pin(path)

def semantic_ref(manifest, pointer):
    return dict(manifest=manifest, json_pointer=pointer, full_record_preserved=True)

def resolve(ref):
    value = read(ref['manifest'])
    for part in ref['json_pointer'].split('/')[1:]:
        part = part.replace('~1','/').replace('~0','~')
        value = value[int(part)] if isinstance(value,list) else value[part]
    return value

CORE = ('commitment_id','question','completion_test','dependencies','watch_lines','watch_inputs','lines','status')

def resolve_questions(scope):
    """Losslessly restore complete question records, checking displayed core fields."""
    source = read(scope['inherited_complete_scope'])
    old = source['questions']
    if source.get('question_storage') == 'pinned-complete-records-with-exact-core-projection':
        old = resolve_questions(source)
    need(len(old)==len(scope['questions']), 'Question count changed')
    for i, (shown, original) in enumerate(zip(scope['questions'],old)):
        need(shown['full_question_ref']==semantic_ref(scope['inherited_complete_scope'],'/questions/'+str(i)), 'Question pointer differs')
        need({k:shown[k] for k in CORE}=={k:original[k] for k in CORE}, 'Question core changed')
        need(shown['full_question_canonical_sha256']==sha256(encode(original)).hexdigest(), 'Question semantics changed')
    return old

def prepare():
    need(subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==BASE, 'Different baseline: capture a new reviewed baseline')
    old=json.loads(subprocess.check_output(['git','show',BASE+':research-frontier-current.json'],cwd=ROOT))
    oldref=save('predecessor-pointer-v1.json',old)
    scope=read(old['commitment_scope'])
    roles=read(old['root_input_versions'])
    portfolio_ref=roles['inputs']['successor_portfolio']; portfolio=read(portfolio_ref)
    sources_ref=portfolio['source_followups']; sources=read(sources_ref)
    coverage_ref=old['current_receiver_coverage']; coverage=read(coverage_ref)
    view=read(scope['operative_binding_view'])
    whole_ref=pin('campaign-code/theory387/successor-prep/whole-view-assignment-v2.json'); whole=read(whole_ref)
    previous=read('campaign-code/theory389/continuity-prep/complete-assignment-v1.json')
    tests=portfolio['tests']; records=read(roles['inputs']['selected_records'])['records']
    need(old['pending_discussion_supplements']==[], 'Unmerged discussion supplement')
    need(portfolio['root_adjudicated'] is True and portfolio['root_adoption_required'] is False, 'Portfolio not adopted')
    need([t['ordinal'] for t in tests]==list(range(1,69)), '68 ordered tests required')
    need(len({t['id'] for t in tests})==68, 'Duplicate test')
    mapping=portfolio['complete_consumption_mapping']
    need(len(mapping)==74 and {r['record_id'] for r in mapping}=={r['id'] for r in records}, '74 exact clause IDs not consumed')
    need(all(r['successor_test_ordinals'] and set(r['successor_test_ordinals'])<=set(range(1,69)) for r in mapping), 'Unassigned clause')
    for r in mapping:
        need(all(r['record_id'] in tests[t-1]['consumes_record_ids'] for t in r['successor_test_ordinals']), 'Clause mapping and test disagree')
    live,done,historical=(set(map(tuple,view[k])) for k in ('operative_pairs','completed_local_pairs','all_historical_pairs'))
    need(len(live)==2290 and len(done)==94 and not live&done and live|done==historical,'Whole-binding partition changed')
    need(len({f for _,f in live})==556 and len(scope['questions'])==63,'Parent/facet loss')
    need(len(coverage['rows'])==2290 and {(r['commitment_id'],r['facet_id']) for r in coverage['rows']}==live,'Coverage differs')
    need(coverage['historical_contexts']==5307 and coverage['active_contexts']+coverage['completed_input_contexts']==5307,'Context loss')
    context_inventory=read(whole['all5307_historical_contexts'])
    need(len(context_inventory['contexts'])==5307,'Literal context inventory differs')
    need([s['source_action_ordinal'] for s in sources['source_actions']]==list(range(46)), 'Literal sources changed')
    need(len(sources['additional_source_followups'])==9 and len({s['id'] for s in sources['additional_source_followups']})==9,'Supplemental sources changed')
    need(set(range(60,68)) <= {t['ordinal'] for t in tests}, 'Eight Cantor facets lost')
    owners={t['ordinal']:t['lane'] for t in previous['tests']+previous['supplementary_tests']}
    owners[68]='geometry'
    source_owners={r['inventory_ordinal']:r['primary_lane'] for r in whole['source_action_assignments']}
    extra_owners={'lang-1998':'root-cantor','pearson-bellissard-0802.1336v2':'analytic','farsi-1701.05321v1':'integral-history','carry-2609.19299v1':'analytic','riesz-2609.24458v1':'analytic','resolution-2609.24573v1':'integral-history','schur-2609.34751':'root-cantor','nilmanifold-2609.40042v1':'integral-history','pseudo-riemannian-2609.17183v1':'analytic'}
    need(set(extra_owners)=={s['id'] for s in sources['additional_source_followups']},'Supplemental ownership differs')
    common=dict(full_scope=old['commitment_scope'],portfolio=portfolio_ref,literal_and_supplemental_sources=sources_ref,current_coverage=coverage_ref,current_root_roles=old['root_input_versions'],operative_binding_view=scope['operative_binding_view'],local_debt_lifecycle=scope['local_debt_lifecycle'],historical_contexts=whole['all5307_historical_contexts'],full_clause_consumption=semantic_ref(portfolio_ref,'/complete_consumption_mapping'))
    lanes={}
    for lane in ('root-cantor','integral-history','geometry','analytic'):
        own=[t for t in tests if owners[t['ordinal']]==lane]
        lanes[lane]=save('assignment-'+lane+'-v1.json',dict(schema='Theory390AdvisoryCompleteLaneAssignment-v1',lane=lane,automatic_promotions=0,root_adoption_required=True,inputs=common,tests=[dict(ordinal=t['ordinal'],id=t['id'],full_test_ref=semantic_ref(portfolio_ref,'/tests/'+str(t['ordinal']-1)),next_exact_test=t['next_exact_test'],source_action_ordinals=t['source_action_ordinals']) for t in own],binding_row_indices=[i for i,r in enumerate(coverage['rows']) if r['lane']==lane],literal_source_action_ordinals=[i for i,l in source_owners.items() if l==lane],supplemental_source_ids=[i for i,l in extra_owners.items() if l==lane],cross_lane_source_consumers={str(t['ordinal']):[dict(ordinal=i,primary_owner=source_owners[i]) for i in t['source_action_ordinals'] if source_owners[i]!=lane] for t in own},instruction='Complete every owned test and literal/supplemental source application. Tests sequence the full inherited universe; they never replace bindings, source predicates or contexts. Preserve original completion semantics and all historical evidence. Root alone admits claims. Cross-lane sources require coordination; do not duplicate effort accounting.'))
    counts=dict(parents=63,facets=556,bindings=2290,source_actions=46,contexts=5307,completed_inputs=94,inherited_clauses=74,mandatory_tests=68,additional_source_followups=9)
    ledger=pin('discovery-frontier/commitments-v1.jsonl'); raw=(ROOT/ledger['path']).read_bytes(); events=[json.loads(line) for line in raw.splitlines()]
    need(len(events)==2310 and scope['opening_event_count']==2310,'Opening event changed')
    need(scope['opening_prefix']=={k:ledger[k] for k in ('bytes','sha256')}, 'Opening ledger not full inherited prefix')
    validate_scope(events,scope,raw)
    compact=dict(schema='ResearchCommitmentScope-v1',scope_id='theory390-complete-execution-scope-v1',campaign='Theory390',campaign_index=390,automatic_promotions=0,execution_status='advisory-opening-preview-not-active',root_adopted=False,goal_complete=False,goal_scope_achieved=False,successor_opened=False,primary_deliverable='searchable typed atlas',opening_event_count=len(events),opening_prefix={k:ledger[k] for k in ('bytes','sha256')},carried_commitment_ids=scope['carried_commitment_ids'],must_attempt_commitment_ids=scope['must_attempt_commitment_ids'],execution_batches=scope['execution_batches'],inherited_complete_scope=old['commitment_scope'],question_storage='pinned-complete-records-with-exact-core-projection',question_resolution='Use opening_helper_v1.resolve_questions(scope) for all historical fields; projected core fields preserve exact registered closure predicates. No historical semantics are replaced by the projection.',questions=[dict({k:q[k] for k in CORE},full_question_ref=semantic_ref(old['commitment_scope'],'/questions/'+str(i)),full_question_canonical_sha256=sha256(encode(q)).hexdigest()) for i,q in enumerate(scope['questions'])],complete_inputs=common,counts=counts,operative_binding_view=scope['operative_binding_view'],local_debt_lifecycle=scope['local_debt_lifecycle'],primary_frontier=portfolio['strongest_successor_frontier'],mathematical_scope=portfolio['mathematical_scope'],campaign_success_criteria=scope['campaign_success_criteria'],campaign_hostile_controls=scope['campaign_hostile_controls'],campaign_nonclaims=scope['campaign_nonclaims'],paper_to_execution_allocation=portfolio['protected_paper_implementation_budget'],required_lanes=portfolio['mandatory_recurrent_lanes'],assignments=lanes,all_current_and_historical_contexts_retained=True,automatic_completion_from_compact_view=False)
    validate_scope(events,compact,raw)
    need(resolve_questions(compact)==scope['questions'],'Lossless question restoration failed')
    try:
        closure_check(events,compact)
    except ValueError as exc:
        need(str(exc).startswith('unattempted commitments:'),'Unexpected premature closure result')
    else:
        raise ValueError('Unexecuted compact scope passed closure')
    compact_ref=save('compact-execution-scope-preview-v1.json',compact)
    capture=save('predecessor-capture-v1.json',dict(schema='Theory390AdvisoryPredecessorCapture-v1',campaign=390,previous_campaign=389,successor_campaign=391,repository_commit=BASE,predecessor_pointer=oldref,complete_predecessor_scope=old['commitment_scope'],actual_predecessor_closure=old['actual_clean_closure'],previous_frontier_manifest=old['frontier_manifest'],ledger_prefix=ledger,ledger_events=2310,counts=counts,inputs=common,current_search=old['operational_search'],current_manual=old['current_manual'],checked_service_prefix=old['checked_source_services'],previous_publication=old['active_publication'],predecessor_root_inputs=roles['inputs'],previous_work_manifest=pin('theory389-work-evidence-manifest-v1.json'),first_work_number=42057,previous_checked_service_count=len(read(old['checked_source_services'])['services']),accepted_discussion_supplements=[],previous_ledger_suffix_events=0,root_adoption_required=True,automatic_promotions=0))
    validation=save('conservation-validation-v1.json',dict(schema='Theory390AdvisoryOpeningConservation-v1',status='PASS-ADVISORY-NOT-OPENED',capture=capture,compact_scope=compact_ref,counts=counts,exact_full_question_resolution=True,exact_literal_parent_completion_predicates=True,exact_live_completed_historical_partition=True,all74_clause_ids_consumed=True,all68_tests_exactly_once=True,all46_literal_source_actions_exactly_once=True,all9_supplemental_source_actions_exactly_once=True,all5307_contexts_pinned=True,official_scope_validate_passed=True,official_closure_rejected_unattempted_scope=True,scope_bytes=compact_ref['bytes'],predecessor_scope_bytes=old['commitment_scope']['bytes'],no_mathematical_execution=True,no_authoritative_mutation=True,automatic_promotions=0))
    return dict(capture=capture,scope=compact_ref,validation=validation,assignments=lanes)

def activation_preview(request_path):
    """Prepare exact destination bytes after root supplies real goal/blind evidence."""
    prepared=prepare(); c=read(prepared['capture']); old=read(c['predecessor_pointer']); request=read(request_path)
    need(request.get('root_adjudicated') is True and request.get('automatic_promotions')==0,'Root opening decision required')
    for key in ('goal','blind_seal','blind_adjudication','mathematical_scope','baseline_observation'):
        read(request[key]) if request[key]['path'].endswith('.json') else need(pin(request[key]['path'])==request[key],'Changed opening input')
    need(read(request['goal'])['goal']['status']=='active','Actual active goal receipt required')
    need(request['requested_campaign_count']==5 and request['authorized_campaigns']==[390,391,392,393,394],'Five-campaign authorization differs')
    scope=read(prepared['scope']);scope.update(root_adopted=True,execution_status='active-complete-scope',active_goal=request['goal'],actual_clean_baseline_commit=BASE,mathematical_scope=request['mathematical_scope'],opening_evidence=request)
    scope['assignments']=request['assignments']
    scope['root_routing_adjudication']=request['routing']
    outputs={}
    def stage(destination,value):
        preview=save('activation-preview/'+destination,value);ref=dict(preview,path=destination);outputs[destination]=dict(preview=preview,destination_pin=ref);return ref
    scope_ref=stage('campaign-code/theory390/execution-scope-v1.json',scope)
    baseline=stage('theory390-baseline.json',dict(schema='Theory390CampaignBaseline-v1',campaign=390,repository_commit=BASE,goal=request['goal'],predecessor_capture=prepared['capture'],complete_predecessor_scope=c['complete_predecessor_scope'],actual_predecessor_closure=c['actual_predecessor_closure'],execution_scope=scope_ref,counts=c['counts'],ledger_prefix=c['ledger_prefix'],ledger_events=c['ledger_events'],current_policy=pin('AGENTS.md'),current_search=c['current_search'],current_manual=c['current_manual'],written_atlas=pin('atlas-deltas/theory389/atlas/manifest.json'),written_grammar=pin('atlas-deltas/theory389/grammar-manifest.json'),coordinates=pin('theory389-coordinate-delta.json'),checked_services=c['checked_service_prefix'],root_input_versions=old['root_input_versions'],mathematical_scope=request['mathematical_scope'],blind_seal=request['blind_seal'],blind_adjudication=request['blind_adjudication'],baseline_observation=request['baseline_observation'],protected_effort=semantic_ref(prepared['scope'],'/paper_to_execution_allocation'),automatic_promotions=0))
    frontier=stage('discovery-frontier/manifest-v60.json',dict(schema='ResearchFrontierManifest-v1',version=60,campaign=390,status='active',previous=c['previous_frontier_manifest'],event_log=c['ledger_prefix']['path'],event_prefix=c['ledger_prefix'],event_count=2310,scope=scope_ref,baseline=baseline,counts=c['counts'],root_adjudicated=True,automatic_promotions=0))
    current={k:old[k] for k in ('active_publication','checked_source_services','current_manual','operational_search','current_validation','current_trajectory','current_receiver_coverage','current_local_debt_lifecycle','current_residual_handoff','root_input_versions')}
    current.update(schema='ResearchFrontierCurrent-v1',active_campaign=390,active_campaign_status='active',active_baseline=baseline,active_execution_scope=scope_ref,active_goal=request['goal'],current_goal=request['goal'],campaign_goal=request['goal'],enclosing_five_campaign_goal=request['goal'],goal_complete=False,goal_scope_achieved=False,campaign_scope_achieved=False,enclosing_goal_still_active=True,requested_campaign_count=5,authorized_campaigns=[390,391,392,393,394],commitment_scope=scope_ref,scope=request['mathematical_scope'],frontier_manifest=frontier,predecessor_pointer=c['predecessor_pointer'],historical_current_fields=c['predecessor_pointer'],current_blind_adjudication=request['blind_adjudication'],protected_effort=baseline['protected_effort'] if 'protected_effort' in baseline else semantic_ref(prepared['scope'],'/paper_to_execution_allocation'),pending_discussion_supplements=[],incorporated_discussion_supplements=[],next_scope_refresh_required=False,next_campaign_opened=False,status='Theory390 active under five sequential campaigns; all inherited mathematical obligations retained by exact pins and compact-scope resolver.',current_opening_precedence='Active baseline and compact scope control execution. Retained publication, coverage, lifecycle, residual and trajectory pins are immutable Theory389 inputs until replaced after root adjudication.',automatic_promotions=0)
    stage('research-frontier-current.json',current)
    return save('activation-preview-manifest-v1.json',dict(schema='Theory390ActivationPreview-v1',request=pin(request_path),outputs=outputs,authoritative_writes_performed=False,root_review_and_install_required=True,automatic_promotions=0))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=['prepare','preview'])
    parser.add_argument('--request')
    args=parser.parse_args()
    need(args.command!='preview' or args.request,'preview requires --request with real root evidence')
    print(json.dumps(prepare() if args.command=='prepare' else activation_preview(args.request),indent=2))
