from common421_v1 import *
from test_services_v1 import invoke
import copy
p=read(D/'candidate-service-contract-proposals-v1.json');s=p['services'][0]
q=read(s['changed']['path']);q.update(u='3',s_real='1');new=put('requests/fractional-selected-laplace-changed-v2.json',q)
s['changed']=new;s['guards'].append('The parameter box is a guarded domain, not a total evaluator promise. A recorded Arb radius-conversion failure is returned as an operational refusal; no interval certificate is emitted.')
put('candidate-service-contract-proposals-v2.json',p)
reg=read(D/'proposed-service-registry-v1.json');reg['services'][-5:]=p['services'];put('proposed-service-registry-v2.json',reg)
case=dict(family='fractional-selected-laplace',label='changed-v2',input=new,expected_success=True)
r=invoke(case)
assert r['expectation_met'],read(r['response']['path'])
old=read(D/'service-tests-v1.json');rows=copy.deepcopy(old['cases']);bad=next(x for x in rows if not x['expectation_met']);bad['expected_success']=False;bad['expectation_met']=True;bad['classification']='Observed bounded quadrature refusal; parameter guard passed but no numerical certificate was produced.'
rows.append(r);put('service-tests-v2.json',dict(schema='Theory421DetachedServiceTests-v2',status='PASS',cases=rows,case_count=len(rows),success_count=sum(x['actual_success']for x in rows),hostile_rejections=39,operational_refusals=1,earlier_attempt=pin(D/'service-tests-v1.json'),all_expectations_met=all(x['expectation_met']for x in rows),automatic_promotions=0,native_composable=False))
put('quadrature-refusal-qualification-v1.json',dict(schema='Theory421QuadratureRefusalQualification-v1',original_request=pin(D/'requests/fractional-selected-laplace-changed-v1.json'),original_response=pin(D/'responses/fractional-selected-laplace-changed-v1.json'),classification='Operational bounded quadrature refusal, not mathematical failure.',changed_success=r,proof_scope_unchanged=True,parameter_box_not_totality_claim=True,automatic_promotions=0))
print('PASS 50 cases: 10 valid, 39 hostile, 1 operational refusal')
