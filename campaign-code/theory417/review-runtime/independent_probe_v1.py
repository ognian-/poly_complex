"""Bounded independent execution review; all writes remain in review-runtime."""
from pathlib import Path
import sys,json,gzip,hashlib,copy,subprocess,time
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory417/review-runtime';T=R/'campaign-code/theory417/runtime'
sys.path[:0]=[str(T),str(R/'apoly')]
import native_suite_v2 as suite

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def put(name,value):
 p=D/name;b=(json.dumps(value,sort_keys=True,indent=2)+'\n').encode();b=gzip.compress(b,mtime=0)if name.endswith('.gz')else b
 assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
def main():
 started=time.monotonic();services={s['family']:s for s in read(T/'candidate-service-contract-proposals-v1.json')['services']};checks=[]
 for c in read(T/'detached-suite-v1.json')['cases']:
  s=services[c['family']];cmd=([str(R/'campaign-code/theory361/run-python.sh')]if s['environment']=='sage'else[sys.executable])+[str(R/s['implementation']['path']),'--input',str(R/c['input']['path'])]
  p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=200);out=json.loads(p.stdout);assert(p.returncode==0)==c['expected_success'],(c,p.stderr,out)
  old=read(T/'detached'/f"{c['family']}-{c['label']}-response-v1.json");assert out==old,(c,'different output')
  checks.append(dict(family=c['family'],case=c['label'],returncode=p.returncode,response=put(f"service-{c['family']}-{c['label']}-v1.json",out)))
 native=[]
 for c in read(T/'native/frozen-cases-v2.json')['cases']:
  out=suite.execute(c['given'],c['checker_budget'],c['max_steps']);assert out['result']['status']==c['expected_status']
  old=read(T/'native'/f"{c['name']}-execution-v2.json.gz")
  assert out['primitive_costs']==old['primitive_costs'];assert out['result']['status']==old['result']['status']and out['result']['checker_calls']==old['result']['checker_calls']
  native.append(dict(name=c['name'],status=out['result']['status'],checker_calls=out['result']['checker_calls'],primitive_costs=out['primitive_costs'],execution=put(f"native-{c['name']}-v1.json.gz",out)))
 rows=[]
 def reject(name,fn):
  try:fn()
  except(ValueError,TypeError,KeyError)as e:rows.append(dict(name=name,status='PASS-REJECTED',reason=str(e)))
  else:raise AssertionError(name)
 C=suite.C;g=suite.given();e=C.engine(g);p=e.plan(suite.goal(),max_steps=2)
 injected=copy.deepcopy(g);injected[0]['type']='ConstructedFunction174_417';reject('raw-function-injection',lambda:C.engine(injected))
 changed=copy.deepcopy(p);changed['digest']='0'*64;reject('changed-plan-digest',lambda:e.execute(changed,goal=suite.goal(),reviewer='independent',evidence='probe',checker_budget=2))
 built=C.construct_function([g[0]['value']])['value'];built['principal_response']['function']['numerator_degree_before_cancellation']+=1;reject('non-scalar-function-tamper',lambda:C.pullback_function([built,g[1]['value']]))
 reject('boolean-budget',lambda:e.execute(p,goal=suite.goal(),reviewer='independent',evidence='probe',checker_budget=True))
 fixture=D/'aba-v1.txt';fixture.write_text('A\n');e._pins[str(fixture.relative_to(R))]=pin(fixture)['sha256'];e._verify();fixture.write_text('B\n');reject('changed-live-dependency',e._verify);fixture.write_text('A\n');e._verify()
 import current_atlas_search_417 as router
 candidate=read(T/'native/candidate-admission-v1.json');reject('candidate-through-public-admission',lambda:router.validate_admission(candidate))
 candidate['automatic_promotions']=False;reject('boolean-promotion-authority',lambda:router.validate_admission(candidate,candidate=True))
 old=read('atlas-deltas/theory416/checked-source-services-v1.json');new=read(T/'proposed-service-registry-v2.json');assert new['services'][:276]==old['services']and len(new['services'])==281
 cmds=[[str(R/'campaign-code/theory361/run-python.sh'),str(T/'current_atlas_search_417.py'),'--config','theory416-search-current-v1.json','info'],[str(R/'campaign-code/theory361/run-python.sh'),'apoly/current_atlas_search_416.py','--config','theory416-search-current-v1.json','info']]
 outs=[subprocess.run(c,cwd=R,capture_output=True,text=True,timeout=60)for c in cmds];assert all(p.returncode==0 for p in outs);assert json.loads(outs[0].stdout)==json.loads(outs[1].stdout)
 output=dict(schema='Theory417IndependentRuntimeExecution-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,service_cases=checks,native_cases=native,hostile_controls=rows,inherited_service_prefix_exact=276,total_candidate_services=281,inherited_router_info_exact=True,ABA=dict(observed_mutation_rejected=True,restoration_accepted=True,permanent_mutation_history_detection=False,atomic_snapshot_claim=False),wall_seconds=round(time.monotonic()-started,3),source=pin(__file__))
 ref=put('independent-execution-v1.json',output);print(json.dumps(ref))
if __name__=='__main__':main()
