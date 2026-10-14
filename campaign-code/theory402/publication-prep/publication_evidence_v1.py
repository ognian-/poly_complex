"""Explicit Theory402 evidence adoption; immutable receipts are never rewritten.

All functions are read-only. Root must adopt the exact role pins before these
views can be consumed by publication or closure. No latest-version discovery.
"""
import copy, json
D='campaign-code/theory402/'
ADOPTION=D+'root/publication-evidence-adoption-v1.json'
ROLES={
 'runtime':D+'review-runtime/review-v1.json',
 'reviewed_contracts':D+'review-runtime/candidate-service-contract-proposals-v1.json',
 'root_contracts':D+'root/candidate-service-contracts-v2.json',
 'native':D+'review-runtime/native-api-review-v2.json',
 'evaluation':D+'review-runtime/trajectory/evaluation-v2.json',
 'qualification':D+'review-runtime/trajectory/publication-qualification-v2.json',
 'scope':D+'review-runtime/trajectory/scope-qualification-v2.json',
 'model_card':D+'review-runtime/trajectory/model-card-v2.json',
 'canonical':D+'review-runtime/trajectory/canonical-trajectories-v2.json.gz',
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
 need(a.get('schema')=='Theory402PublicationEvidenceAdoption-v1' and a.get('root_adjudicated') is True and a.get('adjudicated_by')=='root','Explicit root evidence adoption required')
 zero(a,'evidence adoption')
 need(a.get('arithmetic_or_execution_changed') is False and a.get('new_mathematical_authority') is False,'Evidence routing cannot change arithmetic or authority')
 need(set(a['roles'])==set(ROLES),'Evidence role set differs')
 for role,path in ROLES.items():
  need(a['roles'][role]==pin(path),'Explicit evidence role pin differs: '+role)
 need(a['implementation']==pin(D+'publication-prep/publication_evidence_v1.py'),'Evidence bridge implementation changed')
 return a

def service_contract_bridge(read,pin,adoption,runtime,root_contract_ref):
 roles=adoption['roles']
 need(runtime==read(roles['runtime']['path']),'Runtime differs from exact adopted review')
 need(runtime['reviewed_contracts']==roles['reviewed_contracts'],'Runtime proposal pin differs')
 need(root_contract_ref==roles['root_contracts'],'Root service decision differs from exact adoption')
 proposal=read(roles['reviewed_contracts']['path']);root=read(root_contract_ref['path'])
 for obj,label in [(runtime,'runtime'),(proposal,'proposal'),(root,'root contract')]:zero(obj,label)
 need(runtime['schema']=='Theory402CandidateRuntimeAdmissionReview-v1' and runtime['status']=='PASS','Runtime review schema/status differs')
 need(proposal['schema']=='Theory402CandidateServiceContractProposals-v1' and proposal['root_adjudicated'] is False and proposal['root_admission_pending'] is True and proposal['mathematics_changed'] is False,'Proposal authority differs')
 need(root['schema']=='Theory402CandidateServiceContracts-v1' and root['root_adjudicated'] is True and root['root_admission_pending'] is True and root['mathematics_changed'] is False,'Root contract adoption differs')
 need(root['selection_input']==roles['reviewed_contracts'],'Root did not adopt the exact reviewed proposal')
 need(root['previous_revision']==runtime['reviewed_root_contract'],'Root historical contract lineage differs')
 need(root['services']==proposal['services'],'Root adopted a different service list')
 need(len(root['services'])==runtime['new_services']==1,'Current addition count differs')
 registry=read(runtime['proposed_service_registry']['path']);inherited=runtime['inherited_service_count']
 need(type(inherited)is int and inherited==212 and len(registry['services'])==runtime['proposed_service_count']==runtime['total_services']==213,'Runtime registry count differs')
 need(registry['services'][inherited:]==root['services'],'Runtime registry suffix differs from exact adopted service list')
 need(runtime['public_admission_performed'] is False and runtime['registry_mutated'] is False and type(runtime['admitted_native_ports']) is int and runtime['admitted_native_ports']==0,'Runtime prospective authority differs')
 for r in root['services']:
  need(r['native_source_port'] is False and r['native_composable'] is False and r['automatic_promotions']==0,'Checked contract became native')
 pin_tree(runtime,pin);pin_tree(root,pin);pin_tree(proposal,pin)
 return dict(runtime=roles['runtime'],reviewed_contracts=roles['reviewed_contracts'],root_contracts=root_contract_ref,exact_services_preserved=True,arithmetic_or_execution_changed=False)

def native_bridge(read,pin,adoption,runtime,native,capture):
 service_contract_bridge(read,pin,adoption,runtime,adoption['roles']['root_contracts'])
 need(native==read(adoption['roles']['native']['path']),'Native review differs from exact adopted review')
 need(native['schema']=='Theory402NativeAPIReview-v2' and native['status']=='PASS','Native schema/status differs');zero(native,'native')
 for packet in (native,runtime):
  need(packet['frozen_configuration']==capture['current_search'] and packet['frozen_manual']==capture['current_manual'],'Runtime/native frozen inputs differ from capture')
 old=read(native['supersedes']['path']);pin_tree(native,pin)
 need(native['supersedes']['path']==D+'review-runtime/native-api-review-v1.json' and old['schema']=='Theory402NativeAPIReview-v1','Native predecessor differs')
 need(set(native)==set(old)|{'qualification','supersedes'},'Native revision field set differs')
 need(all(native[k]==v for k,v in old.items() if k not in ('schema','native_execution_probes')),'Native revision changed another field')
 need(len(native['native_execution_probes'])==len(old['native_execution_probes'])==2,'Native probe count differs')
 for current,previous in zip(native['native_execution_probes'],old['native_execution_probes']):
  need({k:v for k,v in current.items()if k!='partial_construction_count'}=={k:v for k,v in previous.items()if k!='partial_construction_count'},'Native revision changed execution')
  receipt=read(current['receipt']['path']);need(receipt['exit_code']==0,'Native frozen execution failed')
  need(type(receipt['stdout'])is dict,'Native frozen stdout must be parsed JSON');out=receipt['stdout']['result']['result']
  need(type(current['partial_construction_count']) is int and current['partial_construction_count']==len(out['partial_constructions']),'Native partial display differs from actual receipt')
  need(current['actual_checker_calls']==out['checker_calls'] and current['result_status']==out['status'] and 0<=out['checker_calls']<=current['budget'],'Native status/calls differ from actual receipt')
 expected=dict(inherited_Source_rules=capture['native_rules'],inherited_Source_interfaces=capture['native_interfaces'],current_entrypoint_rule_union=capture['current_entrypoint_rule_union'],current_entrypoint_interface_union=capture['current_entrypoint_interface_union'],new_native_rules=0,new_native_interfaces=0)
 for k,v in expected.items():need(type(native[k])is int and native[k]==v,'Native/capture count mismatch: '+k)
 return expected

def trajectory_v2_check(t,read,pin):
 """Validate both separately budgeted carriers, exact index, holdouts and abstention."""
 need(t['schema']=='Theory402TrajectoryEvaluation-v2' and t['status']=='PASS','Trajectory v2 schema/status differs');zero(t,'trajectory')
 for k in ('training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed'):
  need(t[k] is False,'Trajectory readiness/authority differs: '+k)
 need(type(t['training_effective_sample_size'])is int and t['training_effective_sample_size']==0,'Training ESS differs')
 need(t['canonical_metadata_complete'] is True,'Canonical metadata incomplete')
 for k in ('canonical_cases','raw_trajectory_records','canonical_mathematical_families','executed_mathematical_families','actual_checker_calls'):
  need(type(t[k])is int and t[k]>=0,'Trajectory count differs: '+k)
 need(t['executed_mathematical_families']<=t['canonical_mathematical_families']<=t['canonical_cases'],'Family/state count disagreement')
 pin_tree(t,pin)
 index=read(t['canonical_trajectories']['path']);zero(index,'trajectory index');pin_tree(index,pin)
 need(index['schema']=='Theory402CanonicalTrajectoryIndex-v2' and index['companion_receipts_grouped'] is True and index['training_effective_sample_size']==0,'Canonical index boundary differs')
 rows=index['records'];need(len(rows)==t['raw_trajectory_records']==index['raw_records'],'Canonical trace count differs')
 need(len({(r['case'],r['policy'],r['family'])for r in rows})==len(rows),'Duplicate indexed trajectory')
 need(len({(r['case'],r['family'])for r in rows})==index['canonical_typed_states']==t['canonical_cases'],'Canonical state quotient differs')
 need(len({r['family']for r in rows})==t['canonical_mathematical_families'],'Canonical family count differs')
 terminals=('validated','useful-partial','invalid','bounded-no-path');policies=t['policy_results'];need(set(policies)=={'typed-forward','typed-reverse'},'Two exact symbolic orders required')
 budgets=[];calls=0;indexed=[];partials={}
 for name,row in policies.items():
  outcomes=row['outcomes'];ids=[o['case']for o in outcomes];need(len(ids)==len(set(ids)) and outcomes,'Duplicate/empty typed cases')
  for o in outcomes:
   need(type(o['checker_budget'])is int and type(o['checker_calls'])is int and 0<=o['checker_calls']<=o['checker_budget'],'Typed budget/calls differ')
   need(o['terminal_class']in terminals,'Unknown terminal class')
   ix=[r for r in rows if r['case']==o['case'] and r['policy']==name];need(len(ix)==1 and ix[0]['trace']==o['trace'],'Policy trace not exact indexed trace');indexed.append(ix[0])
  need(row['actual_checker_calls']==sum(o['checker_calls']for o in outcomes) and row['allocated_checker_budget']==sum(o['checker_budget']for o in outcomes),'Typed aggregate budget arithmetic differs')
  counts={k:sum(o['terminal_class']==k for o in outcomes)for k in terminals};need(row['terminal_classes']==counts,'Terminal aggregate differs');partials[name]=counts['useful-partial']
  budgets.append([(o['case'],o['checker_budget'],o['checker_calls'])for o in outcomes]);calls+=row['actual_checker_calls']
  for o in outcomes:
   if o['case']in ('temporal','whole-lineage','zero-budget') or o['case'].startswith('benchmark-'):
    need(o['terminal_class']=='bounded-no-path' and o['checker_calls']==0,'Missing-visibility/benchmark sentinel promoted')
   if o['case']=='hostile':need(o['terminal_class']=='invalid','Hostile did not abstain')
 need(budgets[0]==budgets[1],'Typed equal checker budgets differ')
 m7=read(t['actual_M7_dual_budget']['path']);zero(m7,'M7');need(m7['status']=='PASS' and m7['equal_checker_and_measured_primitive_budget']is True and m7['gain_claim']is False and m7['training_effective_sample_size']==0,'M7 authority differs')
 extra=[r for r in rows if r not in indexed];need(len(extra)==len(m7['traces'])==4 and {r['family']for r in extra}=={'original-signed-M7'},'Separate M7 trace partition differs')
 for result in m7['traces']:
  match=[r for r in extra if r['case']==result['kind']and r['policy']==result['policy']];need(len(match)==1,'M7 index identity differs');trace=read(match[0]['trace']['path'])
  need(trace['schema']=='AtlasTrajectory-v1' and trace['checker_calls']==result['actual_checker_calls'] and trace['primitive_counts']==result['actual_primitive_cost'],'M7 canonical trace differs from arithmetic receipt')
  zero(trace,'M7 trace');need(trace['manual_mathematical_promotion']is False,'M7 trace promoted')
  need(type(result['allocated_checker_budget'])is int and type(result['actual_checker_calls'])is int and 0<=result['actual_checker_calls']<=result['allocated_checker_budget'],'M7 checker budget differs')
  for k,v in result['actual_primitive_cost'].items():need(type(v)is int and 0<=v<=result['allocated_primitive_budget'][k],'M7 primitive budget differs')
  calls+=result['actual_checker_calls']
 for kind in {r['kind']for r in m7['traces']}:
  pair=[r for r in m7['traces']if r['kind']==kind];need(len(pair)==2 and {r['policy']for r in pair}=={'forward','reverse'},'M7 paired order missing')
  for k in ('allocated_checker_budget','actual_checker_calls','allocated_primitive_budget','actual_primitive_cost'):need(pair[0][k]==pair[1][k],'M7 equal budget comparison differs')
 need(all(r['checker_calls']==r['primitive_evaluation_calls']==0 for r in m7['hostile_controls']) and len(m7['hostile_controls'])==7,'M7 parser hostile rejection differs')
 need(calls==t['actual_checker_calls'],'Combined checker calls differ')
 audit=t['leakage_audit'];need(audit['companions_one_family']is True and audit['no_fitting']is True and audit['no_target_or_output_features_in_selection']is True and audit['independent_generalization_claim']is False,'Leakage/family authority differs')
 need(t['temporal_holdout']['unseen_research_claim']is False and t['whole_lineage_holdout']['hidden_ancestry_complete_claim']is False,'Holdout overclaimed')
 need(len(set(t['whole_lineage_holdout']['removed_service_ids']))==18,'Explicit Work2 masking differs')
 for k in ('atlas','grammar','visible_slice','model','budget','reopening'):need(k in t['bounded_no_path'],'Missing bounded no-path component')
 need(t['bounded_no_path']['reopening'] and t['equal_budget_comparison'] and t['primitive_budget_limitation'],'No-path/budget limitation missing')
 executed={r['family']for r in rows if (r in extra or any(o['trace']==r['trace'] and o['checker_calls']>0 for row in policies.values()for o in row['outcomes']))}
 need(len(executed)==t['executed_mathematical_families']==index['executed_families']==2,'Executed family count differs')
 return dict(canonical_trajectory_states=t['canonical_cases'],symbolic_trajectory_traces=len(rows),actual_policy_checker_calls=calls,executed_mathematical_families=len(executed),training_ESS=0,readiness_gate=False,useful_partials_by_policy=partials)

def trajectory_publication_view(read,pin,adoption):
 roles=adoption['roles'];t=read(roles['evaluation']['path']);q=read(roles['qualification']['path']);s=read(roles['scope']['path']);m=read(roles['model_card']['path']);n=read(roles['native']['path'])
 check=trajectory_v2_check(t,read,pin)
 for obj,label in [(q,'trajectory qualification'),(s,'trajectory scope'),(m,'model card'),(n,'native review')]:
  zero(obj,label);need(obj['status']=='PASS',label+' failed');pin_tree(obj,pin)
 need(q['schema']=='Theory402TrajectoryPublicationQualification-v2' and s['schema']=='Theory402TrajectoryScopeQualification-v2' and m['schema']=='Theory402TrajectoryModelCard-v2','Trajectory role schema differs')
 need(q['raw_evaluation']==s['evaluation']==m['evaluation']==roles['evaluation'] and q['scope_qualification']==roles['scope'] and s['native_api_review']==roles['native'],'Trajectory exact role links differ')
 need(t['canonical_trajectories']==m['trace_index']==roles['canonical'],'Canonical role link differs')
 need(q['evaluation_and_traces_unchanged']is True and s['frozen_arithmetic_or_traces_changed']is False and s['independent_positive_mathematical_families_claim']is False,'Trajectory qualification changed arithmetic/authority')
 need(q['training_effective_sample_size']==s['effective_sample_size']==m['training_effective_sample_size']==0,'Model or qualification ESS differs')
 for k in ('training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed','weights_created'):need(m[k]is False,'Model boundary differs: '+k)
 need(m['executed_mathematical_families']==t['executed_mathematical_families'] and m['canonical_records']==t['canonical_cases'] and m['raw_records']==t['raw_trajectory_records'],'Model count differs')
 for k in ('temporal_holdout','whole_lineage_holdout','leakage_audit','primitive_budget_limitation'):need(m[k]==t[k],'Model qualification differs: '+k)
 need(q['useful_partials_by_policy']==check['useful_partials_by_policy'],'Qualified partial display differs')
 for k in COUNTS:need(type(q[k])is int and type(n[k])is int and q[k]==n[k],'Qualified native count differs: '+k)
 need(n['new_native_rules']==n['new_native_interfaces']==0,'New native authority')
 need(type(s['current_receiver_scope'])is str and s['current_receiver_scope'].strip(),'Receiver scope missing')
 out=copy.deepcopy(t)
 out['useful_partial_constructions']=dict(source=roles['evaluation'],counts_by_policy=check['useful_partials_by_policy'],companion_policies_are_not_independent_constructions=True,authority='Derived from exact policy outcomes. Original M7 has a separate cost model; no new execution or mathematical authority.')
 out['comparison_limit']=dict(model_card=roles['model_card'],primitive_budget_limitation=m['primitive_budget_limitation'],readiness_failure=m['readiness_failure'],equal_budget_comparison=t['equal_budget_comparison'])
 runtime={k:n[k]for k in COUNTS};runtime.update(source=roles['qualification'],raw_field_qualification=s['current_receiver_scope'],automatic_promotions=0)
 return out,runtime,check
