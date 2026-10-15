"""Explicit Theory415 evidence adoption; immutable receipts are never rewritten.

All functions are read-only. Root must adopt the exact role pins before these
views can be consumed by publication or closure. No latest-version discovery.
"""
import copy, json, re
from pathlib import Path
D='campaign-code/theory415/'
ADOPTION=D+'root/publication-evidence-adoption-v1.json'
ROLES={
 'runtime':D+'review-runtime/review-v1.json',
 'reviewed_contracts':D+'review-runtime/candidate-service-contract-proposals-v1.json',
 'root_contracts':D+'root/candidate-service-contracts-v1.json',
 'native':D+'review-runtime/native-api-review-v1.json',
 'evaluation':D+'review-runtime/trajectory/evaluation-v1.json',
 'qualification':D+'review-runtime/trajectory/publication-qualification-v1.json',
 'scope':D+'review-runtime/trajectory/scope-qualification-v1.json',
 'model_card':D+'review-runtime/trajectory/model-card-v1.json',
 'canonical':D+'review-runtime/trajectory/canonical-trajectories-v1.json.gz',
}
COUNTS=('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')
def need(ok, message):
 if not ok: raise ValueError(message)
def zero(x,label):
 need(type(x.get('automatic_promotions')) is int and x['automatic_promotions']==0,label+' promotion boundary')
def pin_tree(value,pin):
 if type(value) is dict:
  if {'path','bytes','sha256'}<=value.keys():
   need(pin(value['path'])=={k:value[k]for k in ('path','bytes','sha256')},'Changed evidence: '+value['path'])
  for v in value.values():pin_tree(v,pin)
 elif type(value) is list:
  for v in value:pin_tree(v,pin)
def load_adoption(read,pin):
 a=read(ADOPTION)
 need(a.get('schema')=='Theory415PublicationEvidenceAdoption-v1' and a.get('root_adjudicated') is True and a.get('adjudicated_by')=='root','Explicit root evidence adoption required')
 zero(a,'evidence adoption')
 need(a.get('arithmetic_or_execution_changed') is False and a.get('new_mathematical_authority') is False,'Evidence routing cannot change arithmetic or authority')
 need(set(a['roles'])==set(ROLES),'Evidence role set differs')
 need(type(a.get('role_owners'))is dict and set(a['role_owners'])==set(ROLES),'Exact explicit evidence role-owner map required')
 for role,default in ROLES.items():
  owner=a['role_owners'][role]
  need(owner==('root'if role=='root_contracts'else owner) and (owner=='root'if role=='root_contracts'else owner in ('runtime','review-runtime')),'Wrong explicit evidence role owner')
  if role!='root_contracts':default=default.replace('/review-runtime/','/'+owner+'/')
  ref=a['roles'][role];stem=re.sub(r'-v[1-9][0-9]*\.json(?:\.gz)?$','',default)
  need(type(ref)is dict and set(ref)=={'path','bytes','sha256'} and re.fullmatch(re.escape(stem)+r'-v[1-9][0-9]*\.json'+(r'\.gz'if default.endswith('.gz')else ''),ref['path'])is not None,'Wrong explicit evidence role path: '+role)
  need(ref==pin(ref['path']),'Explicit evidence role pin differs: '+role)
 need(a['implementation']==pin(D+'publication-prep/publication_evidence_v2.py'),'Evidence bridge implementation changed')
 declared_native_additions(a,read,pin)
 validate_independent_runtime_role_map(a,read,pin)
 return a

def service_contract_bridge(read,pin,adoption,runtime,root_contract_ref):
 roles=adoption['roles']
 need(runtime==read(roles['runtime']['path']),'Runtime differs from exact adopted review')
 need(runtime['reviewed_contracts']==roles['reviewed_contracts'],'Runtime proposal pin differs')
 need(root_contract_ref==roles['root_contracts'],'Root service decision differs from exact adoption')
 proposal=read(roles['reviewed_contracts']['path']);root=read(root_contract_ref['path'])
 for obj,label in [(runtime,'runtime'),(proposal,'proposal'),(root,'root contract')]:zero(obj,label)
 need(runtime['schema']=='Theory415CandidateRuntimeAdmissionReview-v1' and runtime['status']=='PASS','Runtime review schema/status differs')
 need(proposal['schema']=='Theory415CandidateServiceContractProposals-v1' and proposal['root_adjudicated'] is False and proposal['root_admission_pending'] is True and proposal['mathematics_changed'] is False,'Proposal authority differs')
 need(root['schema']=='Theory415CandidateServiceContracts-v1' and root['root_adjudicated'] is True and root['root_admission_pending'] is True and root['mathematics_changed'] is False,'Root contract adoption differs')
 need(root['selection_input']==roles['reviewed_contracts'],'Root did not adopt the exact reviewed proposal')
 if 'reviewed_root_contract'in runtime:need(root.get('previous_revision')==runtime['reviewed_root_contract'],'Root historical contract lineage differs')
 need(root['services']==proposal['services'],'Root adopted a different service list')
 need(len(root['services'])==runtime['new_services'],'Current addition count differs')
 registry=read(runtime['proposed_service_registry']['path']);inherited=runtime['inherited_service_count']
 need(type(inherited)is int and inherited>=0 and len(registry['services'])==runtime['proposed_service_count']==runtime['total_services']==inherited+len(root['services']),'Runtime registry count differs')
 need(registry['services'][inherited:]==root['services'],'Runtime registry suffix differs from exact adopted service list')
 need(runtime['public_admission_performed'] is False and runtime['registry_mutated'] is False and type(runtime['admitted_native_ports']) is int and runtime['admitted_native_ports']==0,'Runtime prospective authority differs')
 for r in root['services']:
  need(r['native_source_port'] is False and r['native_composable'] is False and r['automatic_promotions']==0,'Checked contract became native')
 pin_tree(runtime,pin);pin_tree(root,pin);pin_tree(proposal,pin)
 return dict(runtime=roles['runtime'],reviewed_contracts=roles['reviewed_contracts'],root_contracts=root_contract_ref,exact_services_preserved=True,arithmetic_or_execution_changed=False)

def native_bridge(read,pin,adoption,runtime,native,capture):
 """Exact fresh native observation; counts derive from pinned opening configuration."""
 service_contract_bridge(read,pin,adoption,runtime,adoption['roles']['root_contracts'])
 need(native==read(adoption['roles']['native']['path']),'Native review differs from exact adopted review')
 need(native['schema']=='Theory415NativeAPIReview-v1' and native['status']=='PASS','Native schema/status differs');zero(native,'native')
 for packet in (native,runtime):
  need(packet['frozen_configuration']==capture['current_search'] and packet['frozen_manual']==capture['current_manual'],'Runtime/native frozen inputs differ from capture')
 pin_tree(native,pin)
 additions=declared_native_additions(adoption,read,pin)
 if additions==(2,1):validate_component_probe_receipts(native,read,pin,adoption)
 else:
  probes=native['native_execution_probes'];need(type(probes)is list and probes,'Fresh native execution probes required')
  for probe in probes:
   need(probe['passed']is True and type(probe['expected_exit_code'])is int,'Native probe adjudication missing')
   receipt=read(probe['receipt']['path'])
   need(type(receipt['exit_code'])is int and receipt['exit_code']==probe['expected_exit_code'],'Native probe exit differs')
 expected=expected_native_counts(adoption,read,pin,capture)
 for k,v in expected.items():need(type(native[k])is int and native[k]==v,'Native/capture count mismatch: '+k)
 return expected

def trajectory_v2_check(t,read,pin):
 """Fresh403 exact indexed traces, family holdouts and equal checker budgets.

The inherited function name is retained for caller compatibility. The403 v1
schema has no402 experiment IDs, service-mask quotas or fixed sample counts.
"""
 need(t['schema']=='Theory415TrajectoryEvaluation-v1' and t['status']=='PASS','Trajectory schema/status differs');zero(t,'trajectory')
 for k in ('training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed'):
  need(t[k]is False,'Trajectory readiness/authority differs: '+k)
 need(type(t['training_effective_sample_size'])is int and t['training_effective_sample_size']==0,'Training ESS differs')
 need(t['canonical_metadata_complete']is True,'Canonical metadata incomplete');pin_tree(t,pin)
 index=read(t['canonical_trajectories']['path']);zero(index,'trajectory index');pin_tree(index,pin)
 need(index['schema']=='Theory415CanonicalTrajectoryIndex-v1' and index['companion_receipts_grouped']is True and index['training_effective_sample_size']==0,'Canonical index boundary differs')
 rows=index['records'];need(len(rows)==t['raw_trajectory_records']==index['raw_records'],'Canonical trace count differs')
 keys=[(r['case'],r['policy'],r['family'])for r in rows];need(len(set(keys))==len(keys),'Duplicate indexed trajectory')
 states={(r['case'],r['family'])for r in rows};families={r['family']for r in rows}
 need(len(states)==index['canonical_typed_states']==t['canonical_cases'] and len(families)==t['canonical_mathematical_families'],'Canonical state/family quotient differs')
 terminals=('validated','useful-partial','invalid','bounded-no-path');policies=t['policy_results'];need(type(policies)is dict and len(policies)>=2,'Two symbolic baseline policies required')
 budgets=[];calls=0;used=set();partials={};executed=set()
 for name,policy in policies.items():
  outcomes=policy['outcomes'];ids=[o['case']for o in outcomes];need(outcomes and len(ids)==len(set(ids)),'Duplicate/empty typed cases')
  allocation=[]
  for o in outcomes:
   need(type(o['checker_budget'])is int and type(o['checker_calls'])is int and 0<=o['checker_calls']<=o['checker_budget'],'Typed budget/calls differ')
   need(o['terminal_class']in terminals,'Unknown terminal class')
   ix=[(i,r)for i,r in enumerate(rows)if r['case']==o['case']and r['policy']==name]
   need(len(ix)==1 and ix[0][1]['trace']==o['trace'],'Policy trace not exact indexed trace');i,row=ix[0];used.add(i)
   trace=read(row['trace']['path']);zero(trace,'canonical trace')
   need(trace['schema']=='AtlasTrajectory-v1' and trace['checker_calls']==o['checker_calls'] and trace['manual_mathematical_promotion']is False,'Canonical trace count/authority differs')
   need(trace['terminal_class']==o['terminal_class'],'Canonical trace terminal differs from policy outcome')
   need(trace['state_after']['terminal_class']==o['terminal_class'],'Canonical final state terminal differs from policy outcome')
   if o['checker_calls']>0:executed.add(row['family'])
   if o.get('case_class')in ('temporal','whole-lineage','zero-budget','benchmark-sentinel'):need(o['terminal_class']=='bounded-no-path' and o['checker_calls']==0,'Unavailable receiver was promoted')
   if o.get('case_class')=='hostile':need(o['terminal_class']=='invalid','Hostile did not abstain')
   allocation.append((o['case'],o['checker_budget']))
  need(policy['actual_checker_calls']==sum(o['checker_calls']for o in outcomes) and policy['allocated_checker_budget']==sum(o['checker_budget']for o in outcomes),'Policy budget arithmetic differs')
  counts={k:sum(o['terminal_class']==k for o in outcomes)for k in terminals};need(policy['terminal_classes']==counts,'Terminal aggregate differs');partials[name]=counts['useful-partial']
  budgets.append(sorted(allocation));calls+=policy['actual_checker_calls']
 need(all(b==budgets[0]for b in budgets),'Equal allocated per-case checker budgets differ')
 need(used==set(range(len(rows))),'Unconsumed indexed trace')
 need(calls==t['actual_checker_calls'],'Combined checker calls differ')
 need(len(executed)==t['executed_mathematical_families']==index['executed_families'],'Executed family count differs')
 audit=t['leakage_audit'];need(audit['companions_one_family']is True and audit['no_fitting']is True and audit['no_target_or_output_features_in_selection']is True and audit['independent_generalization_claim']is False,'Leakage/family authority differs')
 need(t['temporal_holdout']['unseen_research_claim']is False and t['whole_lineage_holdout']['hidden_ancestry_complete_claim']is False,'Holdout overclaimed')
 for k in ('atlas','grammar','visible_slice','model','budget','reopening'):need(k in t['bounded_no_path'],'Missing bounded no-path component')
 need(t['bounded_no_path']['reopening'] and t['equal_budget_comparison'] and t['primitive_budget_limitation'],'No-path/budget limitation missing')
 return dict(canonical_trajectory_states=t['canonical_cases'],symbolic_trajectory_traces=len(rows),actual_policy_checker_calls=calls,executed_mathematical_families=len(executed),training_ESS=0,readiness_gate=False,useful_partials_by_policy=partials)

def trajectory_publication_view(read,pin,adoption):
 roles=adoption['roles'];t=read(roles['evaluation']['path']);q=read(roles['qualification']['path']);s=read(roles['scope']['path']);m=read(roles['model_card']['path']);n=read(roles['native']['path'])
 check=trajectory_v2_check(t,read,pin)
 for obj,label in [(q,'trajectory qualification'),(s,'trajectory scope'),(m,'model card'),(n,'native review')]:
  zero(obj,label);need(obj['status']=='PASS',label+' failed');pin_tree(obj,pin)
 need(q['schema']=='Theory415TrajectoryPublicationQualification-v1' and s['schema']=='Theory415TrajectoryScopeQualification-v1' and m['schema']=='Theory415TrajectoryModelCard-v1','Trajectory role schema differs')
 need(q['raw_evaluation']==s['evaluation']==m['evaluation']==roles['evaluation'] and q['scope_qualification']==roles['scope'] and s['native_api_review']==roles['native'],'Trajectory exact role links differ')
 need(t['canonical_trajectories']==m['trace_index']==roles['canonical'],'Canonical role link differs')
 need(q['evaluation_and_traces_unchanged']is True and s['frozen_arithmetic_or_traces_changed']is False and s['independent_positive_mathematical_families_claim']is False,'Trajectory qualification changed arithmetic/authority')
 need(q['training_effective_sample_size']==s['effective_sample_size']==m['training_effective_sample_size']==0,'Model or qualification ESS differs')
 for k in ('training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed','weights_created'):need(m[k]is False,'Model boundary differs: '+k)
 need(m['executed_mathematical_families']==t['executed_mathematical_families'] and m['canonical_records']==t['canonical_cases'] and m['raw_records']==t['raw_trajectory_records'],'Model count differs')
 for k in ('temporal_holdout','whole_lineage_holdout','leakage_audit','primitive_budget_limitation'):need(m[k]==t[k],'Model qualification differs: '+k)
 need(q['useful_partials_by_policy']==check['useful_partials_by_policy'],'Qualified partial display differs')
 for k in COUNTS:need(type(q[k])is int and type(n[k])is int and q[k]==n[k],'Qualified native count differs: '+k)
 additions=declared_native_additions(adoption,read,pin)
 need((n['new_native_rules'],n['new_native_interfaces'])==additions,'Unadmitted trajectory native authority')
 need(type(s['current_receiver_scope'])is str and s['current_receiver_scope'].strip(),'Receiver scope missing')
 out=copy.deepcopy(t)
 out['useful_partial_constructions']=dict(source=roles['evaluation'],counts_by_policy=check['useful_partials_by_policy'],companion_policies_are_not_independent_constructions=True,authority='Derived from exact policy outcomes. Per-family primitive-cost limits remain explicit; no new execution or mathematical authority.')
 out['comparison_limit']=dict(model_card=roles['model_card'],primitive_budget_limitation=m['primitive_budget_limitation'],readiness_failure=m['readiness_failure'],equal_budget_comparison=t['equal_budget_comparison'])
 runtime={k:n[k]for k in COUNTS};runtime.update(source=roles['qualification'],raw_field_qualification=s['current_receiver_scope'],automatic_promotions=0)
 return out,runtime,check


def declared_native_additions(adoption,read,pin):
 from native_admission_v2 import validate_native
 ref=adoption.get('native_composition_admission')
 if ref is None:return (0,0)
 validate_native(dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=ref),read,pin)
 return (2,1)

def expected_native_counts(adoption,read,pin,capture):
 additions=declared_native_additions(adoption,read,pin)
 return dict(inherited_Source_rules=capture['native_rules'],inherited_Source_interfaces=capture['native_interfaces'],current_entrypoint_rule_union=capture['current_entrypoint_rule_union']+additions[0],current_entrypoint_interface_union=capture['current_entrypoint_interface_union']+additions[1],new_native_rules=additions[0],new_native_interfaces=additions[1])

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
