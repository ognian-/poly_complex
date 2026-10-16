"""Exact422 evidence-role adoption and explicit read-only publication views.

The nine original advisory roles are preserved. Native counts are inherited
configuration facts, never a fabricated current native execution receipt.
"""
import copy,json,re
D='campaign-code/theory422/';ADOPTION=D+'root/publication-evidence-adoption-v1.json'
ROLES={'runtime':D+'runtime/advisory-v1.json','reviewed_contracts':D+'runtime/candidate-service-contract-proposals-v2.json','contract_review':D+'runtime/mathematical-dependency-review-v1.json','canonical':D+'trajectory/canonical-trajectories-v1.json','evaluation':D+'trajectory/evaluation-v1.json','model_card':D+'trajectory/model-card-v1.json','protocol':D+'trajectory/prospective-protocol-v1.json','parser':D+'trajectory/parser-tests-v1.json','manual':D+'runtime/manual-extension-proposal-v1.md','root_contracts':D+'root/candidate-service-contracts-v1.json'}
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
    raise ValueError('PENDING422: actual runtime role map and independent review; predecessor outcomes are not current evidence.')
def load_adoption(read,pin):
 a=read(ADOPTION);need(a.get('schema')=='Theory422PublicationEvidenceAdoption-v1'and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root','Explicit root evidence adoption');zero(a,'adoption')
 need(a.get('arithmetic_or_execution_changed')is False and a.get('new_mathematical_authority')is False,'Routing cannot change arithmetic/authority');validate_evidence_roles(a,pin)
 need(a['implementation']==pin(D+'publication-prep/publication_evidence_v2.py'),'Evidence helper changed');declared_native_additions(a,read,pin);validate_independent_runtime_role_map(a,read,pin);return a

def runtime_publication_view(read,pin,adoption,capture=None):
    raise ValueError('PENDING422: actual runtime cases, outcomes, contracts and registry counts; predecessor outcomes are not current evidence.')

def service_contract_bridge(read,pin,adoption,runtime,root_contract_ref):
    raise ValueError('PENDING422: actual reviewed contract schema and root service admission; predecessor outcomes are not current evidence.')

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
    raise ValueError('PENDING422: actual trajectory schema, families, costs and holdouts; predecessor outcomes are not current evidence.')
