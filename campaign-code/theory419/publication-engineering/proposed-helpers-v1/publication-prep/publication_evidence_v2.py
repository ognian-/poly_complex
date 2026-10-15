"""Explicit Theory419 evidence adoption; immutable receipts are never rewritten.

All functions are read-only. Root must adopt the exact role pins before these
views can be consumed by publication or closure. No latest-version discovery.
"""
import copy, json, re
from pathlib import Path
D='campaign-code/theory419/'
ADOPTION=D+'root/publication-evidence-adoption-v1.json'
ROLES={
 'runtime':D+'review-runtime/review-v1.json',
 'reviewed_contracts':D+'review-runtime/candidate-service-contract-proposals-v1.json',
 'root_contracts':D+'root/candidate-service-contracts-v1.json',
 'contract_review':D+'runtime/portable-contract-review-v1.json',
 'native_contracts':D+'runtime/portable-technique-contracts-v1.json',
 'native_probes':D+'runtime/native-probes-v1.json',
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
from trajectory_schema_v1 import pin_tree, canonical_pin, canonical_path
def validate_evidence_roles(a,pin):
 """Explicit role owners, exact canonical paths, and all contract roles."""
 need(set(a['roles'])==set(ROLES),'Evidence role set differs')
 need(type(a.get('role_owners'))is dict and set(a['role_owners'])==set(ROLES),'Exact evidence role-owner map required')
 for role,default in ROLES.items():
  owner=a['role_owners'][role];trajectory=role in ('evaluation','qualification','scope','model_card','canonical')
  allowed=('root',)if role=='root_contracts'else(('runtime','review-runtime','trajectory')if trajectory else('runtime','review-runtime'))
  need(owner in allowed,'Wrong explicit evidence role owner')
  filename=default.rsplit('/',1)[1];stem=re.sub(r'-v[1-9][0-9]*\.json(?:\.gz)?$','',filename)
  if role=='root_contracts':directories=[D+'root/']
  elif trajectory:
   directories=[D+'trajectory/',D+'runtime/normalized-v1/trajectory/']if owner=='trajectory'else[D+owner+'/trajectory/']
  else:directories=[D+owner+'/']+([D+'runtime/normalized-v1/runtime/']if owner=='runtime'else[])
  ref=a['roles'][role];pattern='(?:'+'|'.join(re.escape(d+stem)for d in directories)+r')-v[1-9][0-9]*\.json'+(r'\.gz'if filename.endswith('.gz')else '')
  need(type(ref)is dict and set(ref)=={'path','bytes','sha256'} and re.fullmatch(pattern,ref['path'])is not None,'Wrong explicit evidence role path: '+role)
  need(ref==pin(ref['path']),'Explicit evidence role pin differs: '+role)
 return a['roles']

def same_frozen_content(left,right,pin,label):
 need(left==pin(left['path'])and right==pin(right['path']),label+' changed pinned content')
 need(all(left[k]==right[k]for k in ('bytes','sha256')),label+' snapshot content differs')
 return True


def load_adoption(read,pin):
 a=read(ADOPTION)
 need(a.get('schema')=='Theory419PublicationEvidenceAdoption-v1' and a.get('root_adjudicated') is True and a.get('adjudicated_by')=='root','Explicit root evidence adoption required')
 zero(a,'evidence adoption')
 need(a.get('arithmetic_or_execution_changed') is False and a.get('new_mathematical_authority') is False,'Evidence routing cannot change arithmetic or authority')
 validate_evidence_roles(a,pin)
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
 need(runtime['schema']=='Theory419CandidateRuntimeAdmissionReview-v1' and runtime['status']=='PASS','Runtime review schema/status differs')
 need(proposal['schema']=='Theory419CandidateServiceContracts-v1' and proposal['root_adjudicated'] is False and set(proposal)=={'schema','automatic_promotions','root_adjudicated','services'},'Proposal authority differs')
 need(root['schema']=='Theory419CandidateServiceContracts-v1' and root['root_adjudicated'] is True and root['root_admission_pending'] is True and root['mathematics_changed'] is False,'Root contract adoption differs')
 need(root['selection_input']==roles['reviewed_contracts'],'Root did not adopt the exact reviewed proposal')
 if 'reviewed_root_contract'in runtime:need(root.get('previous_revision')==runtime['reviewed_root_contract'],'Root historical contract lineage differs')
 need(root['services']==proposal['services'],'Root adopted a different service list')
 need(len(root['services'])==runtime['new_services'],'Current addition count differs')
 registry=read(runtime['proposed_service_registry']['path']);inherited=runtime['inherited_service_count']
 need(type(inherited)is int and inherited>=0 and len(registry['services'])==runtime['total_services']==inherited+len(root['services']),'Runtime registry count differs')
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
 need(native['schema']=='Theory419NativeAPIReview-v1' and native['status']=='PASS','Native schema/status differs');zero(native,'native')
 for packet in (native,runtime):
  same_frozen_content(packet['frozen_configuration'],capture['current_search'],pin,'Frozen configuration');same_frozen_content(packet['frozen_manual'],capture['current_manual'],pin,'Frozen manual')
 pin_tree(native,pin)
 additions=declared_native_additions(adoption,read,pin)
 if additions==(2,1):
  from native_receipt_projection_v1 import validate_component_probe_receipts
  validate_component_probe_receipts(native,read,pin,adoption)
 else:
  need(native['native_probes']==adoption['roles']['native_probes'],'Exact zero-addition probe role required')
  probes=read(native['native_probes']['path']);zero(probes,'zero-addition probes');pin_tree(probes,pin)
  need(probes['schema']=='Theory419NativeZeroAdditionProbes-v1'and probes['status']=='PASS'and probes['old_native_engine_replayed']is False,'Actual zero-addition probe policy')
  services=read(adoption['roles']['root_contracts']['path'])['services']
  need({p['service']for p in probes['probes']}=={s['id']for s in services},'Every new service needs a native-boundary observation')
  for probe in probes['probes']:
   response=read(probe['actual_response']['path']);zero(response,'actual service response')
   need(probe['native_composable']is False and probe['no_native_cast_inferred']is True and response['native_composable']is False and response['native_source_port']is False,'Checked response crossed native boundary')
 expected=expected_native_counts(adoption,read,pin,capture)
 for k,v in expected.items():need(type(native[k])is int and native[k]==v,'Native/capture count mismatch: '+k)
 return expected

def trajectory_v2_check(t,read,pin):
 from trajectory_schema_v1 import validate
 return validate(t,read,pin)


def trajectory_publication_view(read,pin,adoption):
 roles=adoption['roles'];t=read(roles['evaluation']['path']);q=read(roles['qualification']['path']);s=read(roles['scope']['path']);m=read(roles['model_card']['path']);n=read(roles['native']['path'])
 check=trajectory_v2_check(t,read,pin)
 for obj,label in [(q,'qualification'),(s,'scope'),(m,'model card'),(n,'native review')]:zero(obj,label);pin_tree(obj,pin)
 for x in(q,s,n):need(x['status']=='PASS','Trajectory/native role failed')
 need(q['schema']=='Theory419TrajectoryPublicationQualification-v1'and s['schema']=='Theory419TrajectoryScopeQualification-v1'and m['schema']=='Theory419TrajectoryModelCard-v1','Actual current role schemas')
 need(q['raw_evaluation']==s['evaluation']==roles['evaluation']and t['canonical']==roles['canonical'],'Exact evaluation role links')
 need(q['training_effective_sample_size']==s['effective_sample_size']==s['training_effective_sample_size']==0,'Role training ESS')
 need(s['independent_sample_claim']is False and s['learned_gain_claim']is False and s['native_ports']==0,'Scope overclaim')
 need(m['training']is False and m['weights']is None and m['readiness']==t['readiness_gate']and m['model']=='none; two deterministic symbolic baselines','Model boundary')
 for k in COUNTS:need(type(q[k])is int and type(n[k])is int and q[k]==n[k],'Qualified native count '+k)
 additions=declared_native_additions(adoption,read,pin);need((n['new_native_rules'],n['new_native_interfaces'])==additions==(s['separate_native_rules'],s['separate_native_interfaces']),'Unadmitted native authority')
 need(s['operational_families']==q['coarse_operational_families']==t['coarse_executable_families']==check['executed_mathematical_families'],'Actual operational quotient differs')
 need(type(s['current_receiver_scope'])is str and s['current_receiver_scope'].strip(),'Receiver scope')
 out=copy.deepcopy(t);out.update(executed_mathematical_families=check['executed_mathematical_families'],canonical_mathematical_families=check['executed_mathematical_families'],mathematical_family_count_qualification='Operational ancestry groups only; zero independent new mathematical-family or training sample claim.')
 out['useful_partial_constructions']=dict(source=roles['evaluation'],counts_by_policy=check['useful_partials_by_policy'],companion_policies_are_not_independent_constructions=True,authority='Exact original current policy outcomes; public admission remains separate.')
 out['bounded_no_path']=dict(atlas=roles['canonical'],grammar='Six explicit detached contract signatures in the frozen protocol',visible_slice=read(t['protocol']['path'])['evaluation_conditioning'],model=m['model'],budget=t['equal_checker_budget'],reopening='Supply the missing receiver map or a reviewed action; no global no-path assertion.')
 out['comparison_limit']=dict(model_card=roles['model_card'],primitive_budget_limitation='Equal checker counts and literal producer bounds; no common cross-family primitive cost.',readiness_failure=t['readiness_gate']['reason'],equal_budget_comparison=t['policy_results'])
 runtime={k:n[k]for k in COUNTS};runtime.update(source=roles['qualification'],raw_field_qualification=s['current_receiver_scope'],automatic_promotions=0)
 return out,runtime,check


def declared_native_additions(adoption,read,pin):
 from native_admission_v5 import validate_native
 ref=adoption.get('native_composition_admission')
 if ref is None:return (0,0)
 validate_native(dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=ref),read,pin)
 return (2,1)

def expected_native_counts(adoption,read,pin,capture):
 additions=declared_native_additions(adoption,read,pin)
 return dict(inherited_Source_rules=capture['native_rules'],inherited_Source_interfaces=capture['native_interfaces'],current_entrypoint_rule_union=capture['current_entrypoint_rule_union']+additions[0],current_entrypoint_interface_union=capture['current_entrypoint_interface_union']+additions[1],new_native_rules=additions[0],new_native_interfaces=additions[1])



def validate_independent_runtime_role_map(adoption,read,pin):
 from native_admission_v5 import exact
 mapping=exact(adoption.get('runtime_role_map'),pin,'runtime role map')
 need(re.fullmatch(r'campaign-code/theory419/(?:runtime|review-runtime)/publication-role-map-v[1-9][0-9]*\.json',mapping['path'])is not None,'Unexpected explicit runtime role-map owner/version')
 review_ref=exact(adoption.get('independent_runtime_review'),pin,'independent runtime review')
 need(re.fullmatch(r'campaign-code/theory419/(?:review-runtime/advisory-review|review-late-runtime/advisory-runtime-role-review)-v[1-9][0-9]*\.json',review_ref['path'])is not None,'Fresh independent runtime review role required')
 review=read(review_ref['path']);zero(review,'independent runtime review')
 need(review.get('status')=='PASS-ADVISORY' and review.get('root_adjudicated')is False and review.get('independent_of_primary')is True,'Independent runtime authority/status differs')
 need(review.get('reviewed_publication_role_map')==mapping,'Independent review does not bind this exact runtime role map')
 roles=read(mapping['path']);zero(roles,'runtime role map')
 need(roles.get('root_adjudicated')is False,'Candidate runtime role map may not self-admit')
 need(roles['roles']=={k:v for k,v in adoption['roles'].items()if k!='root_contracts'},'Adopted role pins differ from independently reviewed runtime map')
 contracts=read(adoption['roles']['native_contracts']['path']);contract_review=read(adoption['roles']['contract_review']['path'])
 for x,label in [(contracts,'portable native contracts'),(contract_review,'portable contract review')]:zero(x,label);pin_tree(x,pin)
 need(contract_review['schema']=='Theory419PortableContractSelfReview-v1'and contract_review['status']=='PASS'and contract_review['contracts']==adoption['roles']['native_contracts'],'Portable native contract review binding')
 return dict(independent_review=review_ref,runtime_role_map=mapping)
