"""Actual documented commands, including one positive native compatibility run."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor, as_completed
import gzip,json,shlex,subprocess,time
BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[4]
def sha(path):return sha256(path.read_bytes()).hexdigest()
manual=(ROOT/'search-manual.md').read_text()
assert manual==(ROOT/'theory363-search-manual-v2.md').read_text()
assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory363-search-current-v2.json').read_bytes()
commands=[shlex.split(line) for line in manual.splitlines() if line.startswith('./campaign-code/theory361/run-python.sh')]
assert len(commands)==11
names={'info','query','grammar','coordinates','interfaces','native','mechanisms'}
def run(number,args):
    command=next(word for word in args[2:] if word in names)
    historical='--config' in args
    stem=str(number+1).zfill(2)+'-'+('historical-' if historical else '')+command
    begin=time.monotonic()
    process=subprocess.run(args,cwd=ROOT,capture_output=True)
    (BASE/(stem+'.stderr')).write_bytes(process.stderr)
    stdout=process.stdout
    (BASE/(stem+'.json.gz')).write_bytes(gzip.compress(stdout,mtime=0))
    assert process.returncode==0,(stem,process.returncode,process.stderr.decode())
    out=json.loads(stdout);assert type(out['automatic_promotions']) is int and out['automatic_promotions']==0 and out['atlas_mutated'] is False
    if not historical:assert out['backend']=='theory363_live_search_current_v2'
    result=out['result']
    if not historical and command=='info':
        assert result['backend']=='theory363_live_search_current_v2' and result['data']==result['backend_declared_current']
    if not historical and command=='grammar':
        assert any(r['declaration']['output_sort']=='ExactRationalChowSandwichIsomorphism' for r in result['matches'])
        assert all(r['execution_binding_admitted_by_this_command'] is False for r in result['matches'])
    if not historical and command=='coordinates':
        assert [r['declaration']['id'] for r in result['matches']]==['coord-t363-regular-module-ranks']
    if not historical and command=='query':
        assert result['current_root_adjudication']=='theory363-commitment-adjudication-v1.json'
        assert result['current_manual_receiver_bindings']['native_checker_calls']==0
        assert result['current_manual_receiver_bindings']['native_input_inferred_from_question'] is False
        assert result['reviewed_external_source_candidates']['inventory']['path']=='theory363-external-sourcecards-v2.json'
    if command=='interfaces':
        assert result['checker_calls']==0 and 'actual-root-curve-graph-cycle' in result['matched_interfaces']
    positive=0
    if command=='native':
        assert result['mode']=='explicit-native-execution'
        execution=result['result'];assert execution['status']=='constructed' and execution['checker_calls']==1 and execution['certificate'] is not None
        positive=1
    if historical:assert out['backend']=='theory361_live_search_current'
    receipt={'number':number+1,'command':args,'subcommand':command,'historical':historical,'status':'PASS','returncode':0,'elapsed_seconds':time.monotonic()-begin,'backend':out['backend'],'native_positive_compatibility_checker_calls':positive,'stdout_sha256':sha256(stdout).hexdigest(),'stdout_bytes':len(stdout),'raw_compressed':{'path':str((BASE/(stem+'.json.gz')).relative_to(ROOT)),'sha256':sha(BASE/(stem+'.json.gz'))},'stderr_bytes':len(process.stderr)}
    print(json.dumps({'documented_command':number+1,'subcommand':command,'status':'PASS','elapsed':receipt['elapsed_seconds']}),flush=True)
    return receipt
start=time.monotonic();results=[]
with ThreadPoolExecutor(max_workers=5) as pool:
    futures=[pool.submit(run,n,args) for n,args in enumerate(commands)]
    for future in as_completed(futures):results.append(future.result())
results.sort(key=lambda r:r['number'])
receipt={'schema':'Theory363IndependentActualDocumentedCommands-v2','status':'PASS','authority':'actual eleven current/historical documented command executions; one positive native run is compatibility for changed backend, no new mathematical origin','automatic_promotions':0,'commands':results,'documented_native_positive_compatibility_executions':1,'independent_controlscript_positive_native_math_replayed':False,'all_current_cli_backend_names_actual_v2':True,'manual_and_config_equal_immutable_snapshots':True,'elapsed_seconds':time.monotonic()-start,'pins':[{'path':p,'sha256':sha(ROOT/p)} for p in ['search-manual.md','theory363-search-manual-v2.md','search-current.json','theory363-search-current-v2.json','apoly/theory363_search_v2.py']]}
(BASE/'documented-commands-receipt-v2.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','commands':len(results),'positive_native_compatibility_executions':1,'elapsed_seconds':receipt['elapsed_seconds']}),flush=True)

