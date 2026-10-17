"""Exercise the unchanged public loader on isolated nonpublishable registry fixtures.
The admission-shaped file contains loader test tokens only; root_adjudicated=False.
No current alias, publication stage, admission or authoritative registry is created.
"""
from common_v1 import *
from campaign_config_v1 import BASELINE_CONFIGURATION
import sys,time
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service_context_429 as public

def run():
 s=Store();base=s.read(BASELINE_CONFIGURATION);baseline_services=s.checked(base['checked_source_services']['manifest'])['services'];need(len(baseline_services)==386,'Inherited service count')
 fixtures={};runs=[]
 for version in [2,3]:
  prefix=OWN+f'loader-fixtures-v3/service-version-{version}/';candidate=s.read(OWN+f'service-inputs-v{version}/candidate-service-contracts.json');rows=baseline_services+candidate['services'];need(len(rows)==400 and len({r['id']for r in rows})==400,'Four hundred distinct services')
  registry=copy.deepcopy(s.checked(base['checked_source_services']['manifest']));registry.update(services=rows,new_services=14,inherited_services=386,root_adjudicated=False,root_admission_pending=True,public_admission_performed=False,current_authority_decision=None,test_fixture_only=True,authority_status='NONPUBLISHABLE-LOADER-TEST-FIXTURE')
  rp=write_owned(prefix+'candidate-registry.json',registry)
  admission=dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',root_adjudicated=False,test_fixture_only=True,authority_status='NONPUBLISHABLE-LOADER-TEST-FIXTURE',fixture_explanation='The fixed adjudicated_by/status tokens exercise the retained loader. They are synthetic test data, not a root decision; root_adjudicated is false and no publication input refers to this fixture.',registry=rp,decisions=[dict(id=r['id'],record_sha256=sha256(public.core.canonical(r)).hexdigest())for r in rows],automatic_promotions=0)
  ap=write_owned(prefix+'synthetic-admission-test-fixture.json',admission)
  cfg=copy.deepcopy(base);cfg.update(root_publication_admission=None,immutable_configuration=None,test_fixture_only=True,authority_status='NONPUBLISHABLE-LOADER-TEST-FIXTURE',root_adjudicated=False);cfg['checked_source_services'].update(manifest=rp,admission=ap,services=400)
  cp=write_owned(prefix+'isolated-loader-configuration.json',cfg);fixtures[version]=dict(configuration=cp,registry=rp,synthetic_admission=ap)
  started=time.monotonic()
  try:
   loaded=public.load(ROOT/cp['path']);status='loaded';reason=None
  except ValueError as error:loaded=None;status='refused';reason=str(error)
  elapsed=time.monotonic()-started
  if version==2:need(status=='refused'and reason=='Invalid admitted execution budget','Preserved v2 loader defect')
  else:need(status=='loaded'and len(loaded[0])==400 and len(loaded[3])==2,'Actual v3 full public loader')
  runs.append(dict(version=version,status=status,reason=reason,elapsed_seconds=elapsed,loaded_services=len(loaded[0])if loaded else None,loaded_historical_corrections=len(loaded[3])if loaded else None,configuration=cp))
  print('loader version',version,status,'seconds',round(elapsed,3),flush=True)
 v3=s.read(OWN+'service-inputs-v3/candidate-service-contracts.json');spec=s.read(OWN+'service-inputs-v3/service-specifications.json')['services'];need(all(1<=r['timeout_seconds']<=300 for r in v3['services'])and all(1<=r['timeout_seconds']<=280 for r in spec.values()),'v3 budgets')
 rows={r['id']:r for r in v3['services']};runtime=[]
 for ident in ['t431-integral-twisted-frame-cupi-checked-v1','t431-integral-joint-seven-rule-recorder-checked-v1']:
  row=rows[ident];need(row['timeout_seconds']==300 and spec[ident]['timeout_seconds']==280,'IH actual narrowed budgets')
  for label in ['positive','changed']:
   req=s.checked(row[label]);start=time.monotonic();out,code=public.core.execute(row,req);elapsed=time.monotonic()-start
   need(code==0 and out['status']=='checked'and out['output']['child_status']=='PASS','IH actual bounded execution')
   if ident.endswith('recorder-checked-v1')and label=='changed':need(out['output']['child_output']['result']['original_result']['status']=='REFINE','Nested recorder outcome')
   op=write_owned(OWN+'loader-validation-v3/'+ident+'-'+label+'.json',dict(request=row[label],returncode=code,elapsed_seconds=elapsed,output=out,root_admission=False,automatic_promotions=0));runtime.append(dict(id=ident,request=label,receipt=op,elapsed_seconds=elapsed))
 s.finish();return write_owned(OWN+'registry-loader-validation-v3.json',dict(schema='Theory431RegistryLoaderValidation-v3',status='PASS',loader=pin('apoly/checked_source_service_context_429.py'),loader_dependencies=[pin('apoly/checked_source_service_qualified.py'),pin('apoly/checked_source_service.py')],full_registry_runs=runs,isolated_fixtures=fixtures,actual_IH_runtime_cases=runtime,services=400,historical_corrections=2,public_loader_policy_changed=False,synthetic_fixture_not_root_admission=True,public_configuration_review_after_actual_root_admission_still_required=True,actual_root_admission_performed=False,inputs=list(s.pins.values()),implementation=pin(OWN+Path(__file__).name),automatic_promotions=0))
if __name__=='__main__':print(json.dumps(run(),indent=2))
