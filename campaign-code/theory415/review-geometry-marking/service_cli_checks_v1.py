"""Changed and hostile CLI requests for both proposed principal services."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
O=Path(__file__).parent
P=Path('campaign-code/theory415/root/marking')
results=[]
def rowmul(v,M):return [sum(v[k]*M[k][j]for k in range(len(v)))for j in range(len(M[0]))]
for name,width,schema,receiver,file in [
 ('sixty',60,'Theory415PrincipalFunctionRequest-v1','Theory415-actual-common-K192-anti24-35-48-59-branch102-113-tau96-101-174-179-quartic180-191','extended-principal-functions-output-v1.json'),
 ('catalog',192,'Theory415CatalogPrincipalFunctionRequest-v1','Theory415-actual-catalog192-rank90-retained-individual-places','catalog-section-expansion-output-v1.json')]:
    d=json.loads((P/file).read_text());H=d['relation_basis'];V=d['function_divisors'];w=d['homogeneous_weights']
    service=P/('principal_function_service_v1.py' if width==60 else 'catalog_principal_function_service_v1.py')
    changed=[2*x-3*y+z for x,y,z in zip(H[1],H[len(H)//2],H[-2])]
    nonrel=[0]*width;nonrel[-1]=1
    boolean=[0]*width;boolean[0]=True
    floatrow=[0]*width;floatrow[-1]=0.0
    cases=[('changed',dict(schema=schema,receiver=receiver,divisor_coefficients=changed),'CONSTRUCTED',0),
           ('nonrelation',dict(schema=schema,receiver=receiver,divisor_coefficients=nonrel),'CHECKED-NONRELATION',0),
           ('boolean',dict(schema=schema,receiver=receiver,divisor_coefficients=boolean),'GUARD-REJECTED',2),
           ('float',dict(schema=schema,receiver=receiver,divisor_coefficients=floatrow),'GUARD-REJECTED',2),
           ('receiver',dict(schema=schema,receiver=receiver+'-changed',divisor_coefficients=changed),'GUARD-REJECTED',2),
           ('short',dict(schema=schema,receiver=receiver,divisor_coefficients=changed[:-1]),'GUARD-REJECTED',2),
           ('extra',dict(schema=schema,receiver=receiver,divisor_coefficients=changed,promote=True),'GUARD-REJECTED',2)]
    if width==192:
        # Add a genuinely different pending relation by negating and doubling
        # the known primary pending vector; membership is independently
        # checked in its original NS matrix before calling the interface.
        old=json.loads((P/'catalog-unconstructed-principal-request-v1.json').read_text())
        vec=[-2*x for x in old['divisor_coefficients']]
        assert not any(rowmul(vec,d['NS_class_matrix']))
        cases.append(('changed-unconstructed',dict(schema=schema,receiver=receiver,divisor_coefficients=vec),'UNCONSTRUCTED-RELATION',0))
    for case,req,status,code in cases:
        request=O/f'{name}-{case}-request-v1.json';request.write_text(json.dumps(req)+'\n')
        argv=[sys.executable,str(service),'--input',str(request)]
        p=subprocess.run(argv,capture_output=True,text=True)
        (O/f'{name}-{case}-response-v1.json').write_text(p.stdout)
        out=json.loads(p.stdout);assert p.returncode==code and out['status']==status and out['automatic_promotions']==0
        assert not p.stderr
        if status=='CONSTRUCTED':
            exps=[0]*len(V)
            for f in out['function']['factors']:exps[f['index']]=f['exponent']
            assert rowmul(exps,V)==changed and sum(x*y for x,y in zip(exps,w))==0
            assert out['function']['numerator_degree_before_cancellation']==out['function']['denominator_degree_before_cancellation']
        if status=='UNCONSTRUCTED-RELATION': assert out['relation'] is True and out['function'] is None
        results.append(dict(service=name,case=case,command=argv,exit_code=p.returncode,status=status))
    dup=O/f'{name}-duplicate-request-v1.json'
    dup.write_text('{"schema":'+json.dumps(schema)+',"schema":'+json.dumps(schema)+',"receiver":'+json.dumps(receiver)+',"divisor_coefficients":'+json.dumps(changed)+'}\n')
    argv=[sys.executable,str(service),'--input',str(dup)];p=subprocess.run(argv,capture_output=True,text=True)
    (O/f'{name}-duplicate-response-v1.json').write_text(p.stdout);out=json.loads(p.stdout)
    assert p.returncode==2 and out['status']=='GUARD-REJECTED' and 'Duplicate' in out['reason']
    results.append(dict(service=name,case='duplicate',command=argv,exit_code=2,status='GUARD-REJECTED'))
(O/'service-cli-checks-output-v1.json').write_text(json.dumps(dict(schema='Theory415ReviewerServiceCLI-v1',status='PASS',automatic_promotions=0,checks=results),indent=2)+'\n')
print(json.dumps(dict(status='PASS',CLI_checks=len(results))))
