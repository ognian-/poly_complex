#!/usr/bin/env python3
"""Future installed current368 operator. Inactive without exact root readiness.

Import-time work is stdlib and existing pure receipt helpers only. One actual
owner serves15 Source cases and the actual public coordinate function. Grammar
and info use installed public CLI parser/functions, never a claimed subprocess.
No native execution, publication, owner reseal or patch is provided.
"""
from copy import deepcopy
from hashlib import sha256
import argparse
import gc
import importlib
import importlib.util
import json
from pathlib import Path
import sqlite3
import sys
import time

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
GOAL = OWN/'root-installed-operator-expected-v3.json'
GOAL_SHA = '3a33bd6e480212fa506699c441f26c7a0c74c51df0a60188be937feb014b287d'
OUTPUT = OWN/'current-runtime-output-v1'/'operator'


def pure_helper(name, filename):
    spec=importlib.util.spec_from_file_location(name, OWN/filename)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


#These files have only pure/stdlib top-level imports. No owner is constructed.
CONTROLS=pure_helper('root_current_owner_controls_operator', 'root_current_owner_controls_v2.py')
COMMON=pure_helper('current_watch_common_operator', 'current-watch-draft-common-v3.py')
LATE=pure_helper('late_backlog_operator', 'publication-late-backlog-extension-v2.py')
pin=CONTROLS.pin
save=CONTROLS.save
require=COMMON.require


def checked(ref):
    require(isinstance(ref,dict) and pin(ROOT/ref['path'])==ref, 'Changed/missing exact operator input pin')
    return json.loads((ROOT/ref['path']).read_text())


def validate_goal_schema(goal):
    require(goal.get('schema')=='Theory368IndependentInstalledOperatorGoals-v3' and
            goal.get('authorized_by')=='root' and goal.get('automatic_promotions')==0,
            'Independent installed operator scope changed')


def require_ready(ready_path):
    #The existing root closed293/actual-data gate is first; no backend import.
    ready,prior=CONTROLS.require_ready(ready_path)
    require(pin(GOAL)['sha256']==GOAL_SHA, 'Changed independent installed operator goals')
    goal=json.loads(GOAL.read_text())
    validate_goal_schema(goal)
    require(ready.get('installed_operator_goals')==pin(GOAL) and
            ready.get('operator_driver')==pin(Path(__file__).resolve()) and
            ready.get('operator_execution_authorized') is True and
            ready.get('root_materialization_and_code_seal_reviewed') is True,
            'Exact goal/driver and root materialization/code execution seal required')
    require(goal['prior_root_runtime_goals']==pin(CONTROLS.GOAL) and
            goal['root_mathematics']==prior['adjudication'], 'Independent scope ancestry changed')
    for key in ('prior_root_runtime_goals','previous_expected_goals','root_mathematics','supplement_descriptor','late_descriptor','late_question_admission'):
        checked(goal[key])
    cfg=checked(ready['configuration']); publication=checked(ready['publication'])
    require(ready['configuration']['path']==goal['explicit_configuration'] and
            cfg['backend']==goal['actual_backend'] and cfg['data']==prior['actual_current_data'] and
            cfg.get('current_context_publication')=='theory368-publication.json' and cfg.get('automatic_promotions')==0,
            'Installed explicit current368 backend/data configuration required')
    require(publication.get('status')=='PASS' and publication.get('adjudicated_by')=='root' and
            publication.get('actual_append_only_publication_completed') is True and
            publication.get('root_scientific_adjudication')==goal['root_mathematics'] and
            publication.get('published_component_count')==44 and publication.get('automatic_promotions')==0,
            'Actual root44 publication receipt required before operator')
    supplement_binding=publication.get('actual_supplement_bindings',{})
    require(supplement_binding.get('descriptor')==goal['supplement_descriptor'] and
            supplement_binding.get('complete_publication_with_supplement_verified') is True,
            'Actual complete supplemental publication required')
    supplement_review=checked(supplement_binding['root_supplement_adjudication'])
    require(supplement_review.get('adjudicated_by')=='root' and supplement_review.get('automatic_promotions')==0 and
            supplement_review.get('descriptor')==goal['supplement_descriptor'], 'Actual supplement root seal differs')
    late_binding=publication.get('actual_late_backlog_bindings',{})
    require(late_binding.get('descriptor')==goal['late_descriptor'] and
            late_binding.get('root_question_admission')==goal['late_question_admission'] and
            late_binding.get('complete_publication_with_late_backlog_verified') is True,
            'Actual complete late pending backlog publication required')
    late_descriptor=checked(goal['late_descriptor'])
    late_admission=checked(goal['late_question_admission'])
    LATE.validate_admission(late_descriptor,goal['late_descriptor'],late_admission,
                            goal['late_question_admission'],lambda path:(ROOT/path).read_bytes())
    late_backlog=checked(late_binding['backlog'])
    canonical_publication=json.loads((ROOT/'theory368-publication.json').read_text())
    require(late_binding['backlog']['path']=='theory368-late-discovery-backlog-v1.json' and
            canonical_publication.get('late_discovery_publication')==late_binding['backlog'] and
            late_backlog.get('descriptor')==goal['late_descriptor'] and
            late_backlog.get('root_admission')==goal['late_question_admission'] and
            late_backlog.get('questions')==late_descriptor['questions'] and
            late_backlog.get('automatic_promotions')==late_backlog.get('new_native_ports')==late_backlog.get('new_scientific_results')==0,
            'Actual canonical late backlog/descriptor/admission bytes differ')
    previous=checked(goal['previous_expected_goals'])
    require(goal['query_cases'][:12]==previous['query_cases'], 'Original12 operator cases changed')
    required=set(prior['actual_current_data'].values())|{
        goal['explicit_configuration'], 'apoly/theory368_live_search_current.py',
        'apoly/theory368_current_source.py', 'apoly/theory368_source.py', 'apoly/theory368_search.py',
        'theory368-search-revision-dependencies.json','theory368-search-data-dependencies-v1.json',
        'theory368-metadata-family-map-v1.json','theory368-external-sourcecards-v1.json',
        'theory368-mechanism-contracts-v1.json','theory368-question-context-v1.json',
        'theory368-question-context-v1-primary.json','theory368-source-reopening-supplement-v2.json',
        'theory368-publication.json','theory368-late-discovery-backlog-v1.json',
        'theory368-question-context-source-reopening-v2.json',
        'atlas-deltas/theory368/atlas/source-reopening-manifest-v2.json',
        'theory368-publication-source-reopening-v2.json','theory368-late-discovery-history-routing-qualification-v1.json',
        'campaign-code/theory368/postchange/publication-late-backlog-extension-v2.py'}
    require(required <= {r['path'] for r in ready['pins']}, 'Complete installed data/code readiness pins required')
    public_spec=checked(ready['public_metadata_definitions'])
    require(COMMON.definition_spec()==public_spec, 'Reviewed watch public metadata definitions changed')
    contexts=json.loads((ROOT/'theory368-question-context-v1.json').read_text())
    primary=json.loads((ROOT/'theory368-question-context-v1-primary.json').read_text())
    supplement=json.loads((ROOT/'theory368-source-reopening-supplement-v2.json').read_text())
    require(len(contexts['rows'])==len(primary['rows'])==63 and contexts['rows']==primary['rows'] and
            contexts['counts']['total_contexts']==1035 and primary['counts']['total_contexts']==987,
            'Exact primary63/current1035 context inventory changed')
    require(len(supplement['questions'])==4 and
            sum(len(q['parent_bindings']) for q in supplement['questions'])==32 and
            all(q.get('authority_class')=='pending-research-question' and q.get('full_parent_closed') is False and
                q.get('new_native_ports')==0 for q in supplement['questions']), 'Complete4 pending/32 binding supplement required')
    cards=json.loads((ROOT/'theory368-external-sourcecards-v1.json').read_text())['cards']
    old_cards=json.loads((ROOT/'theory367-external-sourcecards-v1.json').read_text())['cards']
    contracts=json.loads((ROOT/'theory368-mechanism-contracts-v1.json').read_text())['contracts']
    old_contracts=json.loads((ROOT/'theory367-mechanism-contracts-v1.json').read_text())['contracts']
    require(len(cards)==38 and len(old_cards)==15 and cards[:15]==old_cards and
            len(contracts)==76 and len(old_contracts)==32 and contracts[:32]==old_contracts,
            'Actual old15 source/old32 contract payload prefixes changed')
    require(contexts.get('late_discovery_backlog')==late_binding['backlog'] and
            contexts.get('late_discovery_questions')==late_descriptor['questions'] and
            len(contexts['late_discovery_questions'])==3 and
            sum(len(q['parent_bindings']) for q in contexts['late_discovery_questions'])==16,
            'Actual canonical1035 late3/16 operative pending backlog changed')
    require(goal['query_case_count']==len(goal['query_cases'])==15 and
            len({q['identity'] for q in goal['query_cases']})==15,
            'Exact independent15-case inventory changed')
    forbidden=[n for n in sys.modules if n.startswith(('theory368_live_search_current','theory368_current_source',
            'theory323_source','theory323_cache','theory253_global_index','persistent_federated_atlas'))]
    require(not forbidden, 'Source/backend/index module imported before readiness: '+repr(forbidden))
    require(OUTPUT.is_dir() and not any(OUTPUT.iterdir()), 'Fresh precreated append-only operator output route required')
    return ready,goal,cfg,public_spec


def write_output(filename,value):
    path=OUTPUT/filename
    save(path,value)
    return pin(path)


def check_result(case,result,owner,physical_refs):
    require(isinstance(result,dict), 'Source result missing')
    boundary=result['continuation_authority_boundary']
    require(boundary['native_rules']==427 and boundary['native_interfaces']==439 and
            boundary['new_native_rules']==boundary['new_native_interfaces']==boundary['automatic_promotions']==0 and
            boundary['native_input_inferred'] is False, 'Source/native authority changed')
    portfolio=result['reviewed_metadata_families']
    rows=portfolio['full_scored_metadata'];trace=portfolio['selection_trace']
    require(len(rows)==len(trace)==portfolio['visibility']['eligible_raw_count'], 'Eligible metadata pool or sibling trace truncated')
    ids=[r['source_record']['id'] for r in rows]
    require(len(set(ids))==len(ids) and [r['lexical']['raw_rank'] for r in rows]==list(range(1,len(rows)+1)) and
            [r['id'] for r in trace]==ids, 'Full score/rank/order changed')
    actual_index=owner._eager.metadata
    require(owner.source.family_portfolio.index is actual_index and
            portfolio['source_index_digest']==owner.source.family_portfolio._index_digest,
            'Actual family/index object or stored family digest differs')
    for row in rows:
        require(row['source_record']==actual_index.rows[row['source_record']['id']] and
                row['family_is_mathematical_equivalence'] is False and row['automatic_promotions']==0,
                'Metadata source bytes/family authority changed')
        source=row['source_record']['source']; path=source['path']
        if path not in physical_refs:
            physical_refs[path]=pin(ROOT/path)
        require(physical_refs[path]['sha256']==source['sha256'], 'Physical complete-metadata source pin changed: '+path)
    #Check the installed result's declared cap without re-running/reranking it.
    expected_groups={};expected_selected=[]
    for row in rows:
        fid=row['display_family_id'];siblings=expected_groups.setdefault(fid,[])
        if not siblings and len(expected_selected)<4: expected_selected.append(row)
        siblings.append(row['source_record']['id'])
    require(portfolio['display_groups']==expected_groups and
            portfolio['discovery_portfolio']==expected_selected and len(expected_selected)<=4 and
            portfolio['policy']['preserve_top1'] is True and
            (not rows or expected_selected[0]['source_record']['id']==rows[0]['source_record']['id']),
            'Exact family cap4/group order/top1 changed')
    contracts=result['reviewed_portable_native_contracts']
    require(len(contracts['full_contract_inventory']['contracts'])==76 and
            contracts['semantic_execution'] is False and contracts['written_recipes_are_native_ports'] is False,
            'Written contracts cast to native execution')
    late_diagnostics={}
    kind=case['expect']
    if kind=='explicit-versioned-source-card':
        external=result['reviewed_external_source_candidates']
        require(external.get('matching')=='explicit versioned source identifier' and
                any(card['paper_id']==case['question'] for card in external['portfolio']), 'Exact new versioned paper address missing')
    elif kind=='exact-one-supplemental-question-address':
        found=result['retained_supplemental_question_context']['questions']
        require(len(found)==1 and found[0]['id']==case['expected_question_id'], 'Supplemental address did not select exact one question')
    elif kind=='exact-original-parent-context':
        found=result['retained_question_context']['rows']
        require(len(found)==1 and found[0]['commitment_id']==case['expected_commitment_id'], 'Exact original parent not retained')
    elif kind=='exact-late-question-in-full-scored-metadata':
        qid=case['expected_question_id']
        found=[row for row in rows if row['source_record']['id']==qid]
        require(len(found)==1 and case['supplemental_attachment_expected'] is False and
                result['retained_supplemental_question_context']['questions']==[],
                'Exact late question absent from full pool or wrongly attached as supplemental context')
        #Metadata remains unchanged. Read its actual physical atlas payload
        #through existing handle/load to check pending authority and provenance.
        global_index=owner._eager.global_index
        payload=global_index.load(global_index.handle(qid))
        require(payload['id']==qid and payload.get('authority_class')=='pending-research-question' and
                payload.get('semantic_executable') is False and payload.get('executor') is None and
                payload.get('full_parent_closed') is False and payload.get('automatic_promotions')==0,
                'Late physical atlas payload has promoted authority')
        original=COMMON.verify_record(payload['full_question'])
        require(original['id']==qid and original.get('status')=='pending' and
                original.get('authority_class')=='pending-research-question' and
                original.get('new_native_ports')==original.get('automatic_promotions')==0 and
                original.get('semantic_executable') is False and original.get('full_parent_closed') is False and
                payload['evidence']==payload['full_question']['manifest'] and
                payload['root_admission']['path']=='campaign-code/theory368/postchange/root-late-discovery-question-admission-v2.json' and
                payload['guards']==[k+': '+v for k,v in sorted(original['guards'].items())],
                'Late literal pending/full-question/guards/zero-port provenance differs')
        late_diagnostics={'late_exact_id_in_full_pool':qid,'late_raw_rank':found[0]['lexical']['raw_rank'],
            'late_displayed_under_cap4':qid in [r['source_record']['id'] for r in expected_selected],
            'late_physical_payload':payload,'late_original_pending_question':original,
            'source_supplemental_attachment':False,'cap4_and_top1_preserved':True}
    elif kind=='empty-supplemental-context':
        require(result['retained_supplemental_question_context']['questions']==[], 'Unmatched supplement address inferred context')
    else: require(kind=='current368-source-and-zero-native', 'Unknown independently declared successful case')
    return {'full_metadata_count':len(rows),'actual_index_rows':len(actual_index.rows),
            'family_index_digest_ascii':portfolio['source_index_digest'],'physical_source_count':len(physical_refs),
            'raw_scores_order_and_siblings_preserved':True,'mathematical_equivalence_inferred':False,'family_cap4_and_top1_preserved':True,**late_diagnostics}


def closed_external_pin(path):
    path=Path(path)
    require(path.is_absolute() and path.resolve()==path and path.is_file() and not path.is_symlink(),
            'Nonliteral existing closed warm-cache route')
    ref={'path':str(path),'bytes':path.stat().st_size,'sha256':COMMON.file_sha(path)}
    COMMON.verify_external(ref)
    return ref


def run(ready_path):
    ready,goal,cfg,public_spec=require_ready(ready_path)
    freeze=write_output('freeze.json',{'schema':'Theory368InstalledOperatorFreeze-v2','goal':pin(GOAL),
        'driver':pin(Path(__file__).resolve()),'readiness':pin(Path(ready_path).resolve()),
        'configuration':ready['configuration'],'publication':ready['publication'],'old_complete_Source293':ready['full_source293'],
        'query_cases':goal['query_cases'],'started_utc':COMMON.now(),'native_checker_budget':0,'automatic_promotions':0})
    owner=None;atlas=None; constructor_completed=False; actual_closed=False
    requests=[]; cli_records=[]; physical_refs={}; initial=final=ascii_initial=ascii_final=None
    cache_routes=None;warm=None;failure=None;initialization_seconds=close_seconds=None
    observed_native_rules=observed_native_interfaces=None
    begin=time.perf_counter()
    try:
        #Only now can installed backend/Source/public CLI definitions be imported.
        sys.path.insert(0,str(ROOT/'apoly'))
        backend=importlib.import_module(goal['actual_backend'])
        cli=importlib.import_module('theory368_search')
        public=COMMON.activate_public_metadata(public_spec)
        start=time.perf_counter()
        owner=backend.AtlasObjectBoundSearch(use_catalogue=False,config=deepcopy(cfg['data']))
        initialization_seconds=time.perf_counter()-start
        constructor_completed=True
        atlas=owner._eager.global_index.atlas
        owner.verify()
        observed_native_rules=len(owner.native._rules);observed_native_interfaces=len(owner.native._interfaces)
        require(observed_native_rules==427 and observed_native_interfaces==439, 'Native declarations changed')
        index=owner._eager.metadata; family=owner.source.family_portfolio
        require(family.index is index, 'Two actual metadata receivers differ')
        initial=public['seal'](index)
        ascii_initial=backend.current_source._index_identity(index)
        require(ascii_initial==family._index_digest, 'Installed family ASCII seal differs')
        atlas=owner._eager.global_index.atlas
        cache_module=sys.modules['theory323_cache']
        cache_routes={'database':Path(atlas.cache_path),
            'entry_owner':Path(atlas.cache_path).parent/cache_module.ENTRY_OWNER,
            'cache_owner':Path(atlas.manager.root)/cache_module.ROOT_OWNER,
            'lease':Path(atlas.cache_path).parent/cache_module.ENTRY_LOCK,
            'root_digest':atlas.root_digest}
        require(atlas.root_digest==pin(ROOT/cfg['data']['atlas'])['sha256'] and
                Path(atlas.cache_path).parent==Path(atlas.manager.root)/atlas.root_digest,
                'Actual initialized atlas/cache route differs')
        for case in goal['query_cases']:
            start=time.perf_counter();result=None;error=None;branch='returned-full-current-portfolio'
            called=False;case_failure=None;verification_error=None
            try:
                source_query=owner.source.query
                called=True
                result=source_query(case['question'],limit=4)
            except BaseException as exc:
                error={'type':type(exc).__name__,'message':str(exc)}
            query_seconds=time.perf_counter()-start
            verify_start=time.perf_counter()
            try: owner.verify()
            except BaseException as exc:
                verification_error={'type':type(exc).__name__,'message':str(exc)}
            verification_seconds=time.perf_counter()-verify_start
            healthy=not owner._failed and not getattr(owner._snapshot,'_poisoned',False)
            diagnostics={}
            try:
                require(called and verification_error is None and healthy,
                        'Ordinary Source query call/verification failed or poisoned owner: '+repr(verification_error))
                if case['expect']=='bounded-literal-rejection-before-attachment':
                    require(result is None and error is not None and error['type']=='ValueError' and
                            error['message']==case['expected_error'], 'Expected exact bounded literal rejection missing')
                    error['bounded_literal_intent_rejection']=True
                    branch='bounded-literal-intent-rejection'
                    diagnostics={'owner_verified_after_rejection':True,'owner_healthy_after_rejection':True}
                else:
                    require(error is None,'Unexpected actual Source error: '+repr(error))
                    diagnostics=check_result(case,result,owner,physical_refs)
            except BaseException as exc:
                case_failure={'type':type(exc).__name__,'message':str(exc)}
                if error is not None: branch='unexpected-error'
            status='PASS' if case_failure is None else 'FAIL'
            captured=called and branch!='unexpected-error'
            raw=write_output('case-'+case['identity']+'-raw.json',{'status':status,'request_id':case['identity'],
                'frozen_case':case,'actual_public_source_call':called,'source_query_branch_captured':captured,
                'actual_query':result,'error':error,'branch':branch,'query_seconds':query_seconds,
                'post_query_verification_seconds':verification_seconds,'diagnostics':diagnostics,
                'validation_failure':case_failure,'post_query_verification_error':verification_error,
                'automatic_promotions':0,'native_checker_calls':0})
            query_receipt=write_output('case-'+case['identity']+'-receipt.json',{'status':status,
                'request_id':case['identity'],'raw':raw,'branch':branch,'source_query_branch_captured':captured,
                'query_seconds':query_seconds,'verification_seconds':verification_seconds,
                'automatic_promotions':0,'native_checker_calls':0})
            requests.append({'request_id':case['identity'],'branch':branch,'raw':raw,'query_receipt':query_receipt,
                             'actual_public_source_call':called,'source_query_branch_captured':captured})
            if case_failure is not None:
                raise ValueError('Actual case failed; raw result retained: '+repr(case_failure))
        #Use the installed parser and functions, preserving the single owner.
        for command,selector in [('coordinates',['--id',goal['coordinate_recipe']['id']]),
                                 ('grammar',['--name',goal['grammar_recipe']['name']]),('info',[])]:
            argv=['--config',str(ROOT/goal['explicit_configuration']),command,*selector]
            parsed=cli.parser().parse_args(argv)
            start=time.perf_counter();response=None;cli_failure=None;function_called=False
            try:
                cli_cfg,_=cli.load_config(parsed.config)
                require(cli_cfg==cfg,'Actual CLI load_config differs from root configuration')
                if command=='coordinates':
                    owner.verify();function_called=True;response=cli.coordinates(parsed,owner)
                else:
                    function_called=True;response=cli.dispatch(parsed,cfg)
                response=cli.attach_declaration_cautions(response,parsed,cfg)
                if command=='info':
                    require(response['backend']==goal['actual_backend'] and response['data']==cfg['data'] and
                            response['default_execution'] is False,'CLI info literal pair/authority differs')
                else:
                    require(response['matched_before_cap']==len(response['matches'])==1,'Exact CLI recipe did not yield one record')
                    declaration=response['matches'][0]['declaration']
                    if command=='grammar': require(declaration['semantic_executable'] is False and declaration['executor'] is None,
                            'Written grammar declaration cast to execution')
                    else: require(declaration['id']==goal['coordinate_recipe']['id'], 'Wrong actual coordinate selected')
            except BaseException as exc:
                cli_failure={'type':type(exc).__name__,'message':str(exc)}
            elapsed=time.perf_counter()-start
            raw=write_output('cli-'+command+'-raw.json',{'status':'PASS' if cli_failure is None else 'FAIL',
                'argv':argv,'actual_public_parser_functions':True,'operation_function_called':function_called,
                'subprocess_executed':False,'reused_actual_owner':command=='coordinates','new_owner_instantiations':0,
                'result':response,'failure':cli_failure,'seconds':elapsed,'automatic_promotions':0,'native_checker_calls':0})
            cli_records.append({'command':command,'raw':raw,'authority':'installed public parser/functions in same root process; no CLI subprocess'})
            if cli_failure is not None:
                raise ValueError('Actual CLI public function recipe failed; raw retained: '+repr(cli_failure))
        owner.verify();final=public['seal'](index)
        ascii_final=backend.current_source._index_identity(index)
        require(initial==final and ascii_initial==ascii_final==family._index_digest,
                'Complete index/family seal changed in its own convention')
        for ref in physical_refs.values(): require(pin(ROOT/ref['path'])==ref,'Physical metadata source changed before close')
    except BaseException as exc:
        failure={'type':type(exc).__name__,'message':str(exc)}
    finally:
        if owner is not None:
            start=time.perf_counter()
            try:
                owner.close()
                close_seconds=time.perf_counter()-start
                closed_atlas=atlas if atlas is not None else owner._eager.global_index.atlas
                try: closed_atlas.connection.execute('SELECT 1')
                except sqlite3.ProgrammingError: actual_closed=True
                else: require(False,'Actual managed connection remains open after owner close')
            except BaseException as exc:
                actual_closed=False
                failure={'type':type(exc).__name__,'message':str(exc),'during':'owner close'}
            owner=None
        gc.collect()
    if failure is None:
        try:
            require(actual_closed and constructor_completed,'Actual initialized owner did not close')
            warm={'root_digest':cache_routes['root_digest'],**{
                key:closed_external_pin(cache_routes[key]) for key in ('database','entry_owner','cache_owner','lease')}}
        except BaseException as exc: failure={'type':type(exc).__name__,'message':str(exc),'during':'closed cache witness'}
    passed=failure is None and len(requests)==len(goal['query_cases']) and len(cli_records)==3
    receipt={'schema':'Theory368ActualInstalledClosedOperator-v2','status':'PASS' if passed else 'FAIL',
        'failure':failure,'actual_backend':goal['actual_backend'],'configuration':ready['configuration'],
        'publication':ready['publication'],'root_scientific_adjudication':goal['root_mathematics'],
        'old_complete_Source293':ready['full_source293'],'goal':pin(GOAL),'driver':pin(Path(__file__).resolve()),
        'freeze':freeze,'request_count':len(requests),'requests':requests,'CLI_public_function_recipes':cli_records,
        'pending_request_ids':[q['identity'] for q in goal['query_cases'] if q['identity'] not in {r['request_id'] for r in requests}],
        'unexpected_error_branches':[] if passed else [failure], 'uncaptured_branches':0 if passed else len(goal['query_cases'])-len(requests),
        'actual_instance_closed':actual_closed,'all_actual_owners_closed':actual_closed,
        'owner_constructor_completed':constructor_completed,'Source_owner_instances':int(constructor_completed),
        'actual_source_query_attempts':sum(r['actual_public_source_call'] for r in requests),
        'complete_metadata_index_digest':final if passed else None,
        'initial_complete_index_digest':initial,'final_complete_index_digest':final,'complete_index_hashes_run':2 if final else int(initial is not None),
        'initial_family_index_digest_ascii':ascii_initial,'final_family_index_digest_ascii':ascii_final,
        'encoding_qualification':goal['encoding_qualification'],'existing_closed_warm_cache':warm,
        'actual_physical_metadata_sources':list(physical_refs.values()),'native_rule_count':observed_native_rules,
        'native_interface_count':observed_native_interfaces,'native_checker_calls':0,'native_constructor_calls':0,
        'initialization_seconds':initialization_seconds,'close_seconds':close_seconds,'elapsed_seconds':time.perf_counter()-begin,
        'automatic_promotions':0,'first_origin_evidence':False,'selected_full_Source_is_later_feedback':True,
        'hostile_controls_completed':False,'default_routing_change_authorized':False}
    rp=write_output('receipt.json' if passed else 'failure.json',receipt)
    if passed:
        preliminary={'schema':'Theory368PreliminaryActualInstalledSearchChecks-v2','status':'PASS',
            'actual_installed_search_checks_completed':True,'actual_backend':goal['actual_backend'],
            'configuration':ready['configuration'],'publication':ready['publication'],
            'root_scientific_adjudication':goal['root_mathematics'],'native_rule_count':427,'native_interface_count':439,
            'complete_index_digest':final,'operator':rp,'evidence':[rp,freeze,*[r['raw'] for r in requests],*[r['raw'] for r in cli_records]],
            'automatic_promotions':0,'hostile_controls_completed':False,'final_root_installed_receipt_still_required':True,
            'default_activation_authorized':False}
        write_output('installed-search-checks-preliminary.json',preliminary)
    print(json.dumps({'status':receipt['status'],'receipt':rp,'actual_queries':len(requests)},sort_keys=True),flush=True)
    return 0 if passed else 1


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ready',required=True)
    args=parser.parse_args()
    try: raise SystemExit(run(args.ready))
    except (ValueError,KeyError,OSError) as exc:
        print(json.dumps({'status':'refused-before-run','type':type(exc).__name__,'reason':str(exc),
                          'automatic_promotions':0},sort_keys=True),file=sys.stderr)
        raise SystemExit(2)
