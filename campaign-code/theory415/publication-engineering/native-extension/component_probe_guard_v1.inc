
def validate_component_probe_receipts(native,read,pin,adoption):
 """Exact private execution evidence; it is not a subprocess or public run."""
 from native_admission_v2 import ENGINE_CONTRACT,validate_native
 a=validate_native(dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=adoption['native_composition_admission']),read,pin)
 deps={r['path']:r['sha256']for r in a['dependencies']}
 expected={'fresh-positive':('constructed',2,2),'fresh-negative-seed':('constructed',2,2),'fresh-zero':('constructed',2,2),
  'global-zero':('budget-stop',0,0),'global-one':('budget-stop',1,1),'local-recorder-stop':('budget-stop',1,0),'planner-one':('budget-stop',0,0),
  'scaled-bound':('no-certificate',2,1),'nonrelation-even-at-zero':('no-certificate',2,1),'wrong-receiver':('no-certificate',2,1),'boolean-operand':('no-certificate',1,0)}
 probes=native['native_execution_probes'];need(type(probes)is list and len(probes)==len(expected) and {p['case']for p in probes}==set(expected),'Exact positive/changed/zero/partial/hostile native suite required')
 total=0
 for p in probes:
  receipt=read(p['receipt']['path']);execution=receipt['execution'];plan=receipt['plan']
  need(execution['schema']=='Theory261ObjectBoundExecution-v1' and type(execution['automatic_promotions'])is int and execution['automatic_promotions']==0,'Native receipt authority/schema differs')
  need(type(execution['checker_calls'])is int and type(execution['checker_budget'])is int and 0<=execution['checker_calls']<=execution['checker_budget'],'Native callback budget differs')
  partials=execution['partial_constructions'];need(type(partials)is dict,'Exact retained partial construction map required')
  actual=(execution['status'],execution['checker_calls'],len(partials))
  need(actual==expected[p['case']]==(p['status'],p['checker_calls'],p['partial_constructions']),'Private native case result differs from exact receipt')
  costs=receipt['measured_primitive_costs'];need(costs==p['primitive_costs'] and set(costs)=={'recorder_invocations','source_steps','recorder_steps','principal_constructor_attempts'} and all(type(v)is int and v>=0 for v in costs.values()),'Primitive-cost accounting differs')
  need(plan['rules_digest']==ENGINE_CONTRACT and type(plan['automatic_promotions'])is int and plan['automatic_promotions']==0,'Executed engine contract changed')
  need(type(plan['source_pins'])is dict and all(deps.get(path)==digest for path,digest in plan['source_pins'].items()),'Executed native dependencies differ from root admission')
  total+=execution['checker_calls']
 need(total==15,'Literal eleven-case callback total differs')
 router=read(native['private_router_execution']['path'])
 need(router['mode']=='explicit-native-execution' and router['checker_budget']==2,'Private router execution mode/budget differs')
 execution=router['result'];plan=router['envelope']['plan']
 need(execution['schema']=='Theory261ObjectBoundExecution-v1' and execution['status']=='constructed' and type(execution['checker_calls'])is int and execution['checker_calls']==2 and execution['automatic_promotions']==0,'Private router exact execution differs')
 need(router['envelope']['component']=='RecorderPrincipal415' and router['envelope']['automatic_promotions']==0 and plan['rules_digest']==ENGINE_CONTRACT,'Private router component/contract changed')
 need(all(deps.get(path)==digest for path,digest in plan['source_pins'].items()),'Private router engine dependencies differ')
 need(native['actual_native_checker_calls']==total+execution['checker_calls']==17,'Component and private-router callback total differs')
 need(native['engine_contract_digest']==ENGINE_CONTRACT and native['canonical_component_module']=='admitted_recorder_principal415','Canonical engine loader identity changed')
 need(native['local_supporting_engine_rules']==24 and native['local_supporting_engine_interfaces']==33 and native['separate_Euler_engine_rules']==25 and native['separate_Euler_engine_interfaces']==33,'Independent component engine counts differ')
 return dict(private_component_cases=len(probes),private_router_cases=1,checker_calls=total+2,public_execution_inferred=False)


def validate_independent_runtime_role_map(adoption,read,pin):
 from native_admission_v2 import exact
 mapping=exact(adoption.get('runtime_role_map'),pin,'runtime role map')
 need(re.fullmatch(r'campaign-code/theory415/(?:runtime|review-runtime)/publication-role-map-v[1-9][0-9]*\.json',mapping['path'])is not None,'Unexpected explicit runtime role-map owner/version')
 review_ref=exact(adoption.get('independent_runtime_review'),pin,'independent runtime review')
 need(re.fullmatch(r'campaign-code/theory415/review-runtime/advisory-review-v[1-9][0-9]*\.json',review_ref['path'])is not None,'Fresh independent runtime review role required')
 review=read(review_ref['path']);zero(review,'independent runtime review')
 need(review.get('status')=='PASS-ADVISORY' and review.get('root_adjudicated')is False and review.get('independent_of_primary')is True,'Independent runtime authority/status differs')
 need(review.get('reviewed_publication_role_map')==mapping,'Independent review does not bind this exact runtime role map')
 roles=read(mapping['path']);zero(roles,'runtime role map')
 need(roles.get('root_adjudicated')is False,'Candidate runtime role map may not self-admit')
 need(roles['roles']=={k:v for k,v in adoption['roles'].items()if k!='root_contracts'},'Adopted role pins differ from independently reviewed runtime map')
 return dict(independent_review=review_ref,runtime_role_map=mapping)
