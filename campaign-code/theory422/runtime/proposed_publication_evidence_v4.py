"""Exact422 evidence-role adoption and explicit read-only publication views.

The nine original advisory roles are preserved. Native counts are inherited
configuration facts, never a fabricated current native execution receipt.
"""
import copy,json,re
D='campaign-code/theory422/';ADOPTION=D+'root/publication-evidence-adoption-v1.json'
ROLES={'runtime':D+'runtime/advisory-v2.json','reviewed_contracts':D+'runtime/candidate-service-contract-proposals-v3.json','contract_review':D+'runtime/mathematical-dependency-review-v2.json','canonical':D+'trajectory/canonical-trajectories-v1.json','evaluation':D+'trajectory/evaluation-v2.json','model_card':D+'trajectory/model-card-v2.json','protocol':D+'trajectory/prospective-protocol-v1.json','parser':D+'trajectory/parser-tests-v1.json','manual':D+'runtime/manual-extension-proposal-v2.md','root_contracts':D+'root/candidate-service-contracts-v1.json'}
COUNTS=('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')
def need(ok,message):
 if not ok:raise ValueError(message)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
from trajectory_schema_v1 import pin_tree,canonical_pin,canonical_path

def validate_evidence_roles(a,pin):
 need(set(a['roles'])==set(ROLES),'Exact current evidence role set differs')
 need(set(a['role_owners'])==set(ROLES),'Exact role-owner map required')
 for role,guidance in ROLES.items():
  ref=a['roles'][role];owner=guidance[len(D):].split('/')[0]
  need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact evidence pin required: '+role)
  stem=re.sub(r'-v[1-9][0-9]*\.(json|md)$','',guidance)
  extension='md'if guidance.endswith('.md')else'json'
  need(a['role_owners'][role]==owner and re.fullmatch(re.escape(stem)+r'-v[1-9][0-9]*\.'+extension,ref['path'])is not None,'Wrong current evidence role/owner/version: '+role)
  need(type(ref['bytes'])is int and ref['bytes']>0 and type(ref['sha256'])is str and re.fullmatch(r'[0-9a-f]{64}',ref['sha256'])is not None and ref==pin(ref['path']),'Changed exact evidence pin: '+role)
 return a['roles']
def same_frozen_content(left,right,pin,label):
 need(left==pin(left['path'])and right==pin(right['path']),label+' changed content');need(all(left[k]==right[k]for k in ('bytes','sha256')),label+' frozen bytes differ');return True
def declared_native_additions(adoption,read,pin):
 need('native_composition_admission'not in adoption,'PENDING422 if new native composition is requested; retained adapter admits zero only');return(0,0)
def expected_native_counts(adoption,read,pin,capture):
 declared_native_additions(adoption,read,pin)
 return dict(inherited_Source_rules=capture['native_rules'],inherited_Source_interfaces=capture['native_interfaces'],current_entrypoint_rule_union=capture['current_entrypoint_rule_union'],current_entrypoint_interface_union=capture['current_entrypoint_interface_union'],new_native_rules=0,new_native_interfaces=0)
def validate_independent_runtime_role_map(adoption,read,pin):
 mapping=adoption['runtime_role_map'];need(mapping==pin(D+'runtime/publication-role-map-v2.json'),'Exact current runtime map required')
 review_ref=adoption['independent_runtime_review'];need(re.fullmatch(re.escape(D)+r'review-runtime/advisory-review-v[1-9][0-9]*\.json',review_ref['path'])is not None and review_ref==pin(review_ref['path']),'Fresh exact runtime review required')
 review=read(review_ref['path']);zero(review,'independent runtime review');need(review.get('status')=='PASS-ADVISORY'and review.get('root_adjudicated')is False and review.get('independent_of_primary')is True,'Independent runtime authority/status')
 need(review.get('runtime_role_map')==mapping and review.get('role_map')==mapping,'Independent review must bind exact original role map')
 roles=read(mapping['path']);zero(roles,'runtime map');need(roles['root_adjudicated']is False and roles['service_role_count']==5,'Actual five candidate services')
 need(roles['roles']=={k:v for k,v in adoption['roles'].items()if k!='root_contracts'},'Adopted raw role pins differ');pin_tree(roles,pin)
 return dict(independent_review=review_ref,runtime_role_map=mapping)
def load_adoption(read,pin):
 a=read(ADOPTION);need(a.get('schema')=='Theory422PublicationEvidenceAdoption-v1'and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root','Explicit root evidence adoption');zero(a,'adoption')
 need(a.get('arithmetic_or_execution_changed')is False and a.get('new_mathematical_authority')is False,'Routing cannot change arithmetic/authority');validate_evidence_roles(a,pin)
 need(a['implementation']==pin(D+'publication-prep/publication_evidence_v2.py'),'Evidence helper changed');declared_native_additions(a,read,pin);validate_independent_runtime_role_map(a,read,pin);return a

def runtime_publication_view(read,pin,adoption,capture=None):
 roles=adoption['roles'];raw=read(roles['runtime']['path']);zero(raw,'runtime');pin_tree(raw,pin)
 need(raw['schema']=='Theory422RuntimeAdvisory-v2'and raw['status']=='COMPLETE-SCOPED-ADVISORY-ROOT-ADMISSION-REQUIRED'and raw['root_adjudicated']is False and raw['services']==5,'Actual422 runtime advisory')
 proposal=read(roles['reviewed_contracts']['path']);registry_ref=pin(D+'runtime/proposed-service-registry-v3.json');registry=read(registry_ref['path']);old_ref=registry['previous_registry'];need(old_ref==pin('atlas-deltas/theory421/checked-source-services-v1.json'),'Actual421 registry')
 old=read(old_ref['path']);inherited=len(old['services']);added=len(proposal['services']);need(inherited==registry['inherited_services']==298 and added==registry['new_services']==5 and len(registry['services'])==303,'Actual303 registry counts')
 need(registry['services'][:inherited]==old['services']and registry['services'][inherited:]==proposal['services'],'Exact inherited prefix and candidate suffix')
 tests=read(raw['tests']['path']);zero(tests,'tests');pin_tree(tests,pin);need(tests['schema']=='Theory422CandidateServiceTests-v3'and tests['passed']==tests['total']==len(tests['tests']) and all(c['passed']is True for c in tests['tests']),'Actual current repaired tests')
 expected=raw['current_test_partition'];need(set(expected)=={'CHECKED-INSTANCE','REJECTED','REJECTED-SUPPLIED-LOWER-OPERATIONS'}and all(type(v)is int and v>0 for v in expected.values())and sum(expected.values())==tests['total'],'Explicit versioned current outcome partition')
 need(tests['known_local_dependencies']==pin(D+'runtime/candidate-dependencies-v2.json'),'Current known dependency summary')
 outcomes={}
 for c in tests['tests']:
  response=read(c['response']['path']);zero(response,'response');need(response['native_composable']is False and response['status']==c['actual']==c['expected'],'Actual output matches exact tested expectation');outcomes[c['actual']]=outcomes.get(c['actual'],0)+1
 need(outcomes==expected,'Exact current outcome partition')
 need({c['service']for c in tests['tests']}=={s['family']for s in proposal['services']},'Every current service tested')
 for c in tests['tests']:need(D+'runtime/checked_candidates_v2.py'in c['command'],'Current test must execute current wrapperv2')
 dependencies=read(roles['contract_review']['path']);zero(dependencies,'dependencies');pin_tree(dependencies,pin);need({s['service']for s in dependencies['services']}=={s['id']for s in proposal['services']},'Each current mathematical contract retained')
 out=dict(schema='Theory422RuntimePublicationView-v1',status='PASS',automatic_promotions=0,original_advisory=roles['runtime'],view_is_execution_receipt=False,reviewed_contracts=roles['reviewed_contracts'],proposed_service_registry=registry_ref,inherited_service_count=inherited,new_services=added,total_services=inherited+added,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0)
 if capture is not None:out.update(frozen_configuration=capture['current_search'],frozen_manual=capture['current_manual'])
 return out

def service_contract_bridge(read,pin,adoption,runtime,root_contract_ref):
 need({k:v for k,v in runtime.items()if k not in ('frozen_configuration','frozen_manual')}==runtime_publication_view(read,pin,adoption),'Runtime view differs from exact original inputs')
 roles=adoption['roles'];need(root_contract_ref==roles['root_contracts'],'Exact root service adoption required');proposal=read(roles['reviewed_contracts']['path']);root=read(root_contract_ref['path'])
 for x,n in [(proposal,'proposal'),(root,'root')]:zero(x,n);pin_tree(x,pin)
 need(proposal['schema']=='Theory422CandidateServiceContracts-v1'and proposal['root_adjudicated']is False and set(proposal)=={'schema','automatic_promotions','root_adjudicated','services'},'Original proposal schema/authority')
 need(root['schema']==proposal['schema']and root['root_adjudicated']is True and root['root_admission_pending']is True and root['mathematics_changed']is False and root['selection_input']==roles['reviewed_contracts']and root['services']==proposal['services'],'Root exact service adoption')
 for s in root['services']:need(s['native_source_port']is False and s['native_composable']is False and type(s['automatic_promotions'])is int and s['automatic_promotions']==0,'Checked contract became native')
 need(len(root['services'])==5,'Exact five services');return dict(runtime=roles['runtime'],reviewed_contracts=roles['reviewed_contracts'],root_contracts=root_contract_ref,exact_services_preserved=True,arithmetic_or_execution_changed=False)

def native_publication_view(read,pin,adoption,capture):
 """Inherited configuration counts plus current contract guards, no native replay."""
 cfg=read(capture['current_search']['path']);need(capture['current_search']==pin(capture['current_search']['path']),'Pinned native configuration changed')
 from native_admission_v5 import native_counts_from_config
 counts=native_counts_from_config(cfg,read,pin);expected=expected_native_counts(adoption,read,pin,capture)
 for k,v in expected.items():
  if k in counts:need(counts[k]==v,'Inherited native configuration count mismatch')
 need(cfg['native_principal_product_extension']['component']=='PrincipalProduct417','Actual supporting component')
 return dict(schema='Theory422NativeBoundaryPublicationView-v1',status='PASS',automatic_promotions=0,view_is_execution_receipt=False,old_native_engine_replayed=False,frozen_configuration=capture['current_search'],frozen_manual=capture['current_manual'],local_supporting_engine_rules=24,local_supporting_engine_interfaces=33,**expected)
def native_bridge(read,pin,adoption,runtime,native,capture):
 service_contract_bridge(read,pin,adoption,runtime,adoption['roles']['root_contracts']);need(native==native_publication_view(read,pin,adoption,capture),'Derived native boundary view differs');return expected_native_counts(adoption,read,pin,capture)
def trajectory_v2_check(t,read,pin):
 from trajectory_schema_v1 import validate
 return validate(t,read,pin)
def trajectory_publication_view(read,pin,adoption):
 roles=adoption['roles'];t=read(roles['evaluation']['path']);m=read(roles['model_card']['path']);p=read(roles['protocol']['path']);check=trajectory_v2_check(t,read,pin)
 from campaign_context_v2 import load_capture
 capture=load_capture();native=native_publication_view(read,pin,adoption,capture)
 parser=read(roles['parser']['path']);zero(parser,'parser');need(len(parser['tests'])==4 and all(r['rejected']is True for r in parser['tests']),'Actual finite DAG parser hostiles')
 out=copy.deepcopy(t);out.update(training_effective_sample_size=0,executed_mathematical_families=5,canonical_mathematical_families=5,whole_lineage_holdout=t['whole_lineage_holdouts'],policy_results=copy.deepcopy(t['metrics']),mathematical_family_count_qualification='Five operational families, four whole lineages, training ESS0. Author-informed finite diagnostic, no independent learned generalization.')
 out['useful_partial_constructions']=dict(source=roles['evaluation'],counts_by_policy=check['useful_partials_by_policy'],companion_policies_are_not_independent_constructions=True,authority='Historical wrapperv1 finite typed baseline outcomes; current wrapperv2 services tested separately. Root public admission separate.')
 out['bounded_no_path']=dict(atlas=roles['canonical'],grammar='Five explicit candidate contracts with unavailable casts and the exact finite action DAG',visible_slice=['Five named actual422 original receiver constructors'],model=m['model'],budget=t['equal_caps'],reopening='Supply the explicit missing period, integral, Floer, observer or physical/posterior producer. No global no-path claim.')
 out['historical_runtime_version_qualification']=t['runtime_version_qualification']
 out['comparison_limit']=dict(model_card=roles['model_card'],primitive_budget_limitation='Equal cap2 exact guard checks and1 constructor call per episode; arithmetic costs across different families are not equated.',readiness_failure='No training, no independent learned benefit and at mostfour conservative lineage samples.',equal_budget_comparison=t['metrics'])
 runtime={k:native[k]for k in COUNTS};runtime.update(source=roles['evaluation'],raw_field_qualification='Inherited native configuration counts; current finite candidate diagnostics are separately callable and add no native execution.',automatic_promotions=0)
 return out,runtime,check
