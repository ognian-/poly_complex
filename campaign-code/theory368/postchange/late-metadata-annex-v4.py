"""Inactive19-query late metadata adapter, separate from the original373 run.

Uses exact reviewed public AST and an existing closed read-only SQLite cache.
No Source/repository-index imports, cache rebuild/adoption, or atlas mutation.
"""
from pathlib import Path
from collections import Counter
from copy import deepcopy
from types import SimpleNamespace
import argparse
import fcntl
import gzip
import json
import os
import runpy
import sys
import time

sys.dont_write_bytecode=True
C=runpy.run_path(str(Path(__file__).with_name('current-watch-draft-common-v3.py')))
ROOT,OWN=C['ROOT'],C['OWN']
OUTPUT=OWN/'late-watch-output-v1'
EXPECTED=OWN/'root-late-metadata-annex-expected-v1.json'
EXPECTED_SHA='27afaa394573a2f60b2571cbac0d048e8cbfb5d4520567b8f800f818204f98d1'
read,pin,require,verify,pinned=[C[n] for n in ['read','pin','require','verify','pinned']]

def inventory():
    require(pin(EXPECTED)['sha256']==EXPECTED_SHA,'Independent root annex goals changed')
    goals=read(EXPECTED)
    require(goals.get('schema')=='Theory368IndependentLateMetadataAnnexGoals-v1' and
            goals.get('authorized_by')=='root' and goals.get('automatic_promotions')==0 and
            goals.get('request_count')==19 and goals.get('required_original_watch_requests')==373 and
            goals.get('display_cap')==4 and goals.get('native_checker_budget')==0 and
            goals.get('actual_execution_authorized') is False,'Changed frozen inactive annex goals')
    descriptor,admission=pinned(goals['descriptor']),pinned(goals['question_admission'])
    require(descriptor.get('adjudicated_by')=='root' and admission.get('adjudicated_by')=='root' and
            descriptor.get('automatic_promotions')==admission.get('automatic_promotions')==0 and
            admission.get('descriptor')==goals['descriptor'] and
            admission.get('admission_kind')=='persistent-pending-questions-only','Exact pending question admission required')
    ascii_digest=lambda obj:C['sha256'](json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()).hexdigest()
    questions=descriptor['questions']
    require(len(questions)==3 and sum(len(q['parent_bindings']) for q in questions)==16 and
            admission.get('accepted_lead_digests')=={q['id']:ascii_digest(q) for q in questions} and
            admission.get('accepted_lead_digests_utf8')=={q['id']:C['digest'](q) for q in questions},
            'Exact three late questions/16bindings changed')
    rebuilt=[]
    for qi,q in enumerate(questions):
        require(q.get('authority_class')=='pending-research-question' and q.get('semantic_executable') is False,
                'Late question cannot become a construction')
        rebuilt.append(dict(request_id=q['id']+'.direction',direction_id=q['id'],kind='late-direction',
            query=q['question'],context_pointer='/questions/'+str(qi),target_parents=[b['commitment_id'] for b in q['parent_bindings']]))
        for bi,b in enumerate(q['parent_bindings']):
            rebuilt.append(dict(request_id=q['id']+'.binding.'+b['commitment_id'],direction_id=q['id'],kind='late-binding',
                query=b['original_question']+' '+b['receiver_interpretation']+' '+b['next_probe'],
                context_pointer='/questions/'+str(qi)+'/parent_bindings/'+str(bi),target_parents=[b['commitment_id']]))
    require(goals['requests']==rebuilt and len({r['request_id'] for r in rebuilt})==19,
            'Independent19 request/query/pointer/parent mapping differs from exact root descriptor')
    requests=[]
    for row in rebuilt:
        obj=C['pointer'](descriptor,row['context_pointer'])
        req={**row,'identity':row['request_id'],'full_context':C['record_ref'](goals['descriptor'],row['context_pointer'],obj),
             'automatic_promotions':0,'limit_per_arm':4,'native_checker_budget':0,'actual_query_executed':False}
        require(all(ch.isalnum() or ch in '.-_' for ch in req['identity']),'Unsafe query output identity')
        requests.append(req)
    return goals,descriptor,admission,requests

def output_write(relative,value):
    path=OUTPUT/relative
    require(path.resolve().is_relative_to(OUTPUT) and path.parent.is_dir(),'Unprepared/escaping annex route')
    raw=json.dumps(value,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False).encode()+b'\n'
    with path.open('xb') as stream:stream.write(gzip.compress(raw,mtime=0) if path.suffix=='.gz' else raw)
    return pin(path)

def basic_ready(ready_path):
    ready=read(ready_path)
    require(ready.get('schema')=='Theory368LateMetadataAnnexReady-v1' and ready.get('authorized_by')=='/root' and
            ready.get('automatic_promotions')==0 and all(ready.get(k) is True for k in
            ['root_reviewed','exact_function_AST_closure_reviewed','current_closed_owner_and_cache_witnesses_reviewed','annex_execution_authorized']),
            'Actual root annex execution seal missing')
    require(ready.get('runner')==pin(__file__) and ready.get('common')==pin(OWN/'current-watch-draft-common-v3.py') and
            ready.get('goals')==pin(EXPECTED),'Root seal code/goals pins differ')
    require(all((OUTPUT/'queries'/kind).is_dir() for kind in ['late-direction','late-binding']) and
            not any((OUTPUT/n).exists() for n in ['freeze.json','receipt.json','failure.json']),
            'Unprepared or permanently occupied annex run')
    return ready

def check_prior_watch(watch,inputs,expected_digest):
    require(watch.get('schema')=='Theory368ActualPostpublicationMetadataReceipt-v1' and watch.get('status')=='PASS' and
            watch.get('automatic_promotions')==0 and watch.get('total_request_count')==watch.get('completed_requests')==watch.get('request_count')==373 and
            watch.get('original_request_count')==293 and watch.get('root_scientific_request_count')==44 and
            watch.get('additional_request_count')==36 and watch.get('supplement_bound_parent_query_count')==32 and
            len(watch.get('requests',[]))==373 and len({r['request_id'] for r in watch['requests']})==373 and
            not watch.get('pending_request_ids') and not watch.get('unexpected_error_branches') and
            watch.get('uncaptured_branches')==0 and watch.get('failure') is None and
            watch.get('complete_index_hashes_run')==2 and watch.get('initial_complete_index_digest')==watch.get('final_complete_index_digest')==expected_digest and
            watch.get('all_referenced_context_pins_reverified') is True and
            watch.get('referenced_context_pin_checks_at_end')==watch.get('referenced_context_pin_count') and
            watch.get('standalone_public_metadata_query_calls')==watch.get('standalone_public_metadata_query_returns')==373 and
            watch.get('full_Source_calls')==watch.get('native_checker_calls')==watch.get('native_constructor_calls')==0,
            'Actual complete373 PASS with exact unchanged UTF8 index seal required')
    for field,priorfield in [('configuration','configuration'),('publication','publication'),('installed_search','installed_search'),
                            ('closed_current_operator','prior_closed_current_operator')]:
        require(watch.get(priorfield)==inputs.get(field),'Annex and373 actual binding differs: '+field)

def check_prior_provenance(watch, prior_plan, prior_inventory, prior_freeze, prior_ready, inputs, ready, goals):
    require(prior_plan.get('schema')=='Theory368PostpublicationMetadataExecutionPlan-v1' and
            prior_plan.get('automatic_promotions')==0 and prior_plan.get('total_request_count')==prior_plan.get('query_limit')==373 and
            prior_plan.get('display_cap')==4 and prior_plan.get('native_checker_budget')==0 and
            prior_plan.get('actual_inputs')==ready['current_watch_inputs'] and
            prior_plan.get('public_definition_spec')==ready['public_definition_spec'] and
            prior_plan.get('family_map')==ready['family_map'] and
            prior_plan.get('canonical_data_pins')==ready['canonical_data_pins'],
            'Actual373 frozen plan/data/AST/display budget differs from annex')
    require(prior_inventory.get('schema')=='Theory368PostpublicationMetadataQuestionInventory-v1' and
            prior_inventory.get('automatic_promotions')==0 and prior_inventory.get('planned_total_request_count')==373 and
            prior_inventory.get('original_request_count')==293 and prior_inventory.get('root_scientific_request_count')==44 and
            prior_inventory.get('additional_request_count')==36 and len(prior_inventory.get('requests',[]))==373,
            'Exact373 frozen inventory required')
    expected=prior_inventory['requests']; actual=watch['requests']
    require([r['request_id'] for r in actual]==[r['request_id'] for r in expected] and
            all(r.get('frozen_request_sha256')==C['digest'](e) for r,e in zip(actual,expected)),
            'Actual373 capture order/IDs/exact frozen request hashes differ')
    require(prior_freeze.get('schema')=='Theory368PostpublicationMetadataFreeze-v1' and
            prior_freeze.get('automatic_promotions')==0 and prior_freeze.get('plan')==watch['plan'] and
            prior_freeze.get('inventory')==prior_plan['inventory'] and prior_freeze.get('planned_query_count')==373 and
            prior_freeze.get('configuration')==inputs['configuration'] and prior_freeze.get('publication')==inputs['publication'],
            'Actual373 execution freeze does not bind exact plan/inventory/publication')
    require(prior_ready.get('schema')=='Theory368PostpublicationMetadataReady-v1' and
            prior_ready.get('authorized_by')=='/root' and prior_ready.get('automatic_promotions')==0 and
            prior_ready.get('plan')==watch['plan'] and prior_ready.get('runner')==pin(goals['prior_watcher']) and
            all(prior_ready.get(k) is True for k in ['root_reviewed','exact_function_AST_closure_reviewed',
                'current_closed_owner_and_cache_witnesses_reviewed','arm_execution_authorized']) and
            prior_ready['runner'] in prior_plan.get('code_pins',[]), 'Exact373 root execution seal/code missing')


def actual_gates(ready,goals,descriptor,admission):
    inputs=pinned(ready['current_watch_inputs']); cfg,warm=C['gate_inputs'](inputs)
    expected=ready['expected_complete_metadata_index_digest']
    require(expected==inputs['expected_complete_metadata_index_digest'],'Annex expected index differs from closed current operator')
    watch=pinned(ready['actual373_watch_receipt']);check_prior_watch(watch,inputs,expected)
    prior_plan=pinned(watch['plan']);prior_inventory=pinned(prior_plan['inventory'])
    prior_freeze=pinned(watch['freeze']);prior_ready=pinned(prior_freeze['ready'])
    check_prior_provenance(watch,prior_plan,prior_inventory,prior_freeze,prior_ready,inputs,ready,goals)
    spec=pinned(ready['public_definition_spec'])
    require(spec==C['definition_spec'](),'Exact reviewed public AST closure changed')
    require(ready['canonical_data_pins']==C['data_graph'](cfg) and ready['family_map']==pin(C['FAMILIES']),
            'Complete actual canonical data/family pins changed')
    publication=pinned(inputs['publication']); binding=publication.get('actual_late_backlog_bindings',{})
    require(binding.get('descriptor')==goals['descriptor'] and binding.get('root_question_admission')==goals['question_admission'] and
            binding.get('complete_publication_with_late_backlog_verified') is True,'Actual installed late-backlog publication binding missing')
    backlog=pinned(binding['backlog']); canonical=read('theory368-publication.json')
    context=read('theory368-question-context-v1.json')
    require(backlog.get('questions')==descriptor['questions'] and backlog.get('root_admission')==goals['question_admission'] and
            canonical.get('late_discovery_publication')==binding['backlog'] and
            context.get('late_discovery_backlog')==binding['backlog'] and context.get('late_discovery_questions')==descriptor['questions'] and
            context.get('counts',{}).get('total_contexts')==1035,'Canonical publication/context lacks exact current late questions')
    forbidden=[m for m in sys.modules if 'live_search' in m or m.rsplit('.',1)[-1] in
        {'theory323_source','theory323_source_index','theory323_cache','theory267_retrieval','theory258_search',
         'theory258_lowering','theory253_global_index','persistent_federated_atlas'}]
    require(not forbidden,'Owner/index module imported before actual annex gates')
    return inputs,cfg,warm,spec,watch

def context_pins(ready_path,ready,goals,descriptor,admission,inputs,watch,requests,progress):
    refs={};containers={}
    def collect(obj):
        if isinstance(obj,dict):
            if {'path','bytes','sha256'}<=set(obj):
                p=Path(obj['path'])
                if not p.is_absolute() and '..' not in p.parts:
                    ref={k:deepcopy(obj[k]) for k in ['path','bytes','sha256']}
                    require(p.as_posix()==ref['path'] and (ref['path'] not in refs or refs[ref['path']]==ref),'Conflicting/nonliteral context pin')
                    refs[ref['path']]=ref
            for k,v in obj.items():
                if k!='existing_closed_warm_cache':collect(v)
        elif isinstance(obj,list):
            for v in obj:collect(v)
    collect(pin(ready_path));collect(pin('theory368-question-context-v1.json'));collect(pin('theory368-publication.json'))
    for obj in [ready,goals,descriptor,admission,inputs,watch,requests]:collect(obj)
    #Follow the precise consumed receipt containers; no source PDF or arbitrary
    #repo modules are opened/executed. Existing373 raw pins remain documentary.
    prior_plan=pinned(watch['plan']);prior_freeze=pinned(watch['freeze'])
    collect(prior_plan);collect(prior_freeze);collect(pinned(prior_freeze['ready']))
    collect(pinned(prior_plan['inventory']))
    for ref in [inputs[k] for k in ['configuration','publication','installed_search','closed_current_operator']]:
        if ref['path'] not in containers:containers[ref['path']]=pinned(ref);collect(containers[ref['path']])
    progress['required']=list(refs.values())
    for ref in refs.values():
        verify(ref);progress['start_checks']+=1
    return list(refs.values())

def draft():
    goals,_,_,requests=inventory()
    for kind in ['late-direction','late-binding']:(OUTPUT/'queries'/kind).mkdir(parents=True,exist_ok=True)
    require(not any((OUTPUT/n).exists() for n in ['freeze.json','receipt.json','failure.json']),'Annex output is already occupied')
    result=dict(schema='Theory368InactiveLateMetadataAnnex-v1',runner=pin(__file__),common=pin(OWN/'current-watch-draft-common-v3.py'),
        goals=pin(EXPECTED),descriptor=goals['descriptor'],question_admission=goals['question_admission'],
        existing_public_definition_spec=pin(OWN/'current-watch-draft-public-definitions-v5.json'),
        output_root=str(OUTPUT.relative_to(ROOT)),request_count=len(requests),direction_count=3,parent_binding_count=16,
        actual_execution_authorized=False,actual_metadata_queries=0,full_Source_instances=0,automatic_promotions=0,
        required_root_ready_fields=['runner','common','goals','current_watch_inputs','actual373_watch_receipt','public_definition_spec',
         'canonical_data_pins','family_map','expected_complete_metadata_index_digest','root_reviewed',
         'exact_function_AST_closure_reviewed','current_closed_owner_and_cache_witnesses_reviewed','annex_execution_authorized'])
    p=OWN/'late-metadata-annex-inactive-v4.json'
    with p.open('xb') as stream:stream.write(json.dumps(result,sort_keys=True,indent=2).encode()+b'\n')
    print(dict(status='INACTIVE-NOT-RUN',package=pin(p)))

def run(ready_path):
    ready=basic_ready(ready_path);goals,descriptor,admission,requests=inventory()
    freeze=output_write('freeze.json',dict(schema='Theory368LateMetadataAnnexFreeze-v1',ready=pin(ready_path),goals=pin(EXPECTED),
        started_utc=C['now'](),planned_queries=19,automatic_promotions=0,full_Source_instances=0,
        first_origin_claimed=False,previous373_unchanged=True))
    results=[];failure=None;initial=final=None;hashes=attempts=returns=end_checks=start_checks=0
    required=[];progress=dict(required=[],start_checks=0);external_start=external_end=0
    phase='actual-gates';lease=connection=None;cfg=inputs=warm=None;started=time.perf_counter()
    try:
        inputs,cfg,warm,spec,watch=actual_gates(ready,goals,descriptor,admission)
        phase='entry-physical-pins'
        required=context_pins(ready_path,ready,goals,descriptor,admission,inputs,watch,requests,progress);start_checks=progress['start_checks']
        lease=os.open(warm['lease']['path'],os.O_RDONLY|os.O_NOFOLLOW);fcntl.flock(lease,fcntl.LOCK_SH|fcntl.LOCK_NB)
        phase='closed-warm-cache'
        for key in ['database','entry_owner','cache_owner','lease']:
            C['verify_external'](warm[key]);external_start+=1
        import sqlite3
        connection=sqlite3.connect(Path(warm['database']['path']).as_uri()+'?mode=ro&immutable=1',uri=True)
        connection.execute('PRAGMA query_only=ON')
        require(dict(connection.execute('SELECT key,value FROM persistent_meta')).get('root_digest')==warm['root_digest'],
                'Existing immutable cache root differs')
        phase='reviewed-public-AST-projection'
        public=C['activate_public_metadata'](spec)
        grammar,gh=public['grammar_chain'](ROOT,cfg['data']['grammar']);coordinates,ch=public['coordinate_chain'](ROOT,cfg['data']['coordinates'])
        require(not set(gh)&set(ch),'Grammar/coordinate metadata ID collision');handles={**gh,**ch}
        projection=SimpleNamespace(atlas=SimpleNamespace(connection=connection),grammar=grammar,coordinates=coordinates,handle=lambda identity:handles[identity])
        index=public['DeterministicTextIndex'](public['metadata_rows'](projection))
        public['annotate'](SimpleNamespace(metadata=index,reviewed=SimpleNamespace(rows={})),read('theory267-coordinate-bindings.json'),read('theory269-source-clarifications.json'))
        family=pinned(ready['family_map']);require(family.get('adjudicated_by')=='root' and family.get('automatic_promotions')==0,'Unreviewed current family map')
        lookup={};seen=set()
        for row in family['families']:
            for identity in row['exact_metadata_ids']:
                require(identity not in seen,'Duplicate exact family metadata ID');seen.add(identity)
                if identity in index.rows:lookup[identity]=deepcopy(row)
        initial=public['seal'](index);hashes+=1
        require(initial==ready['expected_complete_metadata_index_digest']==watch['initial_complete_index_digest'],
                'Annex current metadata differs from actual373 complete UTF8 seal')
        phase='nineteen-metadata-queries'
        for request in requests:
            attempts+=1;actual=public['metadata_query'](index,lookup,request['query'],4);returns+=1
            context=C['pointer'](descriptor,request['context_pointer'])
            raw=output_write('queries/'+request['kind']+'/'+request['identity']+'.json.gz',dict(
                schema='Theory368ActualLateMetadataRaw-v1',status='PASS',frozen_request=request,full_receiver_context=context,
                complete_context=request['full_context'],proposal=actual,configuration=inputs['configuration'],publication=inputs['publication'],
                initial_index_digest=initial,prior373=ready.get('actual373_watch_receipt'),actual_metadata_query_executed=True,
                full_Source_called=False,source_theorem_verified=False,native_checker_calls=0,automatic_promotions=0))
            results.append(dict(request_id=request['request_id'],kind=request['kind'],direction_id=request['direction_id'],
                parents=request['target_parents'],raw=raw,frozen_request_sha256=C['digest'](request),eligible_pool_count=actual['eligible_pool_count'],
                raw_cap4_ids=[r['source_record']['id'] for r in actual['raw_cap4']],family_cap4_ids=[r['source_record']['id'] for r in actual['family_cap4']],
                top1_preserved=actual['top1_preserved'],automatic_promotions=0))
            print('CHECKPOINT late metadata '+str(len(results))+'/19',flush=True)
        phase='final-complete-index-seal'
        final=public['seal'](index);hashes+=1;require(final==initial,'Annex full metadata index changed')
        phase='end-physical-pins'
        for ref in required:verify(ref);end_checks+=1
        for key in ['database','entry_owner','cache_owner','lease']:
            C['verify_external'](warm[key]);external_end+=1
    except BaseException as exc:failure=dict(exception_type=type(exc).__name__,reason=str(exc))
    finally:
        if connection is not None:connection.close()
        if lease is not None:os.close(lease)
    required=progress['required'];start_checks=progress['start_checks']
    success=failure is None and len(results)==19
    receipt=dict(schema='Theory368ActualLateMetadataAnnexReceipt-v1',status='PASS' if success else 'FAIL',
        goals=pin(EXPECTED),ready=pin(ready_path),freeze=freeze,prior373=ready.get('actual373_watch_receipt'),
        configuration=None if inputs is None else inputs['configuration'],publication=None if inputs is None else inputs['publication'],
        actual_backend=None if cfg is None else cfg['backend'],ended_utc=C['now'](),elapsed_seconds=time.perf_counter()-started,
        total_request_count=19,request_count=len(results),completed_requests=len(results),requests=results,
        pending_request_ids=[r['request_id'] for r in requests if r['request_id'] not in {s['request_id'] for s in results}],
        initial_complete_index_digest=initial,final_complete_index_digest=final,complete_index_hashes_run=hashes,
        referenced_context_pins=required,referenced_context_pin_count=len(required),referenced_context_pin_checks_at_start=start_checks,
        referenced_context_pin_checks_at_end=end_checks,all_referenced_context_pins_reverified=success and end_checks==len(required),
        external_cache_pin_checks_at_start=external_start,external_cache_pin_checks_at_end=external_end,
        verification_phase_at_exit=phase,formal_snapshot_counters_exclude_prior_gate_pin_verification=True,
        standalone_public_metadata_query_calls=attempts,standalone_public_metadata_query_returns=returns,captured_metadata_query_results=len(results),
        failure=failure,unexpected_error_branches=[] if failure is None else [failure],uncaptured_branches=19-len(results),
        failed_batch_checkpoint_permanent=not success,complete_fullraw_score_order_and_caps_preserved=success,
        top1_preservation_checked=success,full_Source_calls=0,full_Source_instances=0,Source_or_owner_module_imports=0,
        native_checker_calls=0,native_constructor_calls=0,model_calls=0,cache_mirror_or_canonical_writes=0,
        previous373_queries_replayed=0,first_origin_claimed=False,mathematical_promotions=0,automatic_promotions=0)
    rp=output_write('receipt.json' if success else 'failure.json',receipt)
    print(dict(status=receipt['status'],metadata_queries=len(results),receipt=rp),flush=True)
    return 0 if success else 1

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--draft',action='store_true');group.add_argument('--ready');args=parser.parse_args()
    try:
        if args.draft:draft()
        else:raise SystemExit(run(args.ready))
    except (ValueError,KeyError,FileNotFoundError) as exc:
        print('FAIL-STOP before annex activation: '+str(exc),file=sys.stderr);raise SystemExit(2)
