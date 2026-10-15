from pathlib import Path
from hashlib import sha256
import json,gzip,subprocess,time
D=Path(__file__).resolve().parent;R=D.parents[2];N=D/'native';N.mkdir(exist_ok=True)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):
 p=D/p;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
cs=json.loads((D/'candidate-service-contract-proposals-v1.json').read_bytes())['services'];s=cs[0]
p=subprocess.run(['python','-B',s['implementation']['path'],'--input',s['positive']['path']],cwd=R,capture_output=True,check=True);out=json.loads(p.stdout)
assert out['status']=='CONSTRUCTED'
given=dump('native/detached-principal-as-Source-v1.json',[dict(id='source',type='Source',value=out)])
old=json.loads((R/'campaign-code/theory413/runtime/native/frozen-probes-v1.json').read_bytes());plans=old['plans']
for x in plans:
 x['command']=[a.replace('theory412-search-current-v1.json','theory413-search-current-v1.json').replace('Theory413-current-config-Euler-regression','Theory414-detached-to-native-guard-comparison')for a in x['command']]
 if x['case']=='native-hostile-source-sort':x['command'][x['command'].index('--given')+1]=given['path']
 x['reason']='Actual new principal-function output is not an inherited Euler Source. Positive/changed and zero-budget controls distinguish the literal native receiver from this new detached construction; no native promotion.'
dump('native/frozen-probes-v1.json',dict(schema='Theory414NativeProbePlan-v1',before_execution=True,automatic_promotions=0,plans=plans,new_hostile_producer=s['implementation'],configuration=pin('theory413-search-current-v1.json')))
rows=[]
for x in plans:
 t=time.monotonic();p=subprocess.run(x['command'],cwd=R,capture_output=True,timeout=120);assert p.returncode==x['expected_exit_code'],(x['case'],p.stderr[:500]);z=json.loads(p.stdout)if p.stdout else {};calls=z.get('result',{}).get('result',{}).get('checker_calls',0);assert calls==x['expected_calls'];op=N/(x['case']+'-stdout-v1.json.gz');op.write_bytes(gzip.compress(p.stdout,mtime=0));ep=N/(x['case']+'-stderr-v1.txt');ep.write_bytes(p.stderr)
 receipt=dump('native/'+x['case']+'-receipt-v1.json',dict(command=x['command'],exit_code=p.returncode,stdout=pin(op),stderr=pin(ep),actual_checker_calls=calls,wall_seconds=time.monotonic()-t));rows.append(dict(case=x['case'],passed=True,receipt=receipt,actual_checker_calls=calls,budget=int(x['command'][x['command'].index('--checker-budget')+1])))
old=json.loads((R/'campaign-code/theory413/runtime/native-api-review-v1.json').read_bytes());old.update(schema='Theory414NativeAPIReview-v1',frozen_configuration=pin('theory413-search-current-v1.json'),frozen_manual=pin('theory413-search-manual-v1.md'),frozen_suite=pin(D/'native/frozen-probes-v1.json'),native_execution_probes=rows,inherited_count_receipt=pin('campaign-code/theory413/runtime/native-api-review-v1.json'),current_receiver_scope='Actual new principal-function output is rejected as a native Euler Source; changed and positive native inputs and zero budget retain their distinct execution boundaries.',actual_native_checker_calls=sum(x['actual_checker_calls']for x in rows),primitive_budget_limitation='Six inherited Euler callbacks are a comparison control for the new detached output/type mismatch; no new native ports.',previous_revision=None,retained_source_status='Source427/439, current union430/440 and supporting25/33 unchanged. New detached construction does not satisfy the original Source producer.')
dump('native-api-review-v1.json',old);print('PASS',len(rows),'native controls')
