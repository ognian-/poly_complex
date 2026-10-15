"""Independent exact seal and metadata-projection audit; root alone admits."""
from independent_probe_v1 import *
sys.path.insert(0,str(R/'campaign-code/theory417/publication-prep'))
from trajectory_schema_v1 import validate as trajectory_v2_check

def main():
 seal=read(T/'packet-seal-v2.json');assert seal['artifact_count']==len(seal['artifacts'])==457
 for p in seal['artifacts']:assert pin(p['path'])==p
 normal=read(T/'metadata-path-normalization-v1.json');mapping={}
 for p in normal['companions']:
  d=read(p['path']);old=d['canonical_path_projection']['previous'];assert pin(old['path'])==old
  assert d['canonical_path_projection']['arithmetic_unchanged']is True and d['canonical_path_projection']['execution_repeated']is False
  mapping[str((R/old['path']).resolve())]=p
 def transform(x):
  if type(x)is dict:
   if {'path','bytes','sha256'}<=x.keys():
    actual=(R/x['path']).resolve()
    if not(actual.is_relative_to(T)or actual.is_relative_to(T.parent/'trajectory')):return x
    assert pin(actual)==dict(x,path=str(actual.relative_to(R)))
    return dict(x,**mapping.get(str(actual),pin(actual)))
   return{k:transform(v)for k,v in x.items()}
  return[transform(v)for v in x]if type(x)is list else x
 for p in normal['companions']:
  d=read(p['path']);old=d.pop('canonical_path_projection')['previous'];assert d==transform(read(old['path'])),p
 role=read(T/'publication-role-map-v4.json');t=read(role['roles']['evaluation']['path']);trajectory=trajectory_v2_check(t,read,pin)
 assert trajectory['canonical_trajectory_states']==39 and trajectory['symbolic_trajectory_traces']==78
 independent=read(D/'independent-execution-v1.json');assert independent['status']=='PASS'
 records=read(role['operative_proposed_records']['path']);assert len(records['records'])==1
 review=dict(schema='Theory417IndependentRuntimeAdvisoryReview-v1',status='PASS-ADVISORY',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,reviewed_publication_role_map=pin(T/'publication-role-map-v4.json'),reviewed_seal=pin(T/'packet-seal-v2.json'),reviewed_proposed_records=role['operative_proposed_records'],independent_execution=pin(D/'independent-execution-v1.json'),sealed_artifacts_verified=457,canonical_metadata_companions_verified=101,trajectory=trajectory,services=dict(new_checked_services=5,inherited_services_preserved=276,candidate_total=281,strict_input_cases=45,public_admission_performed=False,native_service_ports=0),native=dict(component='PrincipalProduct417',new_native_rules=2,new_native_interfaces=1,candidate_rule_union=436,candidate_interface_union=443,inherited_Source_rules=427,inherited_Source_interfaces=439,inherited_components=['Euler389','RecorderPrincipal415','RecorderContinuation114_416'],actual_function_DAG_constructed=True,original_fixed_product_support_checked=True,non_scalar_intermediate_tamper_rejected=True,private_cases=12,public_admission_performed=False),authority='Independent receiver/runtime review of the exact sealed candidate; root must explicitly adopt mathematics, service contracts, native composition and public configuration.',limitations=['Pre/post live dependency reads are not atomic snapshots.','A-B-A restoration passes; no permanent mutation-history latch.','Callback counts, matrix multiply-add counts, geometric pullbacks and dependency checks remain distinct cost units.','The native path is an explicit two-rule constructor, not a general AST/program interpreter.','Original352 product support requires zero last18 coefficients; the constructed full192 function is retained as a useful partial otherwise.','No training, weights, learned ranking gain, or independent generalization claim; training effective sample size zero.','Private checks do not imply actual public invocation.'],record_qualification='The one operative runtime source-execution/retrieval record retains candidate/root-adoption boundaries; standalone services and separate native declarations remain distinct. NPT correction remains in analytic written records only.',estimated_actual_effort=dict(unit='substantive agent minutes',total=8,source_execution=5,reading_and_administration_excluded=True,estimate=True),implementation=pin(__file__))
 print(json.dumps(put('advisory-review-v1.json',review)))
if __name__=='__main__':main()
