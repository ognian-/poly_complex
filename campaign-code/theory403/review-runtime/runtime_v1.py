"""Prospective, isolated public-dispatch review; never installs a registry."""
from support_v1 import *
from fractions import Fraction as F

def fixtures():
    base = 'campaign-code/theory403/'
    integer = json.loads((R / (base+'root-cantor/integer-filter-positive-v1.json')).read_bytes())
    geometry = json.loads((R / (base+'geometry/reconstruction-example-input-v1.json')).read_bytes())
    signed = json.loads((R / (base+'root-cantor/signed-cycle-positive-v1.json')).read_bytes())
    cases=[]
    def add(family, name, value, expected='checked', raw=False):
        ref = rawsave('service-inputs/'+family+'-'+name+'.json', value) if raw else save('service-inputs/'+family+'-'+name+'.json', value)
        cases.append(dict(family=family, case=name, input=ref, expected=expected))
    bases=dict(integer=integer, geometry=geometry, signed=signed)
    for family, value in bases.items():
        add(family,'positive',value)
        wrong=copy.deepcopy(value);wrong['extra']=0;add(family,'extra-field',wrong,'guard-rejected')
        wrong=copy.deepcopy(value);wrong['schema']='WrongRequest';add(family,'wrong-schema',wrong,'rejected')
        encoded=core.canonical(value)
        add(family,'duplicate',b'{"schema":"ignored",'+encoded[1:],'rejected',True)
        add(family,'nonfinite',b'{"extra":NaN,'+encoded[1:],'rejected',True)
        add(family,'truncated',encoded[:-1],'rejected',True)
        add(family,'non-dict',b'[]','rejected',True)
        add(family,'deep',b'['*1200+b'0'+b']'*1200,'rejected',True)
        add(family,'oversize',b' '*32769,'rejected',True)
    changed=copy.deepcopy(integer);changed.update(counts=[i+1 for i in range(81)],partition=[list(range(i,81,3))for i in range(3)],history=[0,1,2,1]);add('integer','changed',changed)
    for name,changes in [
        ('boolean-count',dict(counts=[True]*81)),('negative-count',dict(counts=[-1]+[1]*80)),
        ('zero-total',dict(counts=[0]*81)),('large-count',dict(counts=[10**6+1]*81)),
        ('float-count',dict(counts=[1.0]*81)),('short-count',dict(counts=[1]*80)),
        ('overlap',dict(partition=[[0],[0]+list(range(1,81))])),('long-history',dict(history=[0]*9)),
        ('boolean-label',dict(history=[True])),('unknown-label',dict(history=[2])),
        ('zero-probability',dict(counts=[1]+[0]*80,history=[1]))]:
        value=copy.deepcopy(integer);value.update(changes);add('integer',name,value,'guard-rejected')
    changed=copy.deepcopy(geometry);changed['coordinates']=['0']*134;changed['coordinates'][2]='-9/11';changed['coordinates'][117]='0'
    for i in range(4):changed['coordinates'][118+5*i]='7/13'
    add('geometry','changed',changed)
    partial=copy.deepcopy(geometry);partial['coordinates'][22]='1/3';partial['coordinates'][37]='-5';add('geometry','partial',partial,'checked-partial')
    for name,changes in [('wrong-marking',dict(marking='label-only-other-receiver')),('short-vector',dict(coordinates=['0']*133))]:
        value=copy.deepcopy(geometry);value.update(changes);add('geometry',name,value,'guard-rejected')
    for name,index,value in [('full-residual',38,'1'),('transcendental-residual',118,'1'),('boolean-rational',0,True),('float-rational',0,0.5),('zero-denominator',0,'1/0'),('rational-exponent',0,'1e2'),('rational-oversize',0,'1'*161)]:
        wrong=copy.deepcopy(geometry);wrong['coordinates'][index]=value;add('geometry',name,wrong,'guard-rejected')
    changed=copy.deepcopy(signed);changed.update(a='-7/11',b='5/13');add('signed','changed',changed)
    for name,changes in [('wrong-K',dict(output_kind='K-class')),('wrong-marking',dict(marking='unverified-receiver')),('boolean-rational',dict(a=True)),('float-rational',dict(a=0.1)),('zero-denominator',dict(a='1/0')),('oversize-rational',dict(a='1'*161))]:
        wrong=copy.deepcopy(signed);wrong.update(changes);add('signed',name,wrong,'guard-rejected')
    return cases

def contracts(cases):
    inputs={(x['family'],x['case']):x['input']for x in cases}
    common=dict(capability='checked-instance',environment='python',arguments=['--input','{input}'],timeout_seconds=30,native_source_port=False,native_composable=False,automatic_promotions=0,authority='Prospective checked-instance contract; root mathematical adoption and live admission pending.')
    specs=[
      dict(family='integer',id='t403-original-work2-integer-filter',name='Original 81-state Work2 integer conditional filter',implementation=pin('campaign-code/theory403/root-cantor/integer_filter_v1.py'),input_schema='Theory403IntegerFilterRequest-v1',output_schema='Theory403IntegerFilterResponse-v1',max_input_bytes=16384,dependencies=[pin('campaign-code/theory398/root/marked-flux-metric-v1.json')],evidence=[pin('campaign-code/theory403/root-cantor/integer-filter-probe-v1.json')],guards=['Fixed original81-state rational transition P=A/610 only; exact nonnegative integer counts <=1000000, positive total, exhaustive disjoint partition,1..8 labels with positive joint probability.','Integer posterior and next coarse law only; native tape scheduler, recorder, integral cup, physical force and noise/clock remain separate.','Public qualified dispatcher supplies strict duplicate/nonfinite parsing. Direct core CLI is not the documented public trust boundary.'],hostile='zero-probability'),
      dict(family='geometry',id='t403-rho18-marked-class-reconstruction',name='Literal rho18 marked Hodge class reconstruction with partial equations',implementation=pin(D/'geometry_cli_v1.py'),input_schema='Theory403MarkedHodgeInput-v1',output_schema='Theory403MarkedHodgeOutput-v1',max_input_bytes=32768,dependencies=[pin('campaign-code/theory403/geometry/reconstruction_service_v1.py'),pin('campaign-code/theory403/geometry/equation-portfolio-v1.json')],evidence=[pin('campaign-code/theory403/geometry/reconstruction-service-validation-v1.json'),pin('campaign-code/theory403/geometry/reconstruction-service-contract-v1.json')],guards=['Exactly134 bounded rational coordinates in the already certified literal geometric rational marking; label equality does not verify the supplied marking claim or an original Betti/period comparison.','Checks the full marked residual and obtains complete40 rational class coefficients. Projective equation recipes cover24 coordinates; nonzero pending16 indices are checked-partial, not completed equations.','Retain coefficient field Q(c,i,omega), compatible complex embedding and sidecar projective ambient; no integral generation, arbitrary period recognition, general Hodge proof or native composition.'],hostile='full-residual'),
      dict(family='signed',id='t403-octic-signed-cycle-alternatives',name='Calibrated unprojected octic signed projective cycle alternatives',implementation=pin('campaign-code/theory403/root-cantor/signed_cycle_constructor_v1.py'),input_schema='Theory403SignedCycleRequest-v1',output_schema='Theory403SignedCycleResponse-v1',max_input_bytes=4096,dependencies=[pin('campaign-code/theory403/integral-history/signed-fold-compact-v1.json')],evidence=[pin('campaign-code/theory403/root-cantor/signed-cycle-probe-v1.json'),pin('campaign-code/theory403/review-integral/signed-constructor-addendum-v1.json')],guards=['Already calibrated exact rational coordinates in the literal Theory294 unprojected H2/Wplus sector; marking label verifies no arbitrary geometric comparison.','Returns signed rational projective-cycle ideals with [Wplus]+[Wminus]=4h^2, both full-sector residuals zero. Cycle equality does not imply K-class equality or effectiveness.','Changed receiver saturation, generic multiplicity, composition corrections and descent remain external obligations; no native composition.'],hostile='wrong-K')]
    rows=[]
    for spec in specs:
        family=spec.pop('family');hostile=spec.pop('hostile');row=dict(common,**spec)
        row.update(positive_example=inputs[family,'positive'],changed_example=inputs[family,'changed'],hostile_example=inputs[family,hostile],command='python3 -B apoly/checked_source_service_qualified.py execute '+row['id']+' --input PATH.json')
        if family=='geometry':row['partial_example']=inputs[family,'partial']
        rows.append(row)
    return rows

def independent(family, value, output):
    if family=='integer':
        L=[[F(x)for x in row]for row in json.loads((R/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_bytes())['boundary_capacitance']]
        h=1/(2*max(L[i][i]for i in range(81)));P=[[F(i==j)-h*L[i][j]for j in range(81)]for i in range(81)]
        posterior=[F(x,sum(value['counts']))for x in value['counts']];probability=F(1)
        for step,label in enumerate(value['history']):
            if step:posterior=[sum(p*x for p,x in zip(row,posterior))for row in P]
            posterior=[x if i in value['partition'][label]else F(0)for i,x in enumerate(posterior)]
            mass=sum(posterior);probability*=mass;posterior=[x/mass for x in posterior]
        nextv=[sum(p*x for p,x in zip(row,posterior))for row in P]
        need(output['posterior']==list(map(str,posterior)) and output['history_probability']==str(probability),'Independent Fraction posterior/probability')
        need(output['next_coarse_law']==[str(sum(nextv[i]for i in g))for g in value['partition']],'Independent next law')
        need(output['integer_transition_denominator']==610,'Actual transition denominator')
    elif family=='geometry':
        v=list(map(F,value['coordinates']));coeff=list(map(F,output['complete40_basis_coefficients']));a,b=coeff[38:];S=[[0,-1,0,0],[1,-1,0,0],[0,0,0,-1],[0,0,1,-1]]
        reconstructed=coeff[:38]+[F(0)]*80+[a*(i==j)+b*S[i][j]for i in range(4)for j in range(4)]
        need(v==reconstructed,'Independent134-coordinate reconstruction')
        raw=list(map(F,output['raw_projective_cycle_coefficients']));q=a+b
        expected=coeff[:];expected[0]-=8*q;expected[1]-=3*q
        for i in (0,1):expected[2+2*i]-=3*q;expected[3+2*i]-=4*q
        need(raw==expected,'Independent cycle coordinate conversion')
        need(output['pending_anti_divisor_product_indices']==[i for i in range(22,38)if raw[i]],'Exact pending equation indices')
        need(output['supplied_marking_claim_verified_by_code']is False,'False geometric recognition')
    else:
        a,b=F(value['a']),F(value['b']);data=json.loads((R/'campaign-code/theory403/integral-history/signed-fold-compact-v1.json').read_bytes())['signed_octic']
        H=[data['actual_F0'],'x0','x1'];plus=[data['q1'],data['q2'],data['Wplus']];minus=[data['q1'],data['q2'],data['Wminus']]
        coords={json.dumps(H):(F(1),F(0)),json.dumps(plus):(F(2),F(1)),json.dumps(minus):(F(2),F(-1))}
        target=[a+2*b,b]
        for key in ('primary','alternate'):
            actual=[sum(F(t['coefficient'])*coords[json.dumps(t['projective_ideal'])][j]for t in output[key])for j in range(2)]
            need(actual==target,'Independent full-sector signed cycle equality')
        need(output['target_full_sector_coordinates']==list(map(str,target)),'Target full-sector equality')

def main():
    cases=fixtures();rows=contracts(cases);proposal=save('candidate-service-contract-proposals-v1.json',dict(schema='Theory403CandidateServiceContractProposals-v1',services=rows,root_adjudicated=False,root_admission_pending=True,mathematics_changed=False,automatic_promotions=0))
    configuration=json.loads((R/CFG).read_bytes());old=json.loads(core.read_pin(configuration['checked_source_services']['manifest']))
    need(len(old['services'])==213,'Opening service count');registry=copy.deepcopy(old);registry.update(services=old['services']+rows,runtime_review_only=True,root_adjudicated=False,root_admission_pending=True)
    registry_ref=save('proposed-service-registry-v1.json',registry)
    admission=dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',automatic_promotions=0,test_fixture_only=True,authority='Required schema literals exercise isolated public dispatcher. No live admission or mathematical root decision.',decisions=[dict(id=r['id'],record_sha256=sha256(core.canonical(r)).hexdigest())for r in registry['services']])
    admission_ref=save('fixture-admission-v1.json',admission)
    fixture=copy.deepcopy(configuration);fixture['checked_source_services'].update(manifest=registry_ref,admission=admission_ref,services=216)
    fixture['runtime_test_fixture_only']=True;config_ref=save('fixture-search-config-v1.json',fixture)
    save('frozen-runtime-suite-v1.json',dict(schema='Theory403RuntimeSuite-v1',cases=cases,contracts=proposal,configuration=config_ref,frozen_current=pin(CFG),frozen_manual=pin(MANUAL),automatic_promotions=0,before_execution=True))
    results=[];byfamily=dict(zip(('integer','geometry','signed'),rows))
    for case in cases:
        row=byfamily[case['family']];rec=runcli([sys.executable,'-B','apoly/checked_source_service_qualified.py','--config',config_ref['path'],'execute',row['id'],'--input',case['input']['path']])
        expected=case['expected'];code=0 if expected in ('checked','checked-partial')else 2
        out=rec['stdout'];actual=out.get('status')if type(out)is dict else json.loads(rec['stderr']).get('status')
        need(rec['exit_code']==code and actual==expected,case['family']+'/'+case['case']+': '+str(rec))
        if code==0:independent(case['family'],json.loads(core.read_pin(case['input'])),out['output'])
        if expected=='guard-rejected':need(out['output']['status']=='GUARD_REJECTED','Recognized rejected child status')
        ref=save('outputs/'+case['family']+'-'+case['case']+'.json',rec);results.append(dict(case,receipt=ref,passed=True,actual=actual,expected_exit_code=code,independently_reconstructed=code==0))
        print('PASS',case['family'],case['case'],actual,flush=True)
    # Wrapper itself is a public input-file boundary: test its raw JSON rejection.
    direct=[]
    for case in cases:
        if case['family']!='geometry' or case['case']not in ('positive','changed','partial','duplicate','nonfinite','oversize','full-residual'):continue
        rec=runcli([sys.executable,'-B',str((D/'geometry_cli_v1.py').relative_to(R)),'--input',case['input']['path']]);expected=0 if case['expected']in ('checked','checked-partial')else 2
        need(rec['exit_code']==expected,'Direct geometry wrapper exit');need(expected==0 or rec['stdout']['status']=='GUARD_REJECTED','Direct geometry wrapper guard')
        direct.append(dict(case=case['case'],receipt=save('outputs/direct-geometry-'+case['case']+'.json',rec),passed=True))
    rr=save('runtime-results-v1.json',dict(schema='Theory403RuntimeResults-v1',status='PASS',automatic_promotions=0,cases=results,direct_geometry_wrapper=direct,case_count=len(results),independent_positive_reconstructions=sum(x['independently_reconstructed']for x in results),inherited_prefix_unchanged=registry['services'][:213]==old['services']))
    save('review-v1.json',dict(schema='Theory403CandidateRuntimeAdmissionReview-v1',status='PASS',automatic_promotions=0,frozen_configuration=pin(CFG),frozen_manual=pin(MANUAL),reviewed_contracts=proposal,proposed_service_registry=registry_ref,inherited_service_count=213,new_services=3,proposed_service_count=216,total_services=216,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0,root_adoption_required=True,runtime_results=rr,test_fixture_authority=admission['authority'],mathematical_admission_boundary='Runtime checks and independent finite arithmetic only. Root separately adjudicates geometric marking and mathematical proofs.',parser_scope='Qualified dispatcher rejects duplicate keys/nonfinite numbers before all three cores. Geometry wrapper independently enforces the same strict boundary.',partial_scope='Pending16 geometry projective-ideal outputs retain checked class arithmetic and dispatch as checked-partial.'))

if __name__=='__main__':main()
