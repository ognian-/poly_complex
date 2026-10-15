"""Validate exact417 full174-function/original-product receipts without replay."""
from native_admission_v4 import validate_native,exact,ENGINE_CONTRACT,COMPONENT

def need(ok,message):
 if not ok:raise ValueError(message)
def zero(value,label):need(type(value.get('automatic_promotions'))is int and value['automatic_promotions']==0,label+' promotion boundary')
def validate_component_probe_receipts(native,read,pin,adoption):
 a=validate_native(dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=adoption['native_composition_admission']),read,pin)
 deps={x['path']:x['sha256']for x in a['dependencies']};ref=exact(native['native_component_self_review'],pin,'417 component self-review');review=read(ref['path']);zero(review,'self-review')
 need(review['schema']=='Theory417NativeSelfReview-v1'and review['status']=='PASS'and review['engine_contract_digest']==ENGINE_CONTRACT,'Native self-review identity')
 expected={'quartic-factor1':('constructed',2),'degree10-factor2':('constructed',2),'signed-mixed-function':('constructed',2),'zero':('constructed',2),'callback-zero':('budget-stop',0),'callback-one':('budget-stop',1),'planner-one':('budget-stop',0),'extended-useful-partial':('obstructed',2),'changed-K3':('no-certificate',1),'nonrelation':('no-certificate',1),'changed-factor-ideal':('no-certificate',2),'boolean-factor':('no-certificate',2)}
 rows=review['cases'];need(len(rows)==len(expected)and{x['name']for x in rows}==set(expected),'Exact417 native case portfolio')
 frozen=read(exact(review['frozen_cases'],pin,'native frozen cases')['path']);need(frozen['before_execution']is True and{x['name']for x in frozen['cases']}==set(expected),'Prospective native portfolio')
 costs={'cycle_assignments','explicit_dependency_checks','geometric_pullback_calls','matrix_multiply_add_terms','matrix_vector_products','principal_constructor_calls','pullback_callback_attempts'}
 def plan_check(plan):
  zero(plan,'plan');need(plan['schema']=='Theory261ObjectBoundPlan-v1'and plan['rules_digest']==ENGINE_CONTRACT,'Native plan engine')
  need(type(plan['source_pins'])is dict and plan['source_pins']and all(deps.get(p)==h for p,h in plan['source_pins'].items()),'Private dependency outside root admission')
 def execution_check(ex):
  zero(ex,'execution');need(ex['schema']=='Theory261ObjectBoundExecution-v1'and type(ex['checker_calls'])is int and type(ex['checker_budget'])is int and 0<=ex['checker_calls']<=ex['checker_budget'],'Execution callback budget')
  need(type(ex['partial_constructions'])is dict,'Retained construction map')
 total=0
 for row in rows:
  rc=read(exact(row['execution'],pin,'native case execution')['path']);ex=rc['result'];plan_check(rc['plan']);execution_check(ex);name=row['name']
  need((ex['status'],ex['checker_calls'])==expected[name]==(row['status'],row['checker_calls']),'Native case verdict')
  c=rc['primitive_costs'];need(c==row['primitive_costs']and set(c)<=costs and all(type(v)is int and v>=0 for v in c.values()),'Primitive cost vocabulary/counts')
  need(c['principal_constructor_calls']==(0 if name in('callback-zero','planner-one')else 1),'Actual principal invocation count')
  need(c['pullback_callback_attempts']==int(ex['checker_calls']==2),'Actual pullback attempt count')
  summed={}
  for event in ex['events']:
   for k,v in event['result']['value'].get('primitive_costs',{}).items():summed[k]=summed.get(k,0)+v
  for k in costs-{'principal_constructor_calls','pullback_callback_attempts'}:need(c.get(k,0)==summed.get(k,0),'Primitive event accounting '+k)
  if name in('callback-zero','planner-one'):need(not any(c.values())and not ex['partial_constructions'],'Zero-execution case incurred hidden cost')
  if name=='callback-one':need(len(ex['partial_constructions'])==1 and c['matrix_vector_products']==7 and c['matrix_multiply_add_terms']==119928,'One-callback actual function/cost')
  if ex['status']=='constructed':
   value=ex['result'];need(value['sort']=='OriginalProductPullback417'and len(value['cycle_coefficients'])==352 and not any(value['source_divisor_coefficients'][174:]),'Original352 support guard')
   need(value['rational_function']['exact_function']and c['geometric_pullback_calls']==1 and c['cycle_assignments']==174,'Actual geometric function pullback')
  if name=='extended-useful-partial':need(ex['result']['actual_function']['function']['cofactor_function_factors']and any(ex['result']['remaining_extended_coefficients'])and c['geometric_pullback_calls']==0,'Extended actual function partial/support obstruction')
  total+=ex['checker_calls']
 need(len(review['guard_cases'])==5 and all(x['status']=='PASS-REJECTED'for x in review['guard_cases']),'Native injection/tamper guards')
 router=read(exact(native['private_router_execution'],pin,'private417 router execution')['path']);execution_check(router['result']);plan_check(router['envelope']['plan']);zero(router['envelope'],'router envelope')
 need(router['mode']=='explicit-native-execution'and router['checker_budget']==2 and router['envelope']['component']==COMPONENT and router['result']['status']=='constructed'and router['result']['checker_calls']==2,'Private exact router invocation')
 need(total==17,'Exact case callback sum');need(native['supporting_engine_component']==COMPONENT and native['engine_contract_digest']==ENGINE_CONTRACT,'Native API component identity')
 for x in(native,review):need((x['local_supporting_engine_rules'],x['local_supporting_engine_interfaces'])==(24,33),'Isolated support counts')
 need(review['inherited_counts']==dict(Source_rules=427,Source_interfaces=439,Euler389_rules=3,Euler389_interfaces=1,Recorder415_rules=2,Recorder415_interfaces=1,RecorderContinuation416_rules=2,RecorderContinuation416_interfaces=1,total_rules=434,total_interfaces=442),'Inherited component prefix')
 need((review['candidate_additional_rules'],review['candidate_additional_interfaces'],review['proposed_current_rule_union'],review['proposed_current_interface_union'])==(2,1,436,443),'Proposed counts')
 return dict(private_component_cases=12,private_router_cases=1,checker_calls=total+2,public_execution_inferred=False,automatic_promotions=0)
