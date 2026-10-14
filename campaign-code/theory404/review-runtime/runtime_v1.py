"""Four isolated candidate contracts; strict dispatcher and independent arithmetic."""
from support_v1 import *
from fractions import Fraction as F

def fixtures():
    bases={
      'geometry':json.loads((R/'campaign-code/theory404/geometry/reconstruction-positive-v1.json').read_bytes()),
      'af':json.loads((R/'campaign-code/theory404/analytic/af-positive-input-v1.json').read_bytes()),
      'machine':dict(schema='SharedSignedRationalInput-v1',x=[1,0,2],y=[0,1,3]),
      'period':json.loads((R/'campaign-code/theory404/root/marking/period-positive-input-v1.json').read_bytes())}
    cases=[]
    def add(f,n,v,e='checked',raw=False):
      ref=rawsave('service-inputs/'+f+'-'+n+'.json',v)if raw else save('service-inputs/'+f+'-'+n+'.json',v)
      cases.append(dict(family=f,case=n,input=ref,expected=e))
    for f,v in bases.items():
      add(f,'positive',v)
      for n,key,z in [('extra-field','extra',0),('wrong-schema','schema','WrongRequest')]:
        w=copy.deepcopy(v);w[key]=z;add(f,n,w,'rejected'if n=='wrong-schema'else'guard-rejected')
      b=core.canonical(v)
      for n,z in [('duplicate',b'{"schema":"ignored",'+b[1:]),('nonfinite',b'{"extra":NaN,'+b[1:]),('truncated',b[:-1]),('non-dict',b'[]'),('deep',b'['*1200+b'0'+b']'*1200),('oversize',b' '*32769)]:add(f,n,z,'rejected',True)
    g=copy.deepcopy(bases['geometry']);g['coordinates']=['0']*134;g['coordinates'][0]='-7/19';g['coordinates'][23]='11/23';g['coordinates'][37]='-2/7'
    for i in range(4):g['coordinates'][118+5*i]='3/5'
    add('geometry','changed',g)
    inv=copy.deepcopy(g);inv['marking']=inv['marking'].replace('positive','inverse');add('geometry','inverse',inv)
    for n,k,z in [('hostile',38,'1'),('matrix-residual',118,'2'),('bool',0,True),('float',0,0.5),('denominator',0,'1/0')]:
      w=copy.deepcopy(bases['geometry']);w['coordinates'][k]=z;add('geometry',n,w,'guard-rejected')
    w=copy.deepcopy(g);w['marking']='rho18-S-times-Eplus-Eomega-Ctransport-rational-v1';add('geometry','wrong-receiver',w,'guard-rejected')
    w=copy.deepcopy(bases['af']);w.update(depth=4,rates=['1/3','2','17','32'],s='7/11');add('af','changed',w)
    for n,changes in [('hostile',dict(rates=['0']*bases['af']['depth'])),('wrong-receiver',dict(receiver='scalar-cylinder-only')),('bool',dict(depth=True)),('float',dict(s=0.5)),('denominator',dict(s='1/0')),('decreasing',dict(depth=2,rates=['2','1']))]:
      w=copy.deepcopy(bases['af']);w.update(changes);add('af',n,w,'guard-rejected')
    add('machine','changed',dict(schema='SharedSignedRationalInput-v1',x=[0,2,3],y=[3,1,2]))
    for n,x in [('hostile',[1,0,0]),('bool',[True,0,1]),('float',[1.0,0,1]),('bound',[4,0,1]),('short',[1,2])]:
      w=copy.deepcopy(bases['machine']);w['x']=x;add('machine',n,w,'guard-rejected')
    w=copy.deepcopy(bases['machine']);w['receiver']='original-seven-rule';add('machine','wrong-receiver',w,'guard-rejected')
    p=copy.deepcopy(bases['period']);p['coefficients']=[2,-3,0,1]+[0]*12;add('period','changed',p)
    w=copy.deepcopy(p);w['coefficients']=[0]*16;add('period','zero',w)
    for n,changes in [('hostile',dict(coefficients=[1000001]+[0]*15)),('wrong-receiver',dict(receiver='geometric-rational-marking')),('bool',dict(coefficients=[True]+[0]*15)),('float',dict(coefficients=[0.5]+[0]*15)),('short',dict(coefficients=[0]*15))]:
      w=copy.deepcopy(p);w.update(changes);add('period',n,w,'guard-rejected')
    return cases

def contracts(cases):
    inputs={(c['family'],c['case']):c['input']for c in cases}
    common=dict(capability='checked-instance',environment='python',arguments=['--input','{input}'],timeout_seconds=30,native_source_port=False,native_composable=False,automatic_promotions=0,authority='Prospective checked-instance contract; root mathematical adoption and live admission pending.')
    specs=[
      dict(family='geometry',id='t404-k3-full40-signed-projective-ideal-constructor',name='Full forty-direction K3 signed projective ideals in a declared geometric marking',implementation=pin(D/'geometry_cli_v1.py'),input_schema='Theory404MarkedHodgeInput-v1',output_schema='Theory404MarkedHodgeOutput-v1',max_input_bytes=32768,dependencies=[pin(p)for p in ['campaign-code/theory404/review-geometry/reconstruction_service_v3.py','campaign-code/theory404/geometry/reconstruction_service_v2.py','campaign-code/theory404/geometry/equation-portfolio-v2.json','campaign-code/theory403/geometry/reconstruction_service_v1.py','campaign-code/theory403/geometry/equation-portfolio-v1.json']],evidence=[pin('campaign-code/theory404/geometry/geometry-derivations-v1.md'),pin('campaign-code/theory404/review-geometry/independent-geometry-reviewed-service-output-v1.json')],guards=['Exactly134 bounded rational coordinates in the named positive or inverse Poincare geometric marking on the fixed a=2 receiver. A supplied label is a precondition; original Pham/Betti recognition is not computed.','Full40 rational Hodge class criterion and signed projective ideal output; conic coefficients retain their own field and branch. Graph c is explicitly cube_root_3 with cube_root_3^3=3.','No coercion from the old unspecified sign marking, integral generation, general Hodge theorem, or native composition.']),
      dict(family='af',id='t404-actual-af-resolvent',name='Exact resolvent of actual full noncommutative AF stages',implementation=pin('campaign-code/theory404/analytic/af_resolvent_v1.py'),input_schema='Theory404AFResolventRequest-v1',output_schema='Theory404AFResolventResponse-v1',max_input_bytes=4096,dependencies=[pin('campaign-code/theory403/root-cantor/af-intertwining-v1.json')],evidence=[pin('campaign-code/theory404/analytic/exhausting-af-output-v1.json'),pin('campaign-code/theory404/analytic/primary-proofs-v1.md')],guards=['Depth1..4 of the actual full simple AF stages, positive nondecreasing rational rates and positive s; exact rational finite conditional expectation weights and Hilbert trace.','This receiver differs from the scalar cylinder model. Declared rates do not identify the original Gamma/Pearson-Bellissard clock or equivariant action.','Finite computation does not establish new infinite-domain hypotheses, normalized algebra trace equals one and is distinct from Hilbert trace; no native composition.']),
      dict(family='machine',id='t404-shared-signed-rational-machine',name='Single-head shared signed rational arithmetic DAG',implementation=pin('campaign-code/theory404/integral-history/shared_machine_v1.py'),input_schema='SharedSignedRationalInput-v1',output_schema='SharedSignedRationalResult-v1',max_input_bytes=4096,dependencies=[pin('campaign-code/theory403/integral-history/finite_machine_arithmetic_v1.py')],evidence=[pin('campaign-code/theory404/integral-history/shared-machine-v1.json'),pin('campaign-code/theory404/integral-history/derivations-v1.md')],guards=['Fixed x*y+x DAG only, each rational encoded by three literal integers0..3 with positive denominator; actual one-head transitions retain shared input tracks.','FiniteMachine source language, not the original seven-rule recorder. No arbitrary program, EML analytic realization, physical clock or native tape scheduler is supplied.','Unary cost, no polynomial binary-time bound, no gcd normalization, no native composition.']),
      dict(family='period',id='t404-original-pham-period',name='Certified original marked Pham period and correspondence push',implementation=pin('campaign-code/theory404/root/marking/period_service_v1.py'),input_schema='Theory404OriginalPhamPeriodRequest-v1',output_schema='Theory404OriginalPhamPeriodResponse-v1',max_input_bytes=16384,dependencies=[pin('campaign-code/theory404/root/marking/period-rectangle-data-v1.json')],evidence=[pin('campaign-code/theory404/root/marking/derivations-v1.md'),pin('campaign-code/theory404/root/marking/actual-original-pham-period-comparison-v1.json')],guards=['Exactly16 integers of absolute value at most1000000 in the original Theory396 ordered integral complement with positive Pham convention.','Certified numerical rectangle combined by exact rational arithmetic; a nonzero period excludes a divisor Hodge class, while zero-containing enclosures remain unresolved.','Correspondence push period uses the established identity, not independent target quadrature. No rational4x16 Betti matrix, integral saturation, full Hodge kernel, or native composition.'])]
    rows=[]
    for spec in specs:
      family=spec.pop('family');row=dict(common,**spec)
      row.update({k+'_example':inputs[family,k]for k in ['positive','changed','hostile']});row['command']='python3 -B apoly/checked_source_service_qualified.py execute '+row['id']+' --input PATH.json';rows.append(row)
    return rows

def independent(family,q,o):
    if family=='af':
      st=json.loads((R/'campaign-code/theory403/root-cantor/af-intertwining-v1.json').read_bytes())['stages'][:q['depth']]
      dims=[1]+[s['cylinders']*s['matrix_size']**2 for s in st];rates=list(map(F,q['rates']));a=[F(1)]+[1/(1+F(q['s'])*r)for r in rates]
      weights=[a[i]-(a[i+1]if i+1<len(a)else 0)for i in range(len(a))]
      need(list(map(F,o['conditional_expectation_weights']))==weights and sum(weights)==1 and min(weights)>=0,'AF convex weights')
      need(F(o['exact_Hilbert_resolvent_trace'])==sum(weights[i]*dims[i]for i in range(len(dims))),'AF independently telescoped trace')
    elif family=='machine':
      x,y=(F(v[0]-v[1],v[2])for v in [q['x'],q['y']]);need(F(o['value'])==x*y+x,'Independent signed rational polynomial')
      e=o['execution'];need(e['input_preserved']and e['host_tape_mutations_after_initialization']==0,'Immutable shared inputs')
    elif family=='period':
      d=json.loads((R/'campaign-code/theory404/root/marking/period-rectangle-data-v1.json').read_bytes());v=q['coefficients']
      for component in ['real','imag']:
        intervals=[tuple(sorted([n*F(x)for x in row[component]]))for n,row in zip(v,d['period_rectangles'])];want=[sum(z[k]for z in intervals)for k in range(2)]
        need(list(map(F,o['period'][component]))==want,'Independent endpoint-sum rectangle')
      need(o['original_twenty_integer_pham_coefficients']==[sum(v[i]*d['Pham_basis'][i][j]for i in range(16))for j in range(20)],'Original integer basis')
      need(o['rational_betti_correspondence_matrix']is False and o['integral_saturation']is False,'Original marking boundary')
    else:
      v=list(map(F,q['coordinates']));cs=list(map(F,o['complete40_basis_coefficients']));a,b=cs[38:];S=[[0,-1,0,0],[1,-1,0,0],[0,0,0,-1],[0,0,1,-1]]
      need(v==cs[:38]+[F(0)]*80+[a*(i==j)+b*S[i][j]for i in range(4)for j in range(4)],'Independent134-class reconstruction')
      signed={r['cycle_id']:F(r['coefficient'])for r in o['signed_ideal_cycles']};expected={};sgn=-1 if 'inverse' in q['marking']else 1
      raw=cs[:];raw[0]-=8*(a+b);raw[1]-=3*(a+b)
      for i in (0,1):raw[2+2*i]-=3*(a+b);raw[3+2*i]-=4*(a+b)
      def add(k,c):expected[k]=expected.get(k,F(0))+c
      for i,c in enumerate(raw):
        if 22<=i<38:
          c*=sgn;k=(i-22)//2;j=(i-22)%2+1;add(f'R{k}_times_F{j}',c);add(f'D0_times_F{j}',-c);add(f'D1_times_F{j}',-c)
        else:add('pointS_times_A'if i==0 else'S_times_pointA'if i==1 else'W0'if i==38 else'sigma_W0'if i==39 else f'D{(i-2)//2}_times_F{(i-2)%2+1}',c)
      need(signed=={k:v for k,v in expected.items()if v},'Independent signed cycle coordinates')
      need(o['projective_ideal_output_complete']is True and o['supplied_marking_claim_verified_by_code']is False,'Geometric runtime authority')
      for r in o['signed_ideal_cycles']:
        if r['cycle_id']in ['W0','sigma_W0']:need('cube_root_3^3=3'in r['coefficient_field']['defining_relations'],'Bound graph coefficient')

def main():
    cases=fixtures();rows=contracts(cases);proposal=save('candidate-service-contract-proposals-v1.json',dict(schema='Theory404CandidateServiceContractProposals-v1',services=rows,root_adjudicated=False,root_admission_pending=True,mathematics_changed=False,automatic_promotions=0))
    cfg=json.loads((R/CFG).read_bytes());old=json.loads(core.read_pin(cfg['checked_source_services']['manifest']));need(len(old['services'])==216,'Opening count')
    registry=copy.deepcopy(old);registry.update(services=old['services']+rows,runtime_review_only=True,root_adjudicated=False,root_admission_pending=True);registry_ref=save('proposed-service-registry-v1.json',registry)
    admission=dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',automatic_promotions=0,test_fixture_only=True,authority='Required schema literals exercise isolated public dispatcher. No live admission or mathematical root decision.',decisions=[dict(id=r['id'],record_sha256=sha256(core.canonical(r)).hexdigest())for r in registry['services']]);admission_ref=save('fixture-admission-v1.json',admission)
    fixture=copy.deepcopy(cfg);fixture['checked_source_services'].update(manifest=registry_ref,admission=admission_ref,services=220);fixture['runtime_test_fixture_only']=True;config_ref=save('fixture-search-config-v1.json',fixture)
    save('frozen-runtime-suite-v1.json',dict(schema='Theory404RuntimeSuite-v1',cases=cases,contracts=proposal,configuration=config_ref,frozen_current=pin(CFG),frozen_manual=pin(MANUAL),automatic_promotions=0,before_execution=True))
    results=[];byfamily=dict(zip(['geometry','af','machine','period'],rows))
    for c in cases:
      row=byfamily[c['family']];r=runcli([sys.executable,'-B','apoly/checked_source_service_qualified.py','--config',config_ref['path'],'execute',row['id'],'--input',c['input']['path']]);code=0 if c['expected']=='checked'else 2
      o=r['stdout'];actual=o.get('status')if type(o)is dict else json.loads(r['stderr']).get('status');need(r['exit_code']==code and actual==c['expected'],str(c)+str(r))
      if not code:independent(c['family'],json.loads(core.read_pin(c['input'])),o['output'])
      results.append(dict(c,receipt=save('outputs/'+c['family']+'-'+c['case']+'.json',r),passed=True,actual=actual,expected_exit_code=code,independently_reconstructed=code==0));print('PASS',c['family'],c['case'],flush=True)
    rr=save('runtime-results-v1.json',dict(schema='Theory404RuntimeResults-v1',status='PASS',automatic_promotions=0,cases=results,case_count=len(results),independent_positive_reconstructions=sum(x['independently_reconstructed']for x in results),inherited_prefix_unchanged=registry['services'][:216]==old['services']))
    save('review-v1.json',dict(schema='Theory404CandidateRuntimeAdmissionReview-v1',status='PASS',automatic_promotions=0,frozen_configuration=pin(CFG),frozen_manual=pin(MANUAL),reviewed_contracts=proposal,proposed_service_registry=registry_ref,inherited_service_count=216,new_services=4,proposed_service_count=220,total_services=220,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0,root_adoption_required=True,runtime_results=rr,test_fixture_authority=admission['authority'],mathematical_admission_boundary='Strict runtime and independently reconstructed finite arithmetic. Geometry proof and certified transport authority require separate skeptical review and root adjudication.',parser_scope='Qualified dispatcher rejects duplicate keys and nonfinite numbers; geometry input wrapper adds bounded strict direct boundary.',partial_scope='Four finite outputs remain partial relative to original marking, physical recorder/clock, full infinite operator identification, and general geometric algebraicity.'))

if __name__=='__main__':main()
