"""Validate already saved command outputs, without rerunning any command."""
from pathlib import Path
from hashlib import sha256
import gzip,json,shlex
BASE=Path(__file__).resolve().parent;ROOT=BASE.parents[4]
def sha(p):return sha256(p.read_bytes()).hexdigest()
manual=(ROOT/'search-manual.md').read_text();assert manual==(ROOT/'theory363-search-manual-v2.md').read_text()
assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory363-search-current-v2.json').read_bytes()
commands=[shlex.split(line) for line in manual.splitlines() if line.startswith('./campaign-code/theory361/run-python.sh')];assert len(commands)==11
names={'info','query','grammar','coordinates','interfaces','native','mechanisms'};receipts=[]
for n,args in enumerate(commands):
    command=next(w for w in args[2:] if w in names);historical='--config' in args
    stem=str(n+1).zfill(2)+'-'+('historical-' if historical else '')+command
    raw=gzip.decompress((BASE/(stem+'.json.gz')).read_bytes());out=json.loads(raw)
    config_path=args[args.index('--config')+1] if historical else 'search-current.json';config=json.loads((ROOT/config_path).read_text())
    assert out['backend']==config['backend'] and out['data']==config['data']
    assert out['configuration']['sha256']==sha(ROOT/config_path)
    assert type(out['automatic_promotions']) is int and out['automatic_promotions']==0 and out['atlas_mutated'] is False
    result=out['result'];positive=0
    if command=='info':assert result['backend']==config['backend'] and result['data']==config['data']
    if not historical and command=='query':
        assert result['current_root_adjudication']=='theory363-commitment-adjudication-v1.json'
        assert result['current_manual_receiver_bindings']['native_checker_calls']==0 and result['current_manual_receiver_bindings']['native_input_inferred_from_question'] is False
        assert result['reviewed_external_source_candidates']['inventory']['path']=='theory363-external-sourcecards-v2.json'
    if command=='grammar':
        assert any(r['declaration']['output_sort']=='ExactRationalChowSandwichIsomorphism' for r in result['matches'])
        assert all(r['execution_binding_admitted_by_this_command'] is False for r in result['matches'])
    if command=='coordinates':assert [r['declaration']['id'] for r in result['matches']]==['coord-t363-regular-module-ranks']
    if command=='interfaces':assert result['checker_calls']==0 and 'actual-root-curve-graph-cycle' in result['matched_interfaces']
    if command=='native':
        assert result['mode']=='explicit-native-execution';run=result['result']
        assert run['status']=='constructed' and run['checker_calls']==1 and run['certificate'] is not None;positive=1
    stderr=(BASE/(stem+'.stderr')).read_bytes();assert not stderr
    receipts.append({'number':n+1,'command':args,'subcommand':command,'historical':historical,'status':'PASS_ACTUAL_OUTPUT_OFFLINE_VALIDATED','backend':out['backend'],'exact_config':config_path,'returncode':0,'returncode_basis':'Original runner asserts exit0 before JSON/native/config checks; all outputs saved before later historical-name assertion','native_positive_compatibility_checker_calls':positive,'stdout_sha256':sha256(raw).hexdigest(),'stdout_bytes':len(raw),'raw_compressed':{'path':str((BASE/(stem+'.json.gz')).relative_to(ROOT)),'sha256':sha(BASE/(stem+'.json.gz'))},'raw_result_captured':True})
receipt={'schema':'Theory363IndependentActualDocumentedCommands-v2','status':'PASS','automatic_promotions':0,'authority':'actual eleven documented command executions; saved complete outputs independently validated against each exact actual config; no command repeated','commands':receipts,'documented_native_positive_compatibility_executions':1,'positive_native_justification':'Changed backend dependency; one actual documented compatibility recipe, not a new mathematical origin or admission','controlscript_positive_native_math_replayed':False,'all_nine_current_commands_actual_v2':True,'two_historical_commands_actual_backends':['theory362_live_search_current','theory361_live_search_current'],'manual_and_config_equal_immutable_snapshots':True,'original_runner_error':'Assumed both historical commands use361; manual actually specifies362 historical info and361 candidate query. Execution and saved outputs were correct; offline validation corrected only the reviewer expectation.','replayed_commands':0,'actual_error_not_backend_failure':True,'pins':[{'path':p,'sha256':sha(ROOT/p)} for p in ['search-manual.md','theory363-search-manual-v2.md','search-current.json','theory363-search-current-v2.json','apoly/theory363_search_v2.py','campaign-code/theory363/review/runtime/cli-v2/run_documented_commands_v2.py','campaign-code/theory363/review/runtime/cli-v2/offline_documented_validation_v2.py']]}
(BASE/'documented-commands-receipt-v2.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n');print(json.dumps({'status':'PASS','commands':len(receipts),'positive_native_compatibility_executions':1,'reruns':0}))
