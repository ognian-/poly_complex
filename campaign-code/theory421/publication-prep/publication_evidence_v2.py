"""Exact421 evidence-role adoption and explicit read-only publication views.

The nine original advisory roles are preserved. Native counts are inherited
configuration facts, never a fabricated current native execution receipt.
"""
import copy,json,re
D='campaign-code/theory421/';ADOPTION=D+'root/publication-evidence-adoption-v1.json'
ROLES={'runtime':D+'runtime/advisory-v1.json','reviewed_contracts':D+'runtime/candidate-service-contract-proposals-v2.json','contract_review':D+'runtime/mathematical-dependency-review-v1.json','canonical':D+'trajectory/canonical-trajectories-v1.json','evaluation':D+'trajectory/evaluation-v1.json','model_card':D+'trajectory/model-card-v1.json','protocol':D+'trajectory/prospective-protocol-v1.json','parser':D+'trajectory/parser-tests-v1.json','manual':D+'runtime/manual-extension-proposal-v1.md','root_contracts':D+'root/candidate-service-contracts-v1.json'}
COUNTS=('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')
def need(ok,message):
 if not ok:raise ValueError(message)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
from trajectory_schema_v1 import pin_tree,canonical_pin,canonical_path

def validate_evidence_roles(a,pin):
 need(set(a['roles'])==set(ROLES),'Exact current evidence role set differs');need(set(a['role_owners'])==set(ROLES),'Exact role-owner map required')
 for role,path in ROLES.items():
  ref=a['roles'][role];owner=path[len(D):].split('/')[0]
  need(a['role_owners'][role]==owner and ref['path']==path and ref==pin(path),'Wrong exact evidence owner/path/pin: '+role)
 return a['roles']
def same_frozen_content(left,right,pin,label):
 need(left==pin(left['path'])and right==pin(right['path']),label+' changed content');need(all(left[k]==right[k]for k in ('bytes','sha256')),label+' frozen bytes differ');return True
def declared_native_additions(adoption,read,pin):
 need('native_composition_admission'not in adoption,'No new420 native composition is admitted');return(0,0)
def expected_native_counts(adoption,read,pin,capture):
 declared_native_additions(adoption,read,pin)
 return dict(inherited_Source_rules=capture['native_rules'],inherited_Source_interfaces=capture['native_interfaces'],current_entrypoint_rule_union=capture['current_entrypoint_rule_union'],current_entrypoint_interface_union=capture['current_entrypoint_interface_union'],new_native_rules=0,new_native_interfaces=0)
def validate_independent_runtime_role_map(adoption,read,pin):
 mapping=adoption['runtime_role_map'];need(mapping==pin(D+'runtime/publication-role-map-v1.json'),'Exact current runtime map required')
 review_ref=adoption['independent_runtime_review'];need(re.fullmatch(re.escape(D)+r'review-runtime/advisory-review-v[1-9][0-9]*\.json',review_ref['path'])is not None and review_ref==pin(review_ref['path']),'Fresh exact runtime review required')
 review=read(review_ref['path']);zero(review,'independent runtime review');need(review.get('status')=='PASS-ADVISORY'and review.get('root_adjudicated')is False and review.get('independent_of_primary')is True,'Independent runtime authority/status')
 need(review.get('runtime_role_map')==mapping and review.get('role_map')==mapping,'Independent review must bind exact original role map')
 roles=read(mapping['path']);zero(roles,'runtime map');need(roles['root_adjudicated']is False and roles['service_role_count']==5,'Actual five candidate services')
 need(roles['roles']=={k:v for k,v in adoption['roles'].items()if k!='root_contracts'},'Adopted raw role pins differ');pin_tree(roles,pin)
 return dict(independent_review=review_ref,runtime_role_map=mapping)
def load_adoption(read,pin):
 a=read(ADOPTION);need(a.get('schema')=='Theory421PublicationEvidenceAdoption-v1'and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root','Explicit root evidence adoption');zero(a,'adoption')
 need(a.get('arithmetic_or_execution_changed')is False and a.get('new_mathematical_authority')is False,'Routing cannot change arithmetic/authority');validate_evidence_roles(a,pin)
 need(a['implementation']==pin(D+'publication-prep/publication_evidence_v2.py'),'Evidence helper changed');declared_native_additions(a,read,pin);validate_independent_runtime_role_map(a,read,pin);return a

def runtime_publication_view(read,pin,adoption,capture=None):
 """A labeled derived view; original advisory and all executed outputs stay intact."""
 roles=adoption['roles'];raw=read(roles['runtime']['path']);zero(raw,'runtime advisory');pin_tree(raw,pin)
 need(raw['schema']=='Theory421RuntimeAdvisory-v1'and raw['status']=='COMPLETE-SCOPED-ADVISORY-ROOT-ADMISSION-REQUIRED'and raw['root_adjudicated']is False and raw['services']==5,'Actual current runtime advisory')
 proposal=read(roles['reviewed_contracts']['path']);registry_ref=pin(D+'runtime/proposed-service-registry-v2.json');registry=read(registry_ref['path']);old_ref=registry['previous_registry'];need(old_ref==pin('atlas-deltas/theory420/checked-source-services-v1.json'),'Actual previous registry')
 old=read(old_ref['path']);inherited=len(old['services']);added=len(proposal['services']);need(inherited==registry['inherited_services']==293 and registry['new_services']==added==5 and len(registry['services'])==inherited+added,'Actual checked registry counts')
 need(registry['services'][:inherited]==old['services']and registry['services'][inherited:]==proposal['services'],'Exact checked registry prefix/suffix')
 tests=read(raw['tests']['path']);zero(tests,'tests');pin_tree(tests,pin);need(tests['status']=='PASS'and tests['all_expectations_met']is True and len(tests['cases'])==tests['case_count']==50 and all(c['expectation_met']is True for c in tests['cases']),'Actual syntax/domain tests');need(sum(c['actual_success']for c in tests['cases'])==tests['success_count']==10 and tests['hostile_rejections']==39 and tests['operational_refusals']==1,'Exact positive/hostile/operational-refusal accounting')
 for c in tests['cases']:
  response=read(c['response']['path']);need(response['native_composable']is False,'Runtime response became native');zero(response,'response');need(response['status']==c['actual_status']and c['actual_success']==(c['exit_code']==0 and response['status']=='PASS'),'Actual runtime result differs')
 dependencies=read(roles['contract_review']['path']);zero(dependencies,'dependencies');pin_tree(dependencies,pin);need(dependencies['schema']=='Theory421RuntimeMathematicalDependencyReview-v1'and {s['service']for s in dependencies['services']}=={s['id']for s in proposal['services']},'Each service mathematical guards required')
 out=dict(schema='Theory421RuntimePublicationView-v1',status='PASS',automatic_promotions=0,original_advisory=roles['runtime'],view_is_execution_receipt=False,reviewed_contracts=roles['reviewed_contracts'],proposed_service_registry=registry_ref,inherited_service_count=inherited,new_services=added,total_services=inherited+added,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0)
 if capture is not None:out.update(frozen_configuration=capture['current_search'],frozen_manual=capture['current_manual'])
 return out

def service_contract_bridge(read,pin,adoption,runtime,root_contract_ref):
 need({k:v for k,v in runtime.items()if k not in ('frozen_configuration','frozen_manual')}==runtime_publication_view(read,pin,adoption),'Runtime view differs from exact original inputs')
 roles=adoption['roles'];need(root_contract_ref==roles['root_contracts'],'Exact root service adoption required');proposal=read(roles['reviewed_contracts']['path']);root=read(root_contract_ref['path'])
 for x,n in [(proposal,'proposal'),(root,'root')]:zero(x,n);pin_tree(x,pin)
 need(proposal['schema']=='Theory421CandidateServiceContracts-v1'and proposal['root_adjudicated']is False and set(proposal)=={'schema','automatic_promotions','root_adjudicated','services'},'Original proposal schema/authority')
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
 return dict(schema='Theory421NativeBoundaryPublicationView-v1',status='PASS',automatic_promotions=0,view_is_execution_receipt=False,old_native_engine_replayed=False,frozen_configuration=capture['current_search'],frozen_manual=capture['current_manual'],local_supporting_engine_rules=24,local_supporting_engine_interfaces=33,**expected)
def native_bridge(read,pin,adoption,runtime,native,capture):
 service_contract_bridge(read,pin,adoption,runtime,adoption['roles']['root_contracts']);need(native==native_publication_view(read,pin,adoption,capture),'Derived native boundary view differs');return expected_native_counts(adoption,read,pin,capture)
def trajectory_v2_check(t,read,pin):
 from trajectory_schema_v1 import validate
 return validate(t,read,pin)
def trajectory_publication_view(read,pin,adoption):
 roles=adoption['roles'];t=read(roles['evaluation']['path']);m=read(roles['model_card']['path']);p=read(roles['protocol']['path']);check=trajectory_v2_check(t,read,pin)
 from campaign_context_v2 import load_capture
 capture=load_capture();native=native_publication_view(read,pin,adoption,capture)
 parser=read(roles['parser']['path']);zero(parser,'parser');need(parser['schema']=='Theory421TrajectoryParserTests-v1'and parser['status']=='PASS'and len(parser['rows'])==8 and all(r['rejected']is True for r in parser['rows']),'Exact finite typed DAG hostile parser')
 out=copy.deepcopy(t);out.update(training_effective_sample_size=0,executed_mathematical_families=check['executed_mathematical_families'],canonical_mathematical_families=t['independent_families'],whole_lineage_holdout=t['whole_lineage_holdouts'],policy_results=copy.deepcopy(t['metrics']),mathematical_family_count_qualification='Five operational families in four whole lineages; equal-family operational ESS5, conservative lineage ESS4, training ESS0. No independent learned-generalization claim.')
 out['useful_partial_constructions']=dict(source=roles['evaluation'],counts_by_policy=check['useful_partials_by_policy'],companion_policies_are_not_independent_constructions=True,authority='Exact finite typed baseline outcomes; public admission separate.')
 out['bounded_no_path']=dict(atlas=roles['canonical'],grammar='Five explicit detached contracts and the fixed finite action DAG',visible_slice=sorted({r['initial_visible_slice']for r in read(roles['canonical']['path'])['records']}),model=m['model'],budget=p['checker_budget_per_episode'],reopening='Supply the missing typed receiver conversion and exact checker; no global no-path claim.')
 out['comparison_limit']=dict(model_card=roles['model_card'],primitive_budget_limitation='Equal cap2 constructor calls per episode; no common cross-family primitive cost or genuinely branching recorder comparison is claimed in421.',readiness_failure=t['readiness'],equal_budget_comparison=t['metrics'])
 runtime={k:native[k]for k in COUNTS};runtime.update(source=roles['evaluation'],raw_field_qualification='Inherited configuration counts, five bounded operational families, no new native execution or training.',automatic_promotions=0)
 return out,runtime,check
