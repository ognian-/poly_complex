"""Actual CLI and independent divisor/degree checks for changed receivers."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,subprocess,random
D=Path(__file__).parent
def pin(p):
    p=Path(p);p=p.relative_to(Path.cwd()) if p.is_absolute() else p
    b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
rows=[]
for label,file,service,width,schema,receiver in [
 ('sixty','extended-principal-functions-output-v1.json','principal_function_service_v1.py',60,'Theory415PrincipalFunctionRequest-v1','Theory415-actual-common-K192-anti24-35-48-59-branch102-113-tau96-101-174-179-quartic180-191'),
 ('catalog','catalog-section-expansion-output-v1.json','catalog_principal_function_service_v1.py',192,'Theory415CatalogPrincipalFunctionRequest-v1','Theory415-actual-catalog192-rank90-retained-individual-places')]:
    data=json.load(open(D/file));H=matrix(ZZ,data['relation_basis']);A=matrix(ZZ,data['NS_class_matrix'])
    Vdiv=matrix(ZZ,data['function_divisors']);weights=vector(ZZ,data['homogeneous_weights'])
    def req(v):return dict(schema=schema,receiver=receiver,divisor_coefficients=list(map(int,v)))
    rng=random.Random(415+width)
    tests=[]
    tests.append(('zero',req([0]*width),'CONSTRUCTED',0))
    tests.append(('positive',req(H[0]),'CONSTRUCTED',0))
    for i in range(8):
        coeff=vector(ZZ,[rng.randint(-4,4) for _ in range(H.nrows())])
        tests.append((f'changed-{i}',req(coeff*H),'CONSTRUCTED',0))
    if width==60:tests.append(('quartic',req(data['changed_example']['divisor']),'CONSTRUCTED',0))
    else:
        R=H.row_module();missing=next(v for v in A.left_kernel().basis() if v not in R)
        assert missing*A==0
        tests.append(('unconstructed',req(missing),'UNCONSTRUCTED-RELATION',0))
    v=[0]*width;v[0]=1;tests.append(('nonrelation',req(v),'CHECKED-NONRELATION',0))
    tests.append(('old-width',req([0]*(48 if width==60 else 60)),'GUARD-REJECTED',2))
    tests.append(('wrong-receiver',dict(req([0]*width),receiver='arbitrary-K3'),'GUARD-REJECTED',2))
    b=req([0]*width);b['divisor_coefficients'][0]=True
    tests.append(('boolean',b,'GUARD-REJECTED',2))
    b=req([0]*width);b['divisor_coefficients'][0]=100001
    tests.append(('bound',b,'GUARD-REJECTED',2))
    tests.append(('unknown-field',dict(req([0]*width),promote=True),'GUARD-REJECTED',2))
    for name,q,status,code in tests:
        ip=D/f'{label}-{name}-principal-request-v1.json';op=D/f'{label}-{name}-principal-output-v1.json'
        ip.write_text(json.dumps(q,indent=2)+'\n')
        r=subprocess.run(['python3','-B',str(D/service),'--input',str(ip)],capture_output=True,text=True,timeout=45)
        assert r.returncode==code,(name,r.stdout,r.stderr)
        out=json.loads(r.stdout);assert out['status']==status and out['automatic_promotions']==0
        op.write_text(r.stdout)
        if status=='CONSTRUCTED':
            exps=vector(ZZ,Vdiv.nrows())
            for factor in out['function']['factors']:exps[factor['index']]=factor['exponent']
            assert exps*Vdiv==vector(ZZ,q['divisor_coefficients']) and exps*weights==0
            assert vector(ZZ,q['divisor_coefficients'])*A==0
        if status=='UNCONSTRUCTED-RELATION':assert out['relation'] and out['function'] is None and not any(out['class_residual'])
        if status=='CHECKED-NONRELATION':assert not out['relation'] and out['function'] is None
        rows.append(dict(label=label,name=name,status=status,exit=code,input=pin(ip),output=pin(op)))
out=dict(schema='Theory415PrincipalServiceChangedReceiverChecks-v1',status='PASS',automatic_promotions=0,
    implementation=pin(__file__),services=[pin(D/'principal_function_service_v1.py'),pin(D/'catalog_principal_function_service_v1.py')],
    checks=rows,independence='Actual subprocess CLI; Sage exact divisor and projective degree reconstruction independent of the service Fraction coordinate solver. Shared certified geometric input remains explicit.',
    guards=['True but unconstructed class relations are retained as pending, not rejected as nonprincipal.','No native execution or automatic promotion.'])
(D/'principal-services-direct-check-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',actual_cli_checks=len(rows))))
