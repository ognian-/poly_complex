from common_v1 import *
import copy, subprocess, sys, time
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as dispatcher
from published_candidates_v1 import safe_execute
start=time.monotonic(); rows=[]; contracts=[]
lock=read(D/'dependency-lock-v1.json')['services']
for service in ['c49-cycle','octic-period','cubic-inverse']:
    request=read(D/f'requests/{service}-valid-v1.json')
    cases=[('valid', request, True)]
    x=copy.deepcopy(request);x['service']='wrong-service';cases.append(('wrong-service',x,False))
    x=copy.deepcopy(request);x['parameters']['receiver']='unmarked-original';cases.append(('wrong-receiver',x,False))
    x=copy.deepcopy(request);x['parameters']['extra']=1;cases.append(('extra-inner',x,False))
    x=copy.deepcopy(request);x['extra']=1;cases.append(('extra-outer',x,False))
    x=copy.deepcopy(request)
    if service=='c49-cycle':x['parameters']['left'][0][1]=True
    elif service=='octic-period':x['parameters']['k']=True
    else:x['parameters']['coefficient_basis'][0][0]=True
    cases.append(('boolean-integer',x,False))
    x=copy.deepcopy(request)
    if service=='c49-cycle':x['parameters']['deck']=[1,3,0]
    elif service=='octic-period':x['parameters']['rho']='02/7'
    else:x['parameters']['coefficient_basis'][0][0]='02/7'
    cases.append(('noncanonical',x,False))
    x=copy.deepcopy(request)
    if service=='c49-cycle':x['parameters']['left']=[[0,1],[0,2]]
    elif service=='octic-period':x['parameters']['rho']='0'
    else:x['parameters']['coefficient_basis']=[['0']*21 for _ in range(4)]
    cases.append(('mathematical-domain',x,False))
    for name,x,positive in cases:
        path=D/f'requests/{service}-{name}-v1.json';put(path,x)
        result=safe_execute(service,path)
        put(D/f'responses/{service}-{name}-v1.json',result)
        assert (result['status']=='CHECKED-INSTANCE')==positive,(service,name,result)
        rows.append(dict(service=service,case=name,expected_checked=positive,status=result['status'],request=pin(path),response=pin(D/f'responses/{service}-{name}-v1.json')))
    for name,raw in [('duplicate',json.dumps(request).replace('"schema":', '"schema":"duplicate","schema":',1)),('nonfinite',json.dumps(request).replace('"parameters":','"poison":NaN,"parameters":',1))]:
        path=D/f'requests/{service}-{name}-v1.json';path.write_text(raw)
        result=safe_execute(service,path);assert result['status']=='guard-rejected'
        put(D/f'responses/{service}-{name}-v1.json',result)
        rows.append(dict(service=service,case=name,expected_checked=False,status=result['status'],request=pin(path),response=pin(D/f'responses/{service}-{name}-v1.json')))
    contracts.append(dict(id='t424-'+service+'-checked-v1',name='Theory424 '+service,family=service,capability='checked-instance',environment='python',implementation=pin(D/'published_candidates_v1.py'),arguments=[service,'{input}'],input_schema='Theory424CheckedServiceRequest-v1',output_schema='Theory424PublishedCandidateResponse-v1',max_input_bytes=100000,timeout_seconds=120,dependencies=[pin(D/'dependency-lock-v1.json')]+lock[service]['dependencies'],evidence=[],positive=pin(D/f'requests/{service}-valid-v1.json'),changed=pin(D/f'requests/{service}-valid-v1.json'),guards=['Exact declared receiver, coefficient, branch, orientation and bounded-input guards.','Local dependency bytes verified before and after; external packages and unobserved A-B-A mutations are not atomically captured.','Separately callable checked instance only; no native Source port or automatic admission.'],native_composable=False,native_source_port=False,automatic_promotions=0,root_adjudicated=False))
# Actual public execution core freezes input into its temporary directory. No fabricated root admission.
public=[]
for contract in contracts:
    service=contract['family']
    for case in ['valid','wrong-service']:
        request=read(D/f'requests/{service}-{case}-v1.json')
        result,code=dispatcher.execute(contract,request)
        expected='checked' if case=='valid' else 'guard-rejected'
        assert result['status']==expected,(service,case,result)
        put(D/f'responses/public-{service}-{case}-v1.json',result)
        public.append(dict(service=service,case=case,status=result['status'],exit_code=code,response=pin(D/f'responses/public-{service}-{case}-v1.json')))
# Independent arithmetic checks of new outputs.
x=read(D/'responses/c49-cycle-valid-v1.json');data=read('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json');p=x['canonical_parameters'];expected=sum(a*b*data['basis_intersection'][i][j] for i,a in p['left'] for j,b in p['right']);assert x['result']['integral_intersection']==expected
assert read(D/'responses/cubic-inverse-valid-v1.json')['result']['parameters']==read(D/'request-origins-v1.json')['cubic_parameters']
x=read(D/'responses/octic-period-valid-v1.json')['result'];from fractions import Fraction
assert Fraction(x['branch_lower'])>0 and Fraction(x['detail_energy_box'][0])>0 and x['full_x_and_H_cycle_closed'] is True
put('service-tests-v1.json',dict(schema='Theory424ServiceTests-v1',rows=rows,count=len(rows),checked=sum(r['expected_checked']for r in rows),all_expected=True,independent_arithmetic=True,seconds=time.monotonic()-start,automatic_promotions=0))
put('public-envelope-tests-v1.json',dict(schema='Theory424PublicExecutionCoreTests-v1',rows=public,count=len(public),all_expected=True,actual_dispatcher=pin('apoly/checked_source_service.py'),temporary_caller_input_tested=True,public_root_admission_not_performed=True,public_frontend_config_not_yet_tested=True,whole_repository_view_created=False,automatic_promotions=0))
for r in contracts:r['evidence']=[pin(D/'service-tests-v1.json'),pin(D/'public-envelope-tests-v1.json')]
put('candidate-service-contract-proposals-v1.json',dict(schema='Theory424CandidateServiceContracts-v1',services=contracts,automatic_promotions=0,root_adjudicated=False,native_ports=0))
print(json.dumps(dict(direct=len(rows),public=len(public),all_expected=True,seconds=time.monotonic()-start)))
