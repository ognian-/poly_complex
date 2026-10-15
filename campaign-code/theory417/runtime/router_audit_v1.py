from common417_v1 import *
import sys,copy,subprocess,types
sys.path.insert(0,str(ROOT/'apoly'))
import native_suite_v2 as suite
R=module(pin(D/'current_atlas_search_417.py'),'theory417_router_candidate')

def main():
 native=read(D/'native-review-v2.json');deps={p['path']:p for p in native['dependencies']}
 for p in ['campaign-code/theory417/runtime/current_atlas_search_417.py','apoly/current_atlas_search_416.py','apoly/current_atlas_search_415.py','apoly/current_atlas_search_389.py']:
  deps[p]=pin(p)
 evidence=[pin(D/'native-review-v2.json'),pin('campaign-code/theory417/review-marking/advisory-packet-v1.json')]
 admission=dict(schema='Theory417NativeCompositionAdmission-v1',status='CANDIDATE-NATIVE-COMPOSITION',root_adjudicated=False,automatic_promotions=0,component='PrincipalProduct417',rules=R.RULES,interfaces=[R.INTERFACE],raw_types=R.RAWS,entrypoint='apoly/current_atlas_search_417.py',component_entrypoint=R.CANDIDATE_COMPONENT,dependencies=list(deps.values()),evidence=evidence,engine_contract_digest=native['engine_contract_digest'])
 R.validate_admission(admission,candidate=True);p=put('native/candidate-admission-v1.json',admission)
 args=types.SimpleNamespace(catalogue=False,command='native',max_steps=2,execute=True,reviewer='self-review',evidence='frozen-runtime',checker_budget=2)
 req=read(D/'native/public-ready-request-v2.json');g=read(D/'native/public-ready-given-v2.json');goal=read(D/'native/public-ready-goal-v2.json');out=R.run_component(args,admission,(req,g,goal));assert out['result']['status']=='constructed';put('native/private-router-execution-v1.json.gz',out)
 cases=[]
 for name,change in [('public-candidate',lambda x:None),('unknown-rule',lambda x:x['rules'].append('oracle')),('false-authority',lambda x:x.update(root_adjudicated=True)),('missing-dependency',lambda x:x['dependencies'].pop(0)),('changed-engine-digest',lambda x:x.update(engine_contract_digest='0'*64)),('boolean-promotions',lambda x:x.update(automatic_promotions=False))]:
  doc=copy.deepcopy(admission);change(doc)
  try:
   if name=='public-candidate':R.validate_admission(doc)
   elif name in ['changed-engine-digest','missing-dependency']:R.run_component(args,doc,(req,g,goal))
   else:R.validate_admission(doc,candidate=True)
  except(ValueError,TypeError,KeyError)as e:cases.append(dict(case=name,status='PASS-REJECTED',reason=str(e)))
  else:raise AssertionError(name)
 cfg=read(D/'search-current-snapshot-v1.json');cfg[R.CONFIG_KEY]=dict(component='PrincipalProduct417',admission=p);conf=put('native/candidate-public-config-v1.json',cfg)
 # Public interface rejects candidate evidence, and inherited info has exact delegated output.
 cmd=[str(ROOT/'campaign-code/theory361/run-python.sh'),str(D/'current_atlas_search_417.py'),'--config',str(ROOT/conf['path']),'info'];proc=subprocess.run(cmd,capture_output=True,text=True,cwd=ROOT);assert proc.returncode==2
 cases.append(dict(case='public-candidate-config',status='PASS-REJECTED',stderr=proc.stderr))
 cmd=[str(ROOT/'campaign-code/theory361/run-python.sh'),str(D/'current_atlas_search_417.py'),'--config',str(D/'search-current-snapshot-v1.json'),'info'];a=subprocess.run(cmd,capture_output=True,text=True,cwd=ROOT)
 b=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),'apoly/current_atlas_search_416.py','--config',str(D/'search-current-snapshot-v1.json'),'info'],capture_output=True,text=True,cwd=ROOT)
 assert a.returncode==b.returncode==0,(a.stderr,b.stderr);assert json.loads(a.stdout)==json.loads(b.stdout)
 put('inherited-router-info-v1.json',json.loads(a.stdout))
 put('router-guard-audit-v1.json',dict(schema='Theory417RouterGuardAudit-v1',status='PASS',cases=cases,exact_inherited_info=True,public_admission_performed=False,router_source=pin(D/'current_atlas_search_417.py'),candidate_admission=p,automatic_promotions=0))
 print('PASS candidate router and',len(cases),'admission controls; inherited delegation exact')
if __name__=='__main__':main()
