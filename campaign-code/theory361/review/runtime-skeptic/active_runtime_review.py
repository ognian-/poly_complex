"""Focused actual CLI/runtime checks after root installs and activates Theory361.

All writes remain under this advisory review directory. Existing evidence,
historical cache defaults, canonical data and atlas/grammar are untouched.
"""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[4]
OWN=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--run-id',required=True)
args=parser.parse_args()
if not args.run_id.replace('-','').replace('_','').isalnum():raise ValueError('simple run ID required')
OUT=OWN/args.run_id
OUT.mkdir(exist_ok=False)
state={'schema':'Theory361ActualRuntimeSkeptic-v1','authority':'advisory bounded software/runtime checks; root owns mathematical admission',
       'automatic_promotions':0,'commands':[],'checks':{},'bounds':['Only new profiles are executed; no replay of historical mathematical constructors.','CLI receipts establish guarded native software execution, not deeper mathematical proofs.']}


def digest(path):return sha256(path.read_bytes()).hexdigest()
def read(name):return json.loads((ROOT/name).read_text())
def save():
    (OUT/'receipt.json').write_text(json.dumps(state,indent=2,sort_keys=True)+'\n')
def cli(label,argv,*,entrypoint='apoly/theory361_search.py'):
    trace_path=OUT/(label+'.read-trace.json')
    command=['./campaign-code/theory361/run-python.sh',str((OWN/'trace_cli.py').relative_to(ROOT)),str(trace_path),'--entrypoint='+entrypoint,*argv]
    result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=240)
    (OUT/(label+'.stdout.json')).write_text(result.stdout)
    (OUT/(label+'.stderr.txt')).write_text(result.stderr)
    packet=json.loads(result.stdout if result.returncode==0 else result.stderr)
    item={'label':label,'entrypoint':entrypoint,'argv':argv,'exit_code':result.returncode,'stdout_sha256':digest(OUT/(label+'.stdout.json')),
          'stderr_sha256':digest(OUT/(label+'.stderr.txt')),'automatic_promotions':packet.get('automatic_promotions')}
    trace=json.loads(trace_path.read_text())
    item['canonical_read_paths']=len(trace['paths'])
    item['read_trace_sha256']=digest(trace_path)
    if result.returncode==0:
        item['atlas_mutated']=packet['atlas_mutated']
        item['status']=packet['result'].get('result',{}).get('status') if isinstance(packet['result'].get('result'),dict) else None
    else:item['reason']=packet.get('reason')
    state['commands'].append(item);save()
    print(json.dumps(item,sort_keys=True),flush=True)
    return result.returncode,packet


def native_argv(profile,*,goal=None,given=None,budget=1):
    binding=profile['native_binding']
    return ['native','--request',binding['request_path'],'--given',given or binding['input_path'],
            '--execute','--goal',goal or binding['goal_path'],'--reviewer','Theory361 runtime skeptic',
            '--evidence','Focused new literal wiring review; root-admitted inputs and externally supplied goal retained',
            '--checker-budget',str(budget)]


try:
    import theory323_cache as managed
    old_default=managed.DEFAULT_CACHE_ROOT
    from theory361_services import verify,pins
    verify()
    dependency=read('theory361-runtime-dependencies.json')
    state['activation']={'path':'theory361-runtime-dependencies.json','sha256':digest(ROOT/'theory361-runtime-dependencies.json'),
                         'reviewed_unactivated_service':dependency['reviewed_unactivated_service'],'pins':len(pins())}
    config=read('search-current.json')
    state['configuration']={'path':'search-current.json','sha256':digest(ROOT/'search-current.json'),'backend':config['backend'],
                            'root_adjudication':config['current_root_adjudication'],'source_context_manifest':config['source_context_manifest'],
                            'question_context':config['retained_question_context']['manifest']}
    assert config['backend']=='theory361_live_search_current'
    code,info=cli('info',['info'])
    assert code==0 and info['backend']=='theory361_live_search_current' and info['result']['data']==config['data']
    state['checks']['actual_cli_info_uses_current_data']=True

    profiles=read('campaign-code/theory361/native-profiles.json')['profiles']
    assert len(profiles)==11
    for profile in profiles:
        label=profile['native_binding']['profile']
        code,packet=cli('positive-'+label,native_argv(profile))
        execution=packet['result']['result']
        assert code==0 and execution['status']=='constructed' and execution['checker_calls']==1
        assert packet['automatic_promotions']==0 and packet['atlas_mutated'] is False
        expected=read(profile['expected_output_path'])
        actual=execution['result']['analysis']['result']
        assert actual==expected,(label,'native output differs from root-reviewed expected receipt')
        state['checks']['positive_actual_constructed_'+label]=True
        state['checks']['positive_root_expected_output_'+label]=True
        save()

    graph=profiles[0]
    given=read(graph['native_binding']['input_path'])
    given[0]['type']='SourceCard'
    hostile_path=OUT/'source-card-inputs.json'
    hostile_path.write_text(json.dumps(given,indent=2,sort_keys=True)+'\n')
    code,result=cli('source-card-cast',native_argv(graph,given=str(hostile_path.relative_to(ROOT))))
    assert code==2 and result['status']=='rejected' and 'raw input sort not registered' in result['reason']
    state['checks']['source_card_raw_sort_cast_rejects']=True

    goal=read(graph['native_binding']['goal_path'])
    goal['output_type']='GeneralHodgeConjectureCertificate'
    goal_path=OUT/'standing-target-goal.json'
    goal_path.write_text(json.dumps(goal,indent=2,sort_keys=True)+'\n')
    code,result=cli('standing-target-cast',native_argv(graph,goal=str(goal_path.relative_to(ROOT))))
    assert code==2 and result['status']=='rejected' and ('requested goal' in result['reason'] or 'goal' in result['reason'])
    state['checks']['standing_target_goal_cast_rejects']=True

    code,result=cli('zero-checker-budget',native_argv(graph,budget=0))
    execution=result['result']['result']
    assert code==0 and execution['status']=='budget-stop' and execution['checker_calls']==0 and execution['certificate'] is None
    state['checks']['zero_budget_executes_no_checker']=True

    documented={'info':'info'}
    recipes=[
        ('documented-query',['query','actual root curve graph cycle','--limit','4']),
        ('documented-interfaces',['interfaces','--output-sort','ActualRootCurveGraphCycleConstruction361',
            '--given','search-examples/t361-graph-inputs.json','--limit','2']),
        ('documented-native',['native','--request','search-examples/t361-graph-request.json','--given','search-examples/t361-graph-inputs.json',
            '--execute','--goal','search-examples/t361-graph-goal.json','--reviewer','Theory361 root',
            '--evidence','actual supplied graph-loop native cycle and reviewed branch/orientation guards','--checker-budget','1']),
        ('documented-mechanisms',['mechanisms','--state','campaign-code/theory358/search/cli-state-pinned-v2.json',
            '--round-id','T361.documented-recipe','--limit','2']),
        ('documented-projector-view',['--config','theory361-search-projector-candidate.json','query',
            'resolved degree-nine rational Chow projector compact Fermat cubic CM','--limit','4']),
    ]
    for label,argv in recipes:
        code,packet=cli(label,argv)
        assert code==0 and type(packet['automatic_promotions']) is int and packet['automatic_promotions']==0 and packet['atlas_mutated'] is False
        if label=='documented-native':assert packet['result']['result']['status']=='constructed'
        if label=='documented-projector-view':
            assert 't361-cm-rational-projector-successor' in json.dumps(packet)
            assert packet['backend']=='theory361_live_search_current'
        documented[label]=label
    code,legacy=cli('documented-360-info',['--config','theory360-search-current-v2.json','info'],entrypoint='apoly/theory360_search_v2.py')
    assert code==0 and legacy['backend']=='theory360_live_search_current_v2' and legacy['result']['data']==read('theory360-search-current-v2.json')['data']
    documented['documented-360-info']='documented-360-info'
    state['documented_recipes']=documented
    state['checks']['all_seven_manual_recipes_run_actual_cli']=len(documented)==7
    state['checks']['optional_projector_view_returns_guarded_candidate']=True

    from theory361_live_search_current import AtlasObjectBoundSearch
    from theory361_source import CACHE_ROOT
    context=read(config['retained_question_context']['manifest'])
    question=context['rows'][0]['question']
    code,result=cli('exact-original-question',['query',question,'--limit','2'])
    assert code==0
    found=result['result']
    assert found['current_root_adjudication']==config['current_root_adjudication']
    assert found['retained_question_context']['rows']==[r for r in context['rows'] if r['question']==question]
    assert found['reviewed_portable_native_contracts']['manifest']=='theory361-mechanism-contracts.json'
    assert found['compact_guard_refinement']['path']==config['compact_guard_refinement']
    assert found['source_excerpt_pin_refinement']['path']==config['source_excerpt_pin_refinement']
    assert read('theory361-mechanism-contracts.json')['total']==22
    assert config['reviewed_mechanism_service']['contracts']==56 and config['reviewed_portable_native_contracts']['proposal_service_extension'] is False
    state['checks']['actual_cli_exposes_current_full_question_and_root_context']=True
    state['checks']['portable_22_contracts_without_generic_56_extension']=True
    state['checks']['actual_cli_exposes_current_compact_and_excerpt_guard_refinements']=True

    live=AtlasObjectBoundSearch(given=[],use_catalogue=False,config=config['data'])
    try:
        live.verify()
        assert not live.source_materialized
        source=live.source
        assert live.source_materialized
        assert type(source.parent.parent).__name__=='FederatedSource' or source.global_index is not None
        assert live._eager.global_index.atlas.manager.root==CACHE_ROOT
        assert all(live._pins.get(path)==expected for path,expected in live._eager.pins.items())
        variant=source.query(question+' [runtime-skeptic altered wording]',limit=1)
        assert variant['retained_question_context']['rows']==[]
        state['checks']['unmatched_query_does_not_infer_original_context']=True
        state['checks']['source_every_pin_matches_backend']=True
        state['checks']['source_uses_dedicated_owned_cache']=True
        state['cache']={'root':str(CACHE_ROOT),'policy':json.loads((CACHE_ROOT/'.owner.json').read_text()),
                        'database':str(live._eager.global_index.atlas.cache_path),'reused':live._eager.global_index.atlas.cache_reused}
    finally:live.close()
    optional=read('theory361-search-projector-candidate.json')
    live=AtlasObjectBoundSearch(given=[],use_catalogue=False,config=optional['data'])
    try:
        live.source
        assert all(live._pins.get(path)==expected for path,expected in live._eager.pins.items())
        assert live._eager.global_index.atlas.manager.root==CACHE_ROOT
        assert live.config==optional['data']
        state['checks']['optional_view_uses_same_source_cache_and_strict_pin_subset']=True
    finally:live.close()
    assert managed.DEFAULT_CACHE_ROOT==old_default
    assert old_default==Path('/home/ogi-agent/.cache/poly-complex/atlas-v2')
    state['checks']['historical_default_unchanged_in_same_process']=True
    mutable={'search-current.json','search-manual.md','research-frontier-current.json',
             'discovery-frontier/commitments-v1.jsonl','global-relation-complex-roadmap.md'}
    runtime_pins=pins()
    opened=set()
    derived={}
    for trace_path in OUT.glob('*.read-trace.json'):
        trace=json.loads(trace_path.read_text())
        opened.update(trace['paths'])
        for row in trace['derived_bytecode_cache_reads']:derived[row['path']]=row
    missing=sorted(opened-set(runtime_pins)-mutable)
    state['canonical_opened_file_coverage']={'opened_paths':len(opened),'declared_runtime_pins':len(runtime_pins),
                                           'mutable_operator_selection_paths':sorted(opened&mutable),'missing_paths':missing}
    assert not missing,('actual canonical opened files missing runtime pins',missing)
    source_missing=sorted(row['canonical_python_source'] for row in derived.values() if row['canonical_python_source'] not in runtime_pins)
    state['canonical_opened_file_coverage']['derived_bytecode_caches']=[derived[n] for n in sorted(derived)]
    state['canonical_opened_file_coverage']['unmapped_derived_python_sources']=source_missing
    assert not source_missing,('derived bytecode missing canonical pinned source',source_missing)
    state['checks']['every_actual_canonical_cli_open_has_declared_runtime_pin']=True
    state['all_passed']=all(state['checks'].values())
    save()
    print(json.dumps({'all_passed':state['all_passed'],'checks':len(state['checks']),'commands':len(state['commands'])},sort_keys=True),flush=True)
except BaseException as error:
    state['all_passed']=False;state['failure']={'type':type(error).__name__,'message':str(error)};save()
    raise
