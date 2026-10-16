"""Exact423 evidence-role adoption and explicit read-only publication views.

The nine original advisory roles are preserved. Native counts are inherited
configuration facts, never a fabricated current native execution receipt.
"""
import copy,json,re
D='campaign-code/theory423/';ADOPTION=D+'root/publication-evidence-adoption-v1.json'
ROLES={'runtime':D+'runtime/advisory-v1.json','reviewed_contracts':D+'runtime/candidate-service-contract-proposals-v1.json','contract_review':D+'runtime/mathematical-dependency-review-v1.json','canonical':D+'trajectory/canonical-trajectories-v2.json','evaluation':D+'trajectory/evaluation-v2.json','model_card':D+'trajectory/model-card-v2.json','protocol':D+'trajectory/prospective-protocol-v1.json','parser':D+'trajectory/parser-tests-v1.json','manual':D+'runtime/manual-extension-proposal-v1.md','root_contracts':D+'root/candidate-service-contracts-v1.json'}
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
 need('native_composition_admission'not in adoption,'PENDING423 if new native composition is requested; retained adapter admits zero only');return(0,0)
def expected_native_counts(adoption,read,pin,capture):
 declared_native_additions(adoption,read,pin)
 return dict(inherited_Source_rules=capture['native_rules'],inherited_Source_interfaces=capture['native_interfaces'],current_entrypoint_rule_union=capture['current_entrypoint_rule_union'],current_entrypoint_interface_union=capture['current_entrypoint_interface_union'],new_native_rules=0,new_native_interfaces=0)
def validate_independent_runtime_role_map(adoption,read,pin):
 mapping=adoption['runtime_role_map'];need(mapping==pin(D+'runtime/publication-role-map-v1.json'),'Exact current runtime map required')
 review_ref=adoption['independent_runtime_review'];need(re.fullmatch(re.escape(D)+r'review-runtime/advisory-review-v[1-9][0-9]*\.json',review_ref['path'])is not None and review_ref==pin(review_ref['path']),'Fresh exact runtime review required')
 review=read(review_ref['path']);zero(review,'independent runtime review');need(review.get('status')=='PASS-ADVISORY'and review.get('root_adjudicated')is False and review.get('independent_of_primary')is True,'Independent runtime authority/status')
 need(review.get('runtime_role_map')==mapping and review.get('role_map')==mapping,'Independent review must bind exact current role map')
 roles=read(mapping['path']);zero(roles,'runtime map');need(roles['schema']=='Theory423RuntimePublicationRoleMap-v1'and roles['root_adjudicated']is False,'Actual423 advisory role map')
 need(roles['roles']=={k:v for k,v in adoption['roles'].items()if k!='root_contracts'},'Adopted raw role pins differ');pin_tree(roles,pin)
 return dict(independent_review=review_ref,runtime_role_map=mapping)
def load_adoption(read,pin):
 a=read(ADOPTION);need(a.get('schema')=='Theory423PublicationEvidenceAdoption-v1'and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root','Explicit root evidence adoption');zero(a,'adoption')
 need(a.get('arithmetic_or_execution_changed')is False and a.get('new_mathematical_authority')is False,'Routing cannot change arithmetic/authority');validate_evidence_roles(a,pin)
 need(a['implementation']==pin(D+'publication-prep/publication_evidence_v2.py'),'Evidence helper changed');declared_native_additions(a,read,pin);validate_independent_runtime_role_map(a,read,pin);return a

def runtime_publication_view(read,pin,adoption,capture=None):
 from collections import Counter
 roles=adoption['roles'];raw=read(roles['runtime']['path']);zero(raw,'runtime');pin_tree(raw,pin)
 need(raw['schema']=='Theory423RuntimeAdvisory-v1'and raw['status']=='READY-FOR-INDEPENDENT-ROOT-REVIEW'and raw['root_adjudicated']is False,'Actual423 runtime advisory')
 proposal=read(roles['reviewed_contracts']['path']);registry_ref=raw['registry'];need(registry_ref==pin(registry_ref['path']),'Current candidate registry pin');registry=read(registry_ref['path']);old_ref=registry['previous_registry'];need(old_ref==pin('atlas-deltas/theory422/checked-source-services-v1.json'),'Actual422 inherited registry')
 old=read(old_ref['path']);inherited=len(old['services']);added=len(proposal['services']);need(inherited==registry['inherited_services']==303 and added==registry['new_services']==5 and len(registry['services'])==308,'Actual303+5 registry counts')
 need(registry['services'][:inherited]==old['services']and registry['services'][inherited:]==proposal['services'],'Exact inherited prefix and candidate suffix')
 outcomes=Counter();tested=set();initial=[]
 for key,schema,count in [('tests','Theory423CurrentServiceTests-v1',31),('ns_tests','Theory423NSServiceTests-v1',7)]:
  tests=read(raw[key]['path']);zero(tests,key);pin_tree(tests,pin);need(tests['schema']==schema and len(tests['tests'])==count,'Actual initial service test dimensions')
  for c in tests['tests']:
   response=read(c['response']['path']);zero(response,'response');need(response.get('native_composable')is not True and response['status']==c['status'],'Actual service response authority/status')
   good=c['case']=='changed-valid';need((c['status']=='CHECKED-INSTANCE')==good and c['status']in ('CHECKED-INSTANCE','REJECTED','GUARDED-REFUSAL'),'Exact valid/hostile service outcome')
   need((c['exit_code']==0)==good,'Actual service exit status');outcomes[c['status']]+=1;tested.add(c.get('service','ns-period'));initial.append(c)
 need(len(initial)==raw['service_tests_total']==38 and outcomes['CHECKED-INSTANCE']==raw['accepted_distinct_service_families']==5,'Actual initial invocation counts')
 need(tested=={r['family']for r in proposal['services']},'Each current service family tested')
 dispatched=read(raw['dispatcher_tests']['path']);zero(dispatched,'dispatcher');pin_tree(dispatched,pin);need(dispatched['schema']=='Theory423ActualDispatcherTests-v1'and dispatched['all_expected']is True and len(dispatched['tests'])==10,'Actual current dispatcher evidence')
 by={r['family']:r for r in proposal['services']};dispatch_outcomes=Counter();dispatch_pairs=set()
 for c in dispatched['tests']:
  family=c['service'];service=by[family];need(c['row']['id']==service['id']and c['row']['implementation']==service['implementation']and c['row']['output_schema']==service['output_schema'],'Dispatcher executed another service row')
  response,exitcode=read(c['response']['path']);zero(response,'dispatcher response');need(response['status']==c['outer_status']and response['atlas_mutated']is False and response['native_source_port']is False,'Dispatcher authority/status')
  good=c['case']=='valid';need(response['status']==('checked'if good else'guard-rejected')and(exitcode==0)==good,'Dispatcher exact positive/hostile boundary')
  if good:need(response['output']['schema']==service['output_schema']and response['output']['status']=='CHECKED-INSTANCE'and response['output']['native_composable']is False,'Nested actual checked output')
  dispatch_outcomes[response['status']]+=1;dispatch_pairs.add((family,c['case']))
 need(dispatch_pairs=={(f,c)for f in by for c in ('valid','wrong-service')}and raw['additional_actual_dispatcher_tests']==10 and raw['total_operative_invocations']==48,'Actual dispatcher family/control count')
 dependencies=read(roles['contract_review']['path']);zero(dependencies,'dependencies');pin_tree(dependencies,pin);need(dependencies['contracts']==roles['reviewed_contracts']and dependencies['public_dispatch']==raw['dispatcher_tests']and dependencies['guards_preserved']is True,'Exact mathematical dependency review')
 qualification=read(raw['current_producer_qualification']['path']);zero(qualification,'producer qualification');pin_tree(qualification,pin);need(qualification['qualification']==pin(D+'root/octic-native-coordinate-qualification-v1.json'),'Current octic native coordinate qualification required')
 out=dict(schema='Theory423RuntimePublicationView-v1',status='PASS',automatic_promotions=0,original_advisory=roles['runtime'],view_is_execution_receipt=False,reviewed_contracts=roles['reviewed_contracts'],proposed_service_registry=registry_ref,inherited_service_count=inherited,new_services=added,total_services=inherited+added,initial_service_test_invocations=38,current_dispatcher_invocations=10,initial_service_outcomes=dict(outcomes),dispatcher_outcomes=dict(dispatch_outcomes),public_admission_performed=False,registry_mutated=False,admitted_native_ports=0)
 if capture is not None:out.update(frozen_configuration=capture['current_search'],frozen_manual=capture['current_manual'])
 return out

def service_contract_bridge(read,pin,adoption,runtime,root_contract_ref):
 need({k:v for k,v in runtime.items()if k not in ('frozen_configuration','frozen_manual')}==runtime_publication_view(read,pin,adoption),'Runtime view differs from exact original inputs')
 roles=adoption['roles'];need(root_contract_ref==roles['root_contracts'],'Exact root service adoption required');proposal=read(roles['reviewed_contracts']['path']);root=read(root_contract_ref['path'])
 for x,n in [(proposal,'proposal'),(root,'root')]:zero(x,n);pin_tree(x,pin)
 need(proposal['schema']=='Theory423CandidateServiceContracts-v1'and proposal['root_adjudicated']is False and proposal['native_ports']==0,'Original proposal schema/authority')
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
 return dict(schema='Theory423NativeBoundaryPublicationView-v1',status='PASS',automatic_promotions=0,view_is_execution_receipt=False,old_native_engine_replayed=False,frozen_configuration=capture['current_search'],frozen_manual=capture['current_manual'],local_supporting_engine_rules=24,local_supporting_engine_interfaces=33,**expected)
def native_bridge(read,pin,adoption,runtime,native,capture):
 service_contract_bridge(read,pin,adoption,runtime,adoption['roles']['root_contracts']);need(native==native_publication_view(read,pin,adoption,capture),'Derived native boundary view differs');return expected_native_counts(adoption,read,pin,capture)
def trajectory_v2_check(t,read,pin):
 from trajectory_schema_v1 import validate
 return validate(t,read,pin)
def trajectory_publication_view(read,pin,adoption):
 roles=adoption['roles'];t=read(roles['evaluation']['path']);m=read(roles['model_card']['path']);check=trajectory_v2_check(t,read,pin)
 from campaign_context_v2 import load_capture
 capture=load_capture();native=native_publication_view(read,pin,adoption,capture)
 parser=read(roles['parser']['path']);zero(parser,'parser');need(parser['total']==len(parser['tests'])==7 and all(r['rejected']is True for r in parser['tests']),'Actual finite DAG parser hostiles')
 out=copy.deepcopy(t);out.update(training_effective_sample_size=0,executed_mathematical_families=7,canonical_mathematical_families=7,whole_lineage_holdout=t['whole_lineage_holdouts'],policy_results=copy.deepcopy(t['search_metrics']),mathematical_family_count_qualification='Seven manually annotated producer families plus one unavailable original-marking control;22 canonical cases quotient46 routing traces. No independent training episodes, ESS0, no learned generalization.')
 review_ref=adoption['independent_runtime_review'];need(review_ref==pin(review_ref['path']),'Exact independent runtime metadata qualification');review=read(review_ref['path']);qualifications=[q for q in review['qualifications']if q['id']in ('metadata-feature-scope','holdout-semantics')];need({q['id']for q in qualifications}=={'metadata-feature-scope','holdout-semantics'},'Explicit metadata/holdout qualification required');out['leakage_audit']=dict(frozen_original_fields=copy.deepcopy(t['leakage_audit']),independent_review=review_ref,operative_publication_qualifications=qualifications,training_ESS=0,original_fields_not_rewritten=True)
 out['useful_partial_constructions']=dict(source=roles['evaluation'],counts_by_policy=check['useful_partials_by_policy'],companion_policies_are_not_independent_constructions=True,authority='Retained actual local operands with explicit absent larger interfaces. Four existing execution receipts are shared; trajectory export performs zero new constructor calls.')
 out['bounded_no_path']=dict(atlas=roles['canonical'],grammar='Seven explicitly annotated contracts and a finite guard-action DAG; unannotated historical candidates remain unresolved',visible_slice=['Seven named actual423 original receivers and unavailable original marking control'],model=m['model'],budget=t['equal_cap'],reopening='Supply the explicit missing original marking, integral, Floer, observer, crystalline or physical/posterior producer, or extend reviewed receiver contracts. No global no-path claim.')
 out['comparison_limit']=dict(model_card=roles['model_card'],primitive_budget_limitation='Equal cap3 exact contract checks and1 constructor per episode; actual arithmetic costs across families are not equated. Source annotations are manual.',readiness_failure='No training, independent semantic relevance labels or learned gain; at mostseven conservative source families.',equal_budget_comparison=t['search_metrics'])
 runtime={k:native[k]for k in COUNTS};runtime.update(source=roles['evaluation'],raw_field_qualification='Inherited native configuration counts; current finite candidate diagnostics are separately callable and add no native execution.',automatic_promotions=0)
 return out,runtime,check
