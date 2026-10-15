"""Independent changed native execution and rejection-boundary review."""
from pathlib import Path
from hashlib import sha256
from dataclasses import replace
import copy,gzip,importlib.util,json,sys,types,subprocess
R=Path.cwd();O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
def load(path,name):
 spec=importlib.util.spec_from_file_location(name,R/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
router=load('campaign-code/theory415/runtime/current_atlas_search_415.py','reviewed_proposed_router415')
doc=json.loads((R/'campaign-code/theory415/runtime/native/candidate-admission-v1.json').read_text())
router.validate_admission(doc,candidate=True);C=router.component(doc)
from theory258_constructors import GuardError
from theory261_search import step,ref,digest
seed=json.loads((R/'campaign-code/theory415/root/marking/sixty-quartic-principal-request-v1.json').read_text())
seed['divisor_coefficients']=[-3*x for x in seed['divisor_coefficients']]
def given(a=3,b=5,budget=20000000,s=None):
 return [dict(id='new_product',type=router.RAWS[0],value=dict(schema='Theory415BinaryMultiplicationRecorderRequest-v1',left=a,right=b,recorder_step_budget=budget)),dict(id='new_relation',type=router.RAWS[1],value=copy.deepcopy(seed if s is None else s))]
def goal():return dict(output_type=router.OUTPUT,alternatives=[step(router.RULES[1],step(router.RULES[0],ref('new_product')),ref('new_relation'))],accepted_statuses=['constructed','obstructed'],label=router.INTERFACE)
nonrel=copy.deepcopy(seed);nonrel['divisor_coefficients']=[0]*60;nonrel['divisor_coefficients'][-1]=1
huge=copy.deepcopy(seed);huge['divisor_coefficients']=[10000*x for x in seed['divisor_coefficients']]
cases=[('new-product',given(),2,2,'constructed'),('new-zero',given(0,9),2,2,'constructed'),
 ('one-callback',given(),1,2,'budget-stop'),('local-three-steps',given(budget=3),2,2,'budget-stop'),
 ('invalid-seed-at-zero',given(0,9,s=nonrel),2,2,'no-certificate'),
 ('scaled-coefficient-bound',given(3,5,s=huge),2,2,'no-certificate'),
 ('planning-budget-one',given(),2,1,'budget-stop')]
(O/'native-frozen-cases-v1.json').write_text(json.dumps(dict(schema='Theory415ReviewerNativeCases-v1',before_execution=True,cases=[dict(case=n,given=g,checker_budget=b,max_steps=m,expected_status=s)for n,g,b,m,s in cases],automatic_promotions=0),indent=2)+'\n')
rows=[]
for name,objects,budget,steps,status in cases:
 eng=C.engine(objects);router.verify_engine(eng,doc);plan=eng.plan(goal(),max_steps=steps)
 assert eng._rules_digest=='c2d0112a1080a068fec16f567806e445751bebd6209b1c0e2127b45595b2efa3'
 counters=dict(recorder_invocations=0,principal_constructor_attempts=0)
 oldr,oldp=C.recorder.execute,C.principal.construct
 def recorder(q):counters['recorder_invocations']+=1;return oldr(q)
 def principal(q):counters['principal_constructor_attempts']+=1;return oldp(q)
 C.recorder.execute=recorder;C.principal.construct=principal
 try:out=eng.execute(plan,goal=goal(),reviewer='fresh-independent-runtime-reviewer',evidence='review-runtime/native-frozen-cases-v1.json',checker_budget=budget)
 finally:C.recorder.execute=oldr;C.principal.construct=oldp
 router.verify_engine(eng,doc);assert out['status']==status,(name,out['status'])
 counters.update(source_steps=0,recorder_steps=0)
 for event in out['events']:
  v=event['result']['value'];execution=v.get('execution',v.get('partial',{}))
  for key in ('source_steps','recorder_steps'):counters[key]+=execution.get(key,0)
  if 'rule_counts'in execution:assert execution['recorder_steps']==sum(execution['rule_counts'])
 if status=='constructed':
  answer=out['result'];n=objects[0]['value']['left']*objects[0]['value']['right']
  assert answer['product']==n and answer['scaled_divisor']==[n*x for x in seed['divisor_coefficients']]
  data=json.loads((R/C.principal.DATA).read_text());powers=[0]*len(data['generator_functions'])
  for f in answer['rational_function']['factors']:powers[f['index']]=f['exponent']
  assert C.principal.rowmul(powers,data['function_divisors'])==answer['scaled_divisor']
  assert sum(x*y for x,y in zip(powers,data['homogeneous_weights']))==0
  assert out['checker_calls']==2 and counters['principal_constructor_attempts']==2
 if name=='one-callback':assert out['checker_calls']==1 and len(out['partial_constructions'])==1 and counters['principal_constructor_attempts']==0
 if name=='local-three-steps':assert out['checker_calls']==1 and not out['partial_constructions'] and counters['principal_constructor_attempts']==0
 if name=='planning-budget-one':assert out['checker_calls']==0 and not out['partial_constructions'] and sum(counters.values())==0
 if name=='scaled-coefficient-bound':assert len(out['partial_constructions'])==1
 raw=(json.dumps(dict(given=objects,goal=goal(),plan=plan,execution=out,measured_primitive_costs=counters),sort_keys=True)+'\n').encode()
 p=O/f'native-{name}-execution-v1.json.gz';p.write_bytes(gzip.compress(raw,mtime=0))
 rows.append(dict(case=name,status=status,checker_calls=out['checker_calls'],partial_constructions=len(out['partial_constructions']),primitive_costs=counters,receipt=dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())))
guards=[]
def reject(label,fn):
 try:fn()
 except (ValueError,GuardError,TypeError,KeyError)as e:guards.append(dict(case=label,status='rejected',reason=str(e)));return
 raise AssertionError('Unexpected acceptance: '+label)
reject('candidate-public-admission',lambda:router.validate_admission(doc))
for typ in ['RecordedIntegerProduct415','PrincipalPower60_415','RecorderPartial415','Source']:
 reject('raw-'+typ,lambda typ=typ:C.engine([dict(id='forged',type=typ,value={'product':15})]))
e=C.engine(given());p=e.plan(goal(),max_steps=2);badgoal=goal();badgoal['label']='changed-expectation'
reject('separately-expected-goal',lambda:e.execute(p,goal=badgoal,reviewer='r',evidence='e',checker_budget=2))
wrong=copy.deepcopy(p);wrong['candidates'][0]['steps'][-1]['inputs'].reverse();wrong['digest']=digest({k:v for k,v in wrong.items()if k!='digest'})
reject('rehashed-reordered-plan',lambda:e.execute(wrong,goal=goal(),reviewer='r',evidence='e',checker_budget=2))
e=C.engine(given());e._rules[router.RULES[1]]=replace(e._rules[router.RULES[1]],contract_id='changed')
reject('changed-callback-contract',lambda:router.verify_engine(e,doc))
other=load(router.COMPONENT,'noncanonical_loader415');e=other.engine(given());assert e._rules_digest!=doc['engine_contract_digest']
reject('noncanonical-module-digest',lambda:router.verify_engine(e,doc))
for label,argv in [
 ('candidate-public-CLI',['./campaign-code/theory361/run-python.sh','-B','campaign-code/theory415/runtime/current_atlas_search_415.py','--config','campaign-code/theory415/runtime/native/candidate-public-config-v1.json','info']),
 ('candidate-flag-not-exposed',['./campaign-code/theory361/run-python.sh','-B','campaign-code/theory415/runtime/current_atlas_search_415.py','--candidate','info'])]:
 r=subprocess.run(argv,capture_output=True,text=True,timeout=120);assert r.returncode==2
 (O/(label+'-output-v1.json')).write_text(json.dumps(dict(command=argv,exit_code=r.returncode,stdout=r.stdout,stderr=r.stderr),indent=2)+'\n')
 guards.append(dict(case=label,status='rejected',exit_code=2))
(O/'native-changed-results-v1.json').write_text(json.dumps(dict(schema='Theory415IndependentNativeChangedReview-v1',status='PASS',checks=rows,guards=guards,local_engine_rules=24,local_engine_interfaces=33,engine_contract_digest=doc['engine_contract_digest'],public_admission=False,automatic_promotions=0,primitive_cost_units_separate=True),indent=2)+'\n')
print(json.dumps(dict(status='PASS',native_cases=len(rows),guards=len(guards))))
