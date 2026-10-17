"""Retain v1 integration evidence and inspect the recorder's actual nested status path."""
from common_v1 import *
from historical_qualifications_v1 import validate_historical_qualifications
from campaign_config_v1 import BASELINE_CONFIGURATION
import sys
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core

def run():
 s=Store();new=s.read(OWN+'service-inputs-v2/candidate-service-contracts.json');byid={r['id']:r for r in new['services']};results=[]
 for p in sorted((ROOT/OWN/'adapter-validation-v1').glob('*.json')):
  if p.name=='recorder-nesting-diagnostic.json':continue
  refpin=pin(str(p.relative_to(ROOT)));x=s.checked(refpin);case=x['case'];o=x['output'];need(x['returncode']==case['expected_code'],'Prior returncode')
  if x['returncode']==0:need(o['status']=='checked'and o['output']['child_status']==case['expected_child_status'],'Prior status')
  else:need(o['status']=='guard-rejected','Prior rejection')
  results.append(dict(name=case['name'],exact_prior_receipt=refpin,status='PASS'))
 need(len(results)==10,'Ten completed v1 runtime cases retained')
 row=byid['t431-integral-joint-seven-rule-recorder-checked-v1']
 for label,status in [('refine-empty','REFINE'),('reject-dependent','REJECT')]:
  reqpin=pin(D+'integral-history/requests/recorder-'+label+'.json');request=s.checked(reqpin);out,code=core.execute(row,request);wrap=out['output'];child=wrap['child_output']
  need(code==0 and out['status']=='checked'and wrap['status']=='checked'and child['status']=='PASS'and child['result']['status']=='PASS','Recorder checks completed')
  need(child['result']['original_result']['status']==status,'Nested original machine status lost')
  result=write_owned(OWN+'adapter-validation-v2/recorder-'+label+'.json',dict(request=reqpin,returncode=code,output=out,status_path='/output/child_output/result/original_result/status',expected_nested_status=status,automatic_promotions=0));results.append(dict(name='recorder-preserved-'+status,output=result,status='PASS'))
 old=s.read(OWN+'service-inputs-v1/candidate-service-contracts.json');oldtheta=next(r for r in old['services']if'theta'in r['id'])
 try:core.execute(oldtheta,s.checked(oldtheta['positive']));oldfailed=False
 except ValueError as error:oldfailed=str(error)=='Wrong supplied receiver schema'
 need(oldfailed,'v1 actual core mismatch still identified')
 theta=byid['t431-actual-canonical-theta-products-v1'];need(theta['input_schema']is None and theta['input_schema_field']=='absent'and theta['input_contract_name']=='Theory431CanonicalThetaProductRequest-v1','Theta declaration')
 spec=s.read(OWN+'service-inputs-v2/service-specifications.json')['services'];need(len(spec)==14,'Service count')
 rootids=['t431-DGR-flex-map-constructor-checked-v1','t431-DGR-map-period-pipeline-checked-v1'];need(all(spec[r]['environment']=='sage'for r in rootids),'Root Sage')
 need(all(v['allowed_success_statuses']==(['PASS','REFINE']if k==rootids[1]else['PASS'])for k,v in spec.items()),'Exact status allowlist')
 baseline=s.read(BASELINE_CONFIGURATION);oldreg=s.checked(baseline['checked_source_services']['manifest']);historical=s.read(OWN+'historical-service-qualification-template-v1.json')
 history=validate_historical_qualifications(s,historical,oldreg['services']+new['services'],False);need(history['inherited_historical_corrections']==2,'Two historical corrections')
 template=s.read(OWN+'publication-admission-template-v2.json');groups=template['work_groups'];need([r['number']for r in groups]==list(range(43195,43199))and sum(len(r['record_ids'])for r in groups)==39,'Calibrated work groups')
 s.finish();return write_owned(OWN+'adapter-validation-v2.json',dict(schema='Theory431CalibratedAdapterValidation-v2',status='PASS',cases=results,runtime_cases=12,retained_v1_success_cases=10,actual_new_cases=2,metadata_checks=['theta absent field versus metadata name','root Sage','only pipeline REFINE','14 services','39 records in Work43195-43198','exact two inherited historical corrections'],historical_corrections=history,retained_failure=dict(log=pin(OWN+'adapter-validation-run-v1.log'),cause='Validation expected recorder status at result.status; faithful seven-rule recorder retains it at result.original_result.status.',service_mutation_required=False),public_registry_admission_performed=False,actual_configuration_review_pending=True,inputs=list(s.pins.values()),implementation=pin(OWN+Path(__file__).name),automatic_promotions=0))
if __name__=='__main__':print(json.dumps(run(),indent=2))
