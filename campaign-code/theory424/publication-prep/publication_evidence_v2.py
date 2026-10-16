"""Exact424 evidence-role adoption and explicit read-only publication views.

The nine original advisory roles are preserved. Native counts are inherited
configuration facts, never a fabricated current native execution receipt.
"""
import copy,json,re
D='campaign-code/theory424/';ADOPTION=D+'root/publication-evidence-adoption-v1.json'
ROLES={'runtime':D+'runtime/advisory-v1.json','reviewed_contracts':D+'runtime/candidate-service-contract-proposals-v1.json','contract_review':D+'runtime/mathematical-dependency-review-v1.json','canonical':D+'trajectory/canonical-trajectories-v2.json','evaluation':D+'trajectory/evaluation-v2.json','model_card':D+'trajectory/model-card-v2.json','protocol':D+'trajectory/prospective-protocol-v1.json','parser':D+'trajectory/parser-tests-v1.json','manual':D+'runtime/manual-extension-proposal-v1.md','root_contracts':D+'root/candidate-service-contracts-v1.json'}
COUNTS=('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')
def need(ok,message):
 if not ok:raise ValueError(message)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
from trajectory_schema_v1 import pin_tree,canonical_pin,canonical_path,current_validator
RUNTIME_VALIDATOR=D+'runtime/publication_validation_v1.py'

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
 need('native_composition_admission'not in adoption,'PENDING424 if new native composition is requested; retained adapter admits zero only');return(0,0)
def expected_native_counts(adoption,read,pin,capture):
 declared_native_additions(adoption,read,pin)
 return dict(inherited_Source_rules=capture['native_rules'],inherited_Source_interfaces=capture['native_interfaces'],current_entrypoint_rule_union=capture['current_entrypoint_rule_union'],current_entrypoint_interface_union=capture['current_entrypoint_interface_union'],new_native_rules=0,new_native_interfaces=0)
def validate_independent_runtime_role_map(adoption,read,pin):
 mapping=adoption['runtime_role_map'];need(mapping==pin(D+'runtime/publication-role-map-v1.json'),'Exact current runtime map required')
 review_ref=adoption['independent_runtime_review'];need(re.fullmatch(re.escape(D)+r'review-runtime/advisory-review-v[1-9][0-9]*\.json',review_ref['path'])is not None and review_ref==pin(review_ref['path']),'Fresh exact runtime review required')
 review=read(review_ref['path']);zero(review,'runtime review')
 if review.get('root_adjudicated')is True:
  need(review.get('schema')=='Theory424RootRuntimeReview-v1' and review.get('adjudicated_by')=='root' and review.get('status')in ('PASS-ADVISORY','PASS-WITH-EXPLICIT-GUARDS'),'Explicit actual root runtime review required')
  need(review.get('independent_of_runtime_implementation')is True and type(review.get('mathematical_independence_qualification'))is str and review['mathematical_independence_qualification'].strip(),'Root review must state runtime independence and mathematical review limits')
 else:
  need(review.get('status')=='PASS-ADVISORY'and review.get('root_adjudicated')is False and review.get('independent_of_primary')is True,'Independent advisory runtime authority/status')
 need(review.get('runtime_role_map')==mapping and review.get('role_map')==mapping,'Independent review must bind exact current role map')
 roles=read(mapping['path']);zero(roles,'runtime map');need(roles['schema']=='Theory424RuntimePublicationRoleMap-v1'and roles['root_adjudicated']is False,'Actual424 advisory role map')
 need(roles['roles']=={k:v for k,v in adoption['roles'].items()if k!='root_contracts'},'Adopted raw role pins differ');pin_tree(roles,pin)
 return dict(independent_review=review_ref,runtime_role_map=mapping)
def load_adoption(read,pin):
 a=read(ADOPTION);need(a.get('schema')=='Theory424PublicationEvidenceAdoption-v1'and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root','Explicit root evidence adoption');zero(a,'adoption')
 need(a.get('arithmetic_or_execution_changed')is False and a.get('new_mathematical_authority')is False,'Routing cannot change arithmetic/authority');validate_evidence_roles(a,pin)
 need(a['implementation']==pin(D+'publication-prep/publication_evidence_v2.py'),'Evidence helper changed');need(a['runtime_validator']==pin(RUNTIME_VALIDATOR),'Runtime validator changed');declared_native_additions(a,read,pin);validate_independent_runtime_role_map(a,read,pin);return a

def runtime_publication_view(read,pin,adoption,capture=None):
 return current_validator().runtime_publication_view(read,pin,adoption,capture)

def service_contract_bridge(read,pin,adoption,runtime,root_contract_ref):
 need({k:v for k,v in runtime.items()if k not in ('frozen_configuration','frozen_manual')}==runtime_publication_view(read,pin,adoption),'Runtime view differs from exact original inputs')
 roles=adoption['roles'];need(root_contract_ref==roles['root_contracts'],'Exact root service adoption required');proposal=read(roles['reviewed_contracts']['path']);root=read(root_contract_ref['path'])
 for x,n in [(proposal,'proposal'),(root,'root')]:zero(x,n);pin_tree(x,pin)
 need(proposal['schema']=='Theory424CandidateServiceContracts-v1'and proposal['root_adjudicated']is False and proposal['native_ports']==0,'Original proposal schema/authority')
 need(root['schema']==proposal['schema']and root['root_adjudicated']is True and root['root_admission_pending']is True and root['mathematics_changed']is False and root['selection_input']==roles['reviewed_contracts']and root['services']==proposal['services'],'Root exact service adoption')
 for s in root['services']:need(s['native_source_port']is False and s['native_composable']is False and type(s['automatic_promotions'])is int and s['automatic_promotions']==0,'Checked contract became native')
 need(len(root['services'])==3,'Exact three services');return dict(runtime=roles['runtime'],reviewed_contracts=roles['reviewed_contracts'],root_contracts=root_contract_ref,exact_services_preserved=True,arithmetic_or_execution_changed=False)

def native_publication_view(read,pin,adoption,capture):
 """Inherited configuration counts plus current contract guards, no native replay."""
 cfg=read(capture['current_search']['path']);need(capture['current_search']==pin(capture['current_search']['path']),'Pinned native configuration changed')
 from native_admission_v5 import native_counts_from_config
 counts=native_counts_from_config(cfg,read,pin);expected=expected_native_counts(adoption,read,pin,capture)
 for k,v in expected.items():
  if k in counts:need(counts[k]==v,'Inherited native configuration count mismatch')
 need(cfg['native_principal_product_extension']['component']=='PrincipalProduct417','Actual supporting component')
 return dict(schema='Theory424NativeBoundaryPublicationView-v1',status='PASS',automatic_promotions=0,view_is_execution_receipt=False,old_native_engine_replayed=False,frozen_configuration=capture['current_search'],frozen_manual=capture['current_manual'],local_supporting_engine_rules=24,local_supporting_engine_interfaces=33,**expected)
def native_bridge(read,pin,adoption,runtime,native,capture):
 service_contract_bridge(read,pin,adoption,runtime,adoption['roles']['root_contracts']);need(native==native_publication_view(read,pin,adoption,capture),'Derived native boundary view differs');return expected_native_counts(adoption,read,pin,capture)
def trajectory_v2_check(t,read,pin):
 from trajectory_schema_v1 import validate
 return validate(t,read,pin)
def trajectory_publication_view(read,pin,adoption):
 roles=adoption['roles'];t=read(roles['evaluation']['path']);m=read(roles['model_card']['path']);check=trajectory_v2_check(t,read,pin)
 from campaign_context_v2 import load_capture
 capture=load_capture();native=native_publication_view(read,pin,adoption,capture)
 parser=read(roles['parser']['path']);zero(parser,'parser');need(parser['total']==len(parser['tests'])==10 and all(r['rejected']is True for r in parser['tests']),'Actual ten parser hostiles')
 out=copy.deepcopy(t);out.update(training_effective_sample_size=check['training_effective_sample_size'],executed_mathematical_families=check['executed_mathematical_families'],canonical_mathematical_families=check['canonical_mathematical_families'],whole_lineage_holdout=t['whole_lineage_holdouts'],policy_results=copy.deepcopy(t['search_metrics']),mathematical_family_count_qualification='Eighty routing traces quotient fourteen question cases across six annotated producer families. Three shared checked service executions are separate from route checks. Training ESS is zero; informed annotation diagnostics do not establish learned generalization.')
 review_ref=adoption['independent_runtime_review'];need(review_ref==pin(review_ref['path']),'Exact independent runtime metadata qualification');review=read(review_ref['path']);qualifications=review['qualifications'];need(type(qualifications)is list and qualifications,'Explicit independent runtime qualifications required')
 out['leakage_audit']=dict(frozen_original_fields=copy.deepcopy(t['leakage_audit']),independent_review=review_ref,operative_publication_qualifications=qualifications,training_ESS=0,original_fields_not_rewritten=True)
 out['useful_partial_constructions']=dict(source=roles['evaluation'],counts_by_policy=check['useful_partials_by_policy'],companion_policies_are_not_independent_constructions=True,authority='Actual local operands with explicit larger residuals; three existing service receipts are shared. Trajectory construction calls are zero.')
 out['bounded_no_path']=dict(atlas=roles['canonical'],grammar='Frozen explicitly annotated receiver/output contracts and finite guard-action DAG',visible_slice=['Seven inherited423 contracts before annotation, then six current424 producer contracts; unannotated candidates remain unresolved'],model=m['model'],budget=t['equal_cap'],reopening='Supply the exact missing original interface, change a guard, or expand reviewed receiver contracts. A bounded no-path is not a global impossibility claim.')
 out['comparison_limit']=dict(model_card=roles['model_card'],primitive_budget_limitation='Equal cap of three contract checks and zero constructors per routing episode; arithmetic costs across service families are not equated. Additional annotations are explicitly charged.',readiness_failure=t['RL_gate'],annotation_cost=t['annotation_cost'],equal_budget_comparison=t['search_metrics'])
 runtime={k:native[k]for k in COUNTS};runtime.update(source=roles['evaluation'],raw_field_qualification='Inherited native configuration counts; current diagnostics are separately callable and add no native execution.',automatic_promotions=0)
 return out,runtime,check
