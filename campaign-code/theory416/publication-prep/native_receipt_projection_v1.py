"""Check the exact 416 private continuation receipts without replay or promotion."""
from native_admission_v3 import validate_native,exact,ENGINE_CONTRACT,COMPONENT

def need(ok,message):
 if not ok:raise ValueError(message)

def zero(value,label):
 need(type(value.get('automatic_promotions'))is int and value['automatic_promotions']==0,label+' promotion boundary')

def validate_component_probe_receipts(native,read,pin,adoption):
 a=validate_native(dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=adoption['native_composition_admission']),read,pin)
 deps={x['path']:x['sha256']for x in a['dependencies']}
 ref=exact(native.get('native_component_self_review'),pin,'416 component self-review')
 review=read(ref['path']);zero(review,'component self-review')
 need(review['schema']=='Theory416NativeSelfReview-v1' and review['status']=='PASS','Wrong416 native self-review schema/status')
 need(review['engine_contract_digest']==ENGINE_CONTRACT,'Wrong416 self-review engine contract')
 expected={'zero-product-nonrelation':('no-certificate',2),'sealed-continuation':('constructed',2),
  'negative-cofactor-seed':('constructed',2),'callback-zero':('budget-stop',0),
  'callback-one':('budget-stop',1),'local-one':('budget-stop',1),'planner-one':('budget-stop',0),
  'history-tamper':('no-certificate',1),'input-substitution':('no-certificate',1),
  'boolean-head':('no-certificate',1),'unknown-checkpoint-field':('no-certificate',1),
  'wrong-principal-receiver':('no-certificate',2),'nonrelation-seed':('no-certificate',2)}
 rows=review['cases']
 need(type(rows)is list and len(rows)==len(expected) and {x['name']for x in rows}==set(expected),'Exact416 positive/partial/hostile case set required')
 costs={'additional_recorder_steps','final_validation_source_steps','initial_validation_source_steps',
  'new_source_instructions','principal_constructor_calls','source_transition_probes',
  'speculative_budget_probe_count','total_source_transition_calls','total_validation_source_steps'}
 def plan_check(plan):
  zero(plan,'native plan');need(plan['schema']=='Theory261ObjectBoundPlan-v1' and plan['rules_digest']==ENGINE_CONTRACT,'Native plan schema/engine differs')
  need(type(plan['source_pins'])is dict and plan['source_pins'] and all(deps.get(path)==digest for path,digest in plan['source_pins'].items()),'Private execution dependency not in explicit current admission')
 def execution_check(execution):
  zero(execution,'native execution')
  need(execution['schema']=='Theory261ObjectBoundExecution-v1' and type(execution['checker_calls'])is int and type(execution['checker_budget'])is int and 0<=execution['checker_calls']<=execution['checker_budget'],'Native execution budget/schema differs')
  need(type(execution['partial_constructions'])is dict,'Exact retained partial map required')
 total=0
 for row in rows:
  reference=exact(row['execution'],pin,'native case execution');receipt=read(reference['path'])
  execution=receipt['result'];execution_check(execution);plan_check(receipt['plan'])
  need((execution['status'],execution['checker_calls'])==expected[row['name']]==(row['status'],row['checker_calls']),'Native case result differs')
  cost=receipt['primitive_costs']
  need(cost==row['primitive_costs'] and set(cost)==costs and all(type(v)is int and v>=0 for v in cost.values()),'Primitive cost receipt differs')
  need(cost['total_validation_source_steps']==cost['initial_validation_source_steps']+cost['final_validation_source_steps'],'Validation replay accounting differs')
  need(cost['total_source_transition_calls']==cost['total_validation_source_steps']+cost['source_transition_probes'],'Total source transition accounting differs')
  need(cost['source_transition_probes']==cost['new_source_instructions']+cost['speculative_budget_probe_count'],'Source probe accounting differs')
  if execution['status']=='constructed':need(cost['principal_constructor_calls']==2,'Seed and scaled constructor must both execute')
  if row['name'] in ('callback-zero','planner-one'):need(not any(cost.values()),'Zero callback execution incurred hidden cost')
  total+=execution['checker_calls']
 router_ref=exact(native.get('private_router_execution'),pin,'private416 router execution');router=read(router_ref['path'])
 need(router['mode']=='explicit-native-execution' and type(router['checker_budget'])is int and router['checker_budget']==2,'Private router mode/budget differs')
 execution_check(router['result']);plan_check(router['envelope']['plan']);zero(router['envelope'],'router envelope')
 need(router['envelope']['component']==COMPONENT and router['result']['status']=='constructed' and router['result']['checker_calls']==2,'Wrong private router execution')
 need(native['actual_native_checker_calls']==total+2==18,'Literal416 private callback total differs')
 need(native['supporting_engine_component']==COMPONENT and native['engine_contract_digest']==ENGINE_CONTRACT,'Native bridge component/engine identity differs')
 for obj in (native,review):
  need((obj['local_supporting_engine_rules'],obj['local_supporting_engine_interfaces'])==(24,33),'416 isolated support engine count differs')
 for key,n in [('inherited_Source_rules',427),('inherited_Source_interfaces',439),('inherited_Euler389_rules',3),('inherited_Euler389_interfaces',1),('inherited_Recorder415_rules',2),('inherited_Recorder415_interfaces',1),('inherited_current_rule_union',432),('inherited_current_interface_union',441),('candidate_additional_rules',2),('candidate_additional_interfaces',1),('proposed_current_rule_union',434),('proposed_current_interface_union',442)]:
  need(type(review[key])is int and review[key]==n,'416 self-review count differs: '+key)
 return dict(private_component_cases=len(rows),private_router_cases=1,checker_calls=total+2,public_execution_inferred=False,automatic_promotions=0)
