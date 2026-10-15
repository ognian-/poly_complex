"""Independent actual policy CLI checks in a disposable isolated repository.

The synthetic admission is only a fixture in this review-owned disposable tree.
It does not admit a live component, install code or alter any primary bytes.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import gzip,json,os,shutil,subprocess
R=Path.cwd();O=Path(__file__).resolve().parent
F=O/'isolated-policy-repository-v1';V=O/'isolated-policy-view-v1'
assert not F.exists() and not V.exists()
POLICY='campaign-code/theory415/publication-engineering/native-extension/followup/policy_bound_search_415_v2.py'
EXPECTED_POLICY='55e2abdb3b9020677fc21f8e90deb6fce4845704456f21a3196396b43ee5eb43'
assert sha256((R/POLICY).read_bytes()).hexdigest()==EXPECTED_POLICY
def read(p):return json.loads((R/p).read_bytes())
def install(source,target=None):
 target=target or source;p=F/target;p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():assert p.read_bytes()==(R/source).read_bytes()
 else:shutil.copy2(R/source,p)
def pin(p):
 b=(F/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,v):
 t=F/p;t.parent.mkdir(parents=True,exist_ok=True);t.write_text(json.dumps(v,indent=2)+'\n');return pin(p)
def save(name,value):
 p=O/(name+'-v1.json.gz');p.write_bytes(gzip.compress((json.dumps(value,sort_keys=True)+'\n').encode(),mtime=0))
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def cli(label,args,input=None,expected=0):
 command=['/usr/bin/python3.14','-I','-B','apoly/policy_bound_search_415.py',*args]
 r=subprocess.run(command,cwd=F,text=True,capture_output=True,input=input,timeout=180)
 receipt=dict(case=label,argv=command,cwd=str(F),returncode=r.returncode,stdout=r.stdout,stderr=r.stderr,
              isolated_synthetic_admission_only=True,root_live_admission=False)
 ref=save('isolated-policy-'+label,receipt)
 assert r.returncode==expected,(label,r.returncode,r.stderr,r.stdout[:2000])
 rows.append(dict(case=label,returncode=r.returncode,receipt=ref))
 return json.loads(r.stdout) if r.stdout else json.loads(r.stderr)
rows=[]
try:
 F.mkdir()
 candidate=read('campaign-code/theory415/runtime/native/candidate-admission-v1.json')
 mapping={'campaign-code/theory415/runtime/current_atlas_search_415.py':'apoly/current_atlas_search_415.py',
          'campaign-code/theory415/runtime/policy_bound_search_415.py':'apoly/policy_bound_search_415.py'}
 for p in candidate['dependencies']:
  install(POLICY if p['path'].endswith('runtime/policy_bound_search_415.py') else p['path'],mapping.get(p['path'],p['path']))
 deps=[pin(mapping.get(p['path'],p['path']))for p in candidate['dependencies']]
 reviews=['campaign-code/theory415/review-geometry-marking/advisory-packet-v1.json',
          'campaign-code/theory415/runtime/native-api-review-v1.json',
          'campaign-code/theory415/runtime/policy-binding-audit-v1.json']
 for p in reviews:install(p)
 admission=deepcopy(candidate);refs=[pin(p)for p in reviews]
 admission.update(status='ADMITTED-NATIVE-COMPOSITION',root_adjudicated=True,adjudicated_by='root',
  dependencies=deps,evidence=refs,mathematical_review=refs[0],runtime_review=refs[1],public_router_review=refs[2],
  fixture_only=True,fixture_warning='Synthetic isolated test admission; no real-root authorization.')
 ap='review-fixture/native-admission.json';ar=write(ap,admission)
 cfg=read('theory414-search-current-v1.json')
 for p in cfg['data'].values():install(p)
 install('apoly/'+cfg['backend']+'.py')
 # Inherited Euler operation remains a real Sage subprocess using exact old
 # admission, producer, engine and historical-policy bytes.
 ep=cfg['native_composition_extension']['admission']['path'];install(ep)
 euler=read(ep)
 for p in euler['dependencies']+euler['evidence']:install(p['path'])
 for p in ('campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh','theory344-inherited-declaration-correction.json'):install(p)
 cfg['entrypoint']='apoly/current_atlas_search_415.py'
 cfg['native_recorder_principal_extension']=dict(component='RecorderPrincipal415',admission=ar)
 cfg['policy_bound_native_search']=dict(qualified_entrypoint=pin('apoly/current_atlas_search_415.py'),entrypoint='apoly/policy_bound_search_415.py',implementation=pin('apoly/policy_bound_search_415.py'),current_policy=pin('AGENTS.md'),historical_policy=pin('discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md'),automatic_promotions=0)
 write('search-current.json',cfg)
 seed=read('campaign-code/theory415/root/marking/sixty-quartic-principal-request-v1.json');seed['divisor_coefficients']=[-5*x for x in seed['divisor_coefficients']]
 given=[dict(id='p',type='BinaryProductRequest415',value=dict(schema='Theory415BinaryMultiplicationRecorderRequest-v1',left=4,right=7,recorder_step_budget=20000000)),dict(id='d',type='PrincipalRelation60Seed415',value=seed)]
 request=dict(interface='Recorded-principal-power415',inputs=['p','d'])
 goal=dict(output_type='PrincipalPower60_415',alternatives=[dict(rule='recorded-principal-power415',inputs=[dict(rule='literal-recorder-product415',inputs=[dict(object='p')]),dict(object='d')])],accepted_statuses=['constructed','obstructed'],label='Recorded-principal-power415')
 eg=[dict(id='e',type='EulerRequest388',value=dict(schema='Theory388EulerRequest-v1',a='3/2',b='5/4',n=16,bits=96,budget=1000))]
 er=dict(interface='Euler-normalization388',inputs=['e'])
 egoal=dict(output_type='DirichletInterval388',alternatives=[dict(rule='interval-final-reciprocal388',inputs=[dict(rule='shared-Euler-Beta388',inputs=[dict(rule='shared-Euler-factors388',inputs=[dict(object='e')])])])],accepted_statuses=['constructed','obstructed'],label='Euler-normalization388')
 for p,v in [('given',given),('request',request),('goal',goal),('euler-given',eg),('euler-request',er),('euler-goal',egoal)]:write('review-fixture/'+p+'.json',v)
 partial=deepcopy(given);partial[0]['value']['recorder_step_budget']=5;write('review-fixture/local-partial.json',partial)
 badgoal=deepcopy(goal);badgoal['label']='different expected goal';write('review-fixture/wrong-goal.json',badgoal)
 forged=deepcopy(given);forged[0]['type']='RecordedIntegerProduct415';forged[0]['value']={'product':28};write('review-fixture/forged-given.json',forged)
 (O/'isolated-policy-frozen-inputs-v1.json').write_text(json.dumps(dict(policy_source=dict(path=POLICY,sha256=EXPECTED_POLICY),given=given,request=request,goal=goal,euler_given=eg,euler_request=er,euler_goal=egoal,synthetic_admission_only=True,before_execution=True),indent=2)+'\n')
 subprocess.run(['git','init','--quiet'],cwd=F,check=True)
 prepared=cli('prepare',['prepare','--directory',str(V),'--config',str(F/'search-current.json')])
 assert prepared['only_substitution']=='AGENTS.md' and (V/'AGENTS.md').read_bytes()!=(F/'AGENTS.md').read_bytes()
 base=['run','--directory',str(V),'--','native','--given',str(F/'review-fixture/given.json'),'--request',str(F/'review-fixture/request.json'),'--goal',str(F/'review-fixture/goal.json'),'--execute','--reviewer','independent-isolated-review','--evidence','review-runtime/isolated-policy-frozen-inputs-v1.json','--checker-budget','2','--max-steps','2']
 out=cli('changed-native',base)
 assert out['execution_cwd']==str(F) and out['execution_route']=='RecorderPrincipal415-live-current-policy' and out['interpreter']['cache_tag']=='cpython-314'
 native=out['result']['result']['result'];assert native['status']=='constructed' and native['checker_calls']==2 and native['result']['product']==28
 assert native['result']['scaled_divisor']==[28*x for x in seed['divisor_coefficients']]
 a=list(base);a[a.index('--checker-budget')+1]='1';out=cli('one-callback',a)
 assert out['result']['result']['result']['status']=='budget-stop' and len(out['result']['result']['result']['partial_constructions'])==1
 a=list(base);a[a.index('--given')+1]=str(F/'review-fixture/local-partial.json');out=cli('local-five-steps',a)
 assert out['result']['result']['result']['status']=='budget-stop' and not out['result']['result']['result']['partial_constructions']
 a=list(base);a[a.index('--goal')+1]=str(F/'review-fixture/wrong-goal.json');cli('wrong-goal',a,expected=2)
 a=list(base);a[a.index('--given')+1]=str(F/'review-fixture/forged-given.json');cli('raw-derived-certificate',a,expected=2)
 a=list(base);a[a.index('--request')+1]='-';out=cli('stdin-request',a,input=json.dumps(request))
 assert out['result']['result']['result']['result']['product']==28
 a=list(base)
 for k,v in [('--given','euler-given'),('--request','euler-request'),('--goal','euler-goal')]:a[a.index(k)+1]=str(F/('review-fixture/'+v+'.json'))
 a[a.index('--max-steps')+1]='3';a[a.index('--checker-budget')+1]='3'
 out=cli('inherited-Euler',a)
 assert out['execution_cwd']==str(V) and out['execution_route']=='Source-Euler389-historical-policy-view'
 assert out['result']['result']['result']['status']=='constructed' and out['result']['result']['result']['checker_calls']==3
 for flag in ('--c','--co','--con','--conf','--confi','--config'):
  for equal in (False,True):
   args=[flag+'=other.json']if equal else[flag,'other.json']
   cli('config-override-'+flag[2:]+('-equals'if equal else'-separate'),['run','--directory',str(V),'--',*args,'info'],expected=2)
 # A candidate in the full live fixture must reject before every route.
 bad=deepcopy(admission);bad.update(status='CANDIDATE-NATIVE-COMPOSITION',root_adjudicated=False)
 write(ap,bad);cfg['native_recorder_principal_extension']['admission']=pin(ap)
 # Deliberately do not rewrite the bound configuration: the changed pinned
 # admission must be detected, not accepted through a changed view/config.
 cli('changed-admission-pin',base,expected=2)
 write(ap,admission)
 # No byte from a primary file was mutated: the fixture uses copies and the
 # historical view hardlinks only these disposable copies.
 result=dict(schema='Theory415IndependentIsolatedPolicyLaunchReview-v1',status='PASS',cases=rows,
             policy_source=dict(path=POLICY,bytes=(R/POLICY).stat().st_size,sha256=EXPECTED_POLICY),
             actual_policy_cli=True,synthetic_admission_only=True,root_live_admission=False,
             full_current_admission_checked=True,distinct_live_and_historical_policy_domains=True,
             fixed_contract_unchanged=True,public_postactivation_tests_still_required=True,automatic_promotions=0)
 (O/'isolated-policy-results-v1.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(dict(status='PASS',actual_cli_cases=len(rows))))
finally:
 # Remove only the two deliberately allocated review-owned disposable trees.
 for p in (V,F):
  if p.exists():assert p.parent==O;shutil.rmtree(p)
