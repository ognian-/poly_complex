from common421_v1 import *

def main():
 roles=read(D/'publication-role-map-v1.json');assert len(roles['roles'])==9 and roles['service_role_count']==5
 for k,p in roles['roles'].items():
  b=checked(p)
  if k!='manual':json.loads(b)
 contracts=read(D/'candidate-service-contract-proposals-v2.json');reg=read(D/'proposed-service-registry-v2.json');old=read(read('theory420-search-current-v1.json')['checked_source_services']['manifest']['path']);assert len(old['services'])==293 and len(reg['services'])==298 and reg['services'][:293]==old['services']
 for s in contracts['services']:
  for p in [s['implementation'],s['dependency_manifest'],s['positive'],s['changed'],*s['dependencies'],*s['evidence']]:checked(p)
  assert s['native_composable']is False and s['automatic_promotions']==0
 tests=read(D/'service-tests-v2.json');assert tests['case_count']==50 and tests['success_count']==10 and tests['hostile_rejections']==39 and tests['operational_refusals']==1
 for r in tests['cases']:checked(r['input']);checked(r['response']);assert r['expectation_met']
 c=read(D/'coverage-v1.json');assert [c[k]for k in ['literal_bindings','literal_variants','discovery_consumers','source_consumers','discussion_consumers','current_qualifications','peer_records']]==[20,9,14,10,1,369,88]
 for r in read(D/'consumer-handoff-v1.json')['roles'].values():checked(r)
 ev=read(D.parent/'trajectory/evaluation-v1.json');assert [ev[k]for k in ['raw_episodes','canonical_records','independent_families','independent_lineages']]==[24,12,5,4]
 put('seal-validation-v1.json',dict(schema='Theory421RuntimeSealValidation-v1',status='PASS',raw_roles=9,service_roles=5,unchanged_inherited_service_prefix=293,proposed_service_registry_count=298,runtime_cases=50,valid_computations=10,hostile_rejections=39,operational_refusals=1,literal_consumers=20,variant_consumers=9,discovery_consumers=14,literal_source_consumers=10,bibliographic_source_anomaly_count=1,discussion_consumers=1,qualified_receiver_consumers=369,current_peer_records=88,trajectory_episodes=24,canonical_records=12,independent_families=5,whole_lineages=4,native_admissions=0,automatic_promotions=0))
 files=[]
 for base in [D,D.parent/'trajectory']:
  for p in sorted(base.rglob('*')):
   if p.is_file()and '__pycache__'not in p.parts and p.name!='seal-v1.json':files.append(pin(p))
 put('seal-v1.json',dict(schema='Theory421RuntimeTrajectorySeal-v1',status='FROZEN-ADVISORY',owned_files=files,validation=pin(D/'seal-validation-v1.json'),root_adjudicated=False,automatic_promotions=0));print('PASS sealed',len(files),'owned files')
if __name__=='__main__':main()
