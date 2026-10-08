"""Actual documented native CLI planning and zero-budget execution; no extra
positive mathematical replay. Independent API positives already cover19ports.
"""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
plan=json.loads((OUT/'runtime-plan.json').read_text());config=plan['config']
binding=next(row['native_binding'] for row in plan['bindings'] if row['native_binding']['profile']=='snc-triple-torus')
base=['native','--request',str(ROOT/binding['request_path']),'--given',str(ROOT/binding['input_path']),'--max-steps','1']
commands=[base,base+['--execute','--goal',str(ROOT/binding['goal_path']),
    '--reviewer','Theory358 independent CLI budget reviewer',
    '--evidence','Frozen documented literal input and independent goal; zero primitive budget',
    '--checker-budget','0']]
request={'schema':'Theory358ActualNativeCLISupplementPlan-v1','commands':commands,
    'config':config,'positive_checker_calls_requested':0,'automatic_promotions':0}
q=OUT/'runtime-cli-native-questions-before-execution.json';assert not q.exists();q.write_text(json.dumps(request,indent=2,sort_keys=True)+'\n')
executable=[str(Path.home()/'.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2'),
    '--library-path',str(Path.home()/'.local/glibc-runtime/usr/lib/x86_64-linux-gnu')+':'+str(Path.home()/'.local/sage-10.9/lib'),sys.executable]
receipts=[]
for index,command in enumerate(commands):
    proc=subprocess.run(executable+[str(ROOT/config['entrypoint'])]+command,cwd=ROOT,capture_output=True,text=True)
    assert proc.returncode==0,proc.stderr[-1500:]
    result=json.loads(proc.stdout);assert result['automatic_promotions']==0 and result['atlas_mutated'] is False
    if index==0:assert result['result']['mode']=='planning-only'
    else:
        assert result['result']['mode']=='explicit-native-execution'
        execution=result['result']['result']['execution'] if 'execution' in result['result']['result'] else result['result']['result']
        assert execution['checker_calls']==0 and execution['certificate'] is None
    out=OUT/('runtime-cli-native-'+('planning' if index==0 else 'zero-budget')+'.json')
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    receipts.append({'command':command,'exit_code':0,'receipt':{'path':str(out.relative_to(ROOT)),'sha256':sha256(out.read_bytes()).hexdigest()}})
    print(json.dumps({'cli_native':index,'status':'PASS'}),flush=True)
p=OUT/'runtime-cli-native-supplement.json';p.write_text(json.dumps({'schema':'Theory358ActualNativeCLISupplement-v1','receipts':receipts,'positive_checker_calls':0,'automatic_promotions':0},indent=2,sort_keys=True)+'\n')
