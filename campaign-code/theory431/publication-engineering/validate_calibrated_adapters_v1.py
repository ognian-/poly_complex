"""Integration checks of the new adapter with retained public core; no admissions."""
from common_v1 import *
import sys,concurrent.futures
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core

def run():
 s=Store();old=s.read(OWN+'service-inputs-v1/candidate-service-contracts.json');new=s.read(OWN+'service-inputs-v2/candidate-service-contracts.json')
 byid={r['id']:r for r in new['services']};checks=[];cases=[]
 theta='t431-actual-canonical-theta-products-v1';pipeline='t431-DGR-map-period-pipeline-checked-v1';flex='t431-DGR-flex-map-constructor-checked-v1';recorder='t431-integral-joint-seven-rule-recorder-checked-v1'
 def check(name,value):
  need(value,name);checks.append(name)
 oldtheta=next(r for r in old['services']if r['id']==theta)
 try:core.execute(oldtheta,s.checked(oldtheta['positive']));oldrefused=False
 except ValueError as error:oldrefused=str(error)=='Wrong supplied receiver schema'
 check('v1 theta named schema causes actual inherited-core rejection',oldrefused)
 check('fourteen unique candidate services',len(byid)==14)
 check('theta absent schema is separate from named metadata contract',byid[theta]['input_schema']is None and byid[theta]['input_contract_name']=='Theory431CanonicalThetaProductRequest-v1' and byid[theta]['input_schema_field']=='absent')
 spec=s.read(OWN+'service-inputs-v2/service-specifications.json')['services']
 check('both root children use Sage',spec[flex]['environment']==spec[pipeline]['environment']=='sage')
 check('only root pipeline admits REFINE',all(r['allowed_success_statuses']==(['PASS','REFINE']if ident==pipeline else['PASS'])for ident,r in spec.items()))
 def add(name,ident,request,code=0,status='PASS',nested=None):cases.append(dict(name=name,id=ident,request=request,expected_code=code,expected_child_status=status,expected_nested_status=nested))
 for ident in [flex,theta]:
  for kind in ['positive','changed']:add(ident+'-'+kind,ident,s.checked(byid[ident][kind]))
 add('pipeline-positive',pipeline,s.checked(byid[pipeline]['positive']))
 for label in ['budget','branch']:add('pipeline-partial-'+label,pipeline,s.read(D+'trajectory/requests/partial-'+label+'.json'),status='REFINE')
 add('recorder-preserved-nested-refine',recorder,s.checked(byid[recorder]['changed']),nested='REFINE')
 request=s.checked(byid[theta]['positive'])
 add('theta-explicit-null-schema-refused',theta,dict(request,schema=None),2,None)
 add('theta-wrong-receiver-refused',theta,dict(request,receiver='abstract-cyclic9'),2,None)
 add('root-wrong-receiver-refused',flex,dict(s.checked(byid[flex]['positive']),receiver='original-marked-DGR-surface'),2,None)
 def one(case):
  row=byid[case['id']]
  result,code=core.execute(row,case['request']);wrap=result.get('output',{});child=wrap.get('child_output',{})
  need(code==case['expected_code'],'Unexpected code: '+case['name'])
  if code==0:
   need(result['status']=='checked'and wrap['status']=='checked'and wrap['child_status']==case['expected_child_status']and child['status']==case['expected_child_status'],'Status changed: '+case['name'])
   if case['expected_nested_status']:need(child['result']['status']==case['expected_nested_status'],'Nested semantics changed')
   if case['expected_child_status']=='REFINE':need(child.get('preserved_construction')is not None or child.get('partial_construction')is not None or child.get('first_stage')is not None or child.get('construction')is not None,'Missing useful partial construction')
  else:need(result['status']=='guard-rejected'and wrap['status']=='guard-rejected','Guard failure lost')
  out=write_owned(OWN+'adapter-validation-v1/'+case['name']+'.json',dict(case=case,returncode=code,output=result,automatic_promotions=0))
  return dict(name=case['name'],output=out,status='PASS')
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(one,cases))
 s.finish();return write_owned(OWN+'adapter-validation-v1.json',dict(schema='Theory431CalibratedAdapterValidation-v1',status='PASS',checks=checks,runtime_cases=results,public_registry_admission_performed=False,public_configuration_execution_not_yet_done=True,mathematical_revalidation_not_claimed=True,inputs=list(s.pins.values()),implementation=pin(OWN+Path(__file__).name),automatic_promotions=0))
if __name__=='__main__':print(json.dumps(run(),indent=2))
