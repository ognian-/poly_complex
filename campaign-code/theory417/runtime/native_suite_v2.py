from common417_v1 import *
import sys,copy,datetime
sys.path.insert(0,str(ROOT/'apoly'))
C=module(pin(D/'native_component_v1.py'),'theory417_native_principal_product')
from theory261_search import step,ref,digest

def goal():return dict(output_type=C.OUTPUT,alternatives=[step(C.RULE_NAMES[1],step(C.RULE_NAMES[0],ref('divisor')),ref('factor'))],accepted_statuses=['constructed','obstructed'],label=C.INTERFACE)
def given(request=None,factor=1):
 data=read('campaign-code/theory417/root/marking/product312-compilation-v1.json')
 return [dict(id='divisor',type='PrincipalRelation174_417',value=copy.deepcopy(request or read(D/'requests/principal174-positive-v1.json'))),dict(id='factor',type='OriginalFixedFactor417',value=dict(schema='Theory417OriginalFactorRequest-v1',receiver='Theory409-fixed-K3-abelian-catalog352-v1',factor=factor,fixed_F_ideal=data['actual_F_ideals'][str(factor)]))]
def execute(objects,budget=2,max_steps=2):
 eng=C.engine(objects);plan=eng.plan(goal(),max_steps=max_steps)
 calls=[0];producer=C.principal_producer
 def measured_producer():
  m,spec=producer();original=m.construct
  def measured_request(request):calls[0]+=1;return original(request)
  m.construct=measured_request;return m,spec
 C.principal_producer=measured_producer
 try:out=eng.execute(plan,goal=goal(),reviewer='Theory417-runtime-self-review',evidence='campaign-code/theory417/runtime/native/frozen-cases-v2.json',checker_budget=budget)
 finally:C.principal_producer=producer
 eng._verify()
 costs={}
 for event in out['events']:
  for k,v in event['result']['value'].get('primitive_costs',{}).items():costs[k]=costs.get(k,0)+v
 costs["principal_constructor_calls"]=calls[0]
 costs["pullback_callback_attempts"]=sum(e["step"]["rule"]==C.RULE_NAMES[1] for e in out["events"])
 return dict(plan=plan,result=out,primitive_costs=costs)
def main():
 req=read(D/'requests/principal174-positive-v1.json');degree=read('campaign-code/theory417/root/marking/principal174-new_degree10-request-v1.json');extended=read('campaign-code/theory417/root/marking/principal174-all_basis_mixture-request-v1.json')
 base=given();badfactor=copy.deepcopy(base);badfactor[1]['value']['fixed_F_ideal']=['changed ideal'];boolean=copy.deepcopy(base);boolean[1]['value']['factor']=True
 cases=[('quartic-factor1',base,2,2,'constructed'),('degree10-factor2',given(degree,2),2,2,'constructed'),('signed-mixed-function',given(dict(req,divisor_coefficients=[-3*x for x in req['divisor_coefficients']])),2,2,'constructed'),('zero',given(dict(req,divisor_coefficients=[0]*192)),2,2,'constructed'),('callback-zero',base,0,2,'budget-stop'),('callback-one',base,1,2,'budget-stop'),('planner-one',base,2,1,'budget-stop'),('extended-useful-partial',given(extended),2,2,'obstructed'),('changed-K3',given(dict(req,receiver='changed-K3')),2,2,'no-certificate'),('nonrelation',given(dict(req,divisor_coefficients=[1]+[0]*191)),2,2,'no-certificate'),('changed-factor-ideal',badfactor,2,2,'no-certificate'),('boolean-factor',boolean,2,2,'no-certificate')]
 frozen=put('native/frozen-cases-v2.json',dict(schema='Theory417FrozenNativeCases-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_execution=True,goal=goal(),cases=[dict(name=n,given=g,checker_budget=b,max_steps=m,expected_status=s)for n,g,b,m,s in cases],automatic_promotions=0))
 rows=[]
 for n,g,b,m,s in cases:
  out=execute(g,b,m);assert out['result']['status']==s,(n,out['result']['status'],s)
  if n=='callback-one':assert len(out['result']['partial_constructions'])==1
  if n=='extended-useful-partial':assert out['result']['result']['actual_function']['function']['cofactor_function_factors']
  rows.append(dict(name=n,status=s,checker_calls=out['result']['checker_calls'],primitive_costs=out['primitive_costs'],execution=put('native/'+n+'-execution-v2.json.gz',out)))
  print(n,s,out['result']['checker_calls'],flush=True)
 e=C.engine(base);extra=[]
 probes=[]
 injected=copy.deepcopy(base);injected[0]['type']='ConstructedFunction174_417';probes.append(('raw-constructed-function',lambda:C.engine(injected)))
 injected_field=copy.deepcopy(base);injected_field[0]['value']['function']={'oracle':True};probes.append(('raw-extra-function-field',lambda:execute(injected_field)))
 plan=e.plan(goal(),max_steps=2);tampered=copy.deepcopy(plan);tampered['candidates'][0]['expression']['inputs'][0]['rule']='oracle';probes.append(('changed-plan',lambda:e.execute(tampered,goal=goal(),reviewer='self',evidence='frozen',checker_budget=2)))
 probes.append(('boolean-budget',lambda:e.execute(plan,goal=goal(),reviewer='self',evidence='frozen',checker_budget=True)))
 built=C.construct_function([req])['value'];built['principal_response']['function']['numerator_degree_before_cancellation']+=1;probes.append(('nonscalar-intermediate-tamper',lambda:C.pullback_function([built,base[1]['value']])))
 for name,fn in probes:
  try:
   value=fn();ok=type(value)is dict and value.get('result',{}).get('status')=='no-certificate';reason='Rejected by executed receiver guards'
  except (ValueError,TypeError,KeyError)as exc:ok=True;reason=str(exc)
  assert ok,name;extra.append(dict(name=name,status='PASS-REJECTED',reason=reason))
 put('native-review-v2.json',dict(schema='Theory417NativeSelfReview-v1',status='PASS',cases=rows,guard_cases=extra,frozen_cases=frozen,automatic_promotions=0,local_supporting_engine_rules=len(e._rules),local_supporting_engine_interfaces=len(e._interfaces),inherited_counts=dict(Source_rules=427,Source_interfaces=439,Euler389_rules=3,Euler389_interfaces=1,Recorder415_rules=2,Recorder415_interfaces=1,RecorderContinuation416_rules=2,RecorderContinuation416_interfaces=1,total_rules=434,total_interfaces=442),candidate_additional_rules=2,candidate_additional_interfaces=1,proposed_current_rule_union=436,proposed_current_interface_union=443,admitted_new_native_ports=0,cross_component_casts=0,engine_contract_digest=e._rules_digest,dependencies=[pin(p)for p in sorted(e._pins)],remaining='Fixed explicit two-step construction, no general AST/program interpreter; pre/post snapshots do not certify permanent ABA rejection or atomic concurrent snapshots.'))
 put('native/public-ready-given-v2.json',base);put('native/public-ready-goal-v2.json',goal());put('native/public-ready-request-v2.json',dict(interface=C.INTERFACE,inputs=['divisor','factor']))
 print('PASS native controls')
if __name__=='__main__':main()
