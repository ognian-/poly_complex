from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import json
import subprocess

D=Path(__file__).resolve().parent; ROOT=D.parents[3]
def pin(p):
    p=Path(p);raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def freeze(p,o):
    assert not p.exists();p.write_text(json.dumps(o,sort_keys=True,indent=2)+'\n')
def tr(M):return list(map(list,zip(*M)))
def mul(A,B):return [[sum((a*b for a,b in zip(row,col)),F(0)) for col in tr(B)] for row in A]
def st(M):return [[str(v) for v in row] for row in M]
paths=['campaign-code/theory405/root/marking/decomposition-data-v2.json',
       'campaign-code/theory404/review-geometry/reconstruction_service_v3.py',
       'campaign-code/theory404/geometry/reconstruction_service_v2.py',
       'campaign-code/theory404/geometry/equation-portfolio-v2.json',
       'campaign-code/theory403/geometry/reconstruction_service_v1.py',
       'campaign-code/theory403/geometry/equation-portfolio-v1.json']
manifest=D/'tensor-service-dependencies-v2.json'
freeze(manifest,dict(schema='Theory405OriginalTensorConstructorDependencies-v1',dependencies=[pin(ROOT/p) for p in paths],automatic_promotions=0))
entry=D/'original_tensor_ideal_service_v2.py'
s=entry.read_text();assert 'TO_BE_PINNED' in s
entry.write_text(s.replace('TO_BE_PINNED',sha256(manifest.read_bytes()).hexdigest()))
data=json.loads((D/'decomposition-data-v2.json').read_bytes())
Ct=[[F(v) for v in row] for row in data['C_transpose']]
S=[[F(v) for v in row] for row in [[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]]]
Sigma=[[F(v) for v in row] for row in [[0,-1,0,0],[1,-1,0,0],[0,0,0,-1],[0,0,1,-1]]]
B=mul(Ct,S);BS=mul(B,tr(Sigma))
base=dict(schema='Theory405OriginalTensorIdealRequest-v1',source_marking='Theory396-ordered-integral-complement-K-positive-Pham',target_marking='Theory405-Legendre-Eplus-negative-Eomega-beta-minus-alpha-v1',tensor=st(B))
mix=[[a/2-2*b/3 for a,b in zip(row,r2)] for row,r2 in zip(B,BS)]
E=[[F(int(i==j==0)) for j in range(4)]for i in range(4)]
bad=mul(B,tr(E));A=[F(v) for v in data['algebraic_basis'][0]]
anti=[[A[i],F(0),F(0),F(0)]for i in range(16)]
cases=[('positive',base,'checked'),('changed',dict(base,tensor=st(BS)),'checked'),
       ('signed',dict(base,tensor=st(mix)),'checked'),('zero',dict(base,tensor=[['0']*4 for _ in range(16)]),'checked'),
       ('hostile',dict(base,target_marking='unprovided-old-orientation'),'rejected'),
       ('nonhodge',dict(base,tensor=st(bad)),'rejected'),('algebraic-source',dict(base,tensor=st(anti)),'rejected'),
       ('float',dict(base,tensor=[[1.0]*4 for _ in range(16)]),'rejected'),
       ('bool',dict(base,tensor=[[True]*4 for _ in range(16)]),'rejected'),
       ('shape',dict(base,tensor=[['0']*4 for _ in range(15)]),'rejected'),
       ('overflow',dict(base,tensor=[['1000000000001']*4 for _ in range(16)]),'rejected')]
rows=[];responses={}
for name,request,status in cases:
    inp=D/f'tensor-{name}-input-v2.json';freeze(inp,request)
    proc=subprocess.run(['python3','-B',str(entry),'--input',str(inp)],capture_output=True,text=True)
    out=json.loads(proc.stdout);assert out['status']==status,(name,proc.stdout,proc.stderr)
    assert proc.returncode==(0 if status=='checked' else 2)
    output=D/f'tensor-{name}-output-v2.json';freeze(output,out);responses[name]=out
    rows.append(dict(case=name,input=pin(inp),output=pin(output),exit_code=proc.returncode,status='PASS'))
assert responses['positive']['geometric_constructor_response']['complete40_basis_coefficients'][-2:]==['1','0']
assert responses['changed']['geometric_constructor_response']['complete40_basis_coefficients'][-2:]==['0','1']
assert responses['signed']['geometric_constructor_response']['complete40_basis_coefficients'][-2:]==['1/2','-2/3']
assert responses['zero']['signed_ideal_cycles']==[]
for name in ['positive','changed','signed']:
    assert responses[name]['signed_ideal_cycles']
    for row in responses[name]['signed_ideal_cycles']:
        assert row['dimension']==2 and row['multiplicity']==1 and row['ideal_generators']
validation=D/'tensor-service-validation-v2.json'
freeze(validation,dict(schema='Theory405OriginalTensorIdealValidation-v1',status='PASS',automatic_promotions=0,cases=rows,case_count=len(rows),native_composable=False))
candidate=dict(schema='Theory405RootTensorServiceCandidate-v1',automatic_promotions=0,
    service_id='t405-original-transcendental-ideal-constructor',name='Original Pham transverse tensor to signed projective cycle ideals',
    entrypoint=pin(entry),dependencies=[pin(manifest)]+[pin(ROOT/p)for p in paths],
    request_schema='Theory405OriginalTensorIdealRequest-v1',response_schema='Theory405OriginalTensorIdealResponse-v2',
    receiver='Fixed original K_Q tensor W_Q,64 rational coordinates; actual Legendre target marking.',
    mathematical_binding='Exact originalPi and C compare a16-by4 original tensor with the two-dimensional Hodge map subspace; accepted inputs feed the pinned full40 constructor and return actual signed projective ideals with class residual zero.',
    positive=pin(D/'tensor-positive-input-v2.json'),changed=pin(D/'tensor-changed-input-v2.json'),hostile=pin(D/'tensor-hostile-input-v2.json'),
    tests=pin(validation),proof=pin(D/'compiler-composition-derivations-v1.md'),
    guards=['Only the fixed original K tensor W Kunneth slot; no full134 original adapter or named divisor comparison.',
            'Exact16-by4 rationals, each numerator and denominator at most10^12 in absolute value, fixed original and target markings.',
            'Require PiB=B and (CB)^t S/12=aI+bSigma; reject both algebraic-source and transverse non-Hodge residuals.',
            'Actual signed ideal fields, dimensions and multiplicities inherited from the pinned reviewed constructor; no integral generation or general Hodge theorem.',
            'Separately callable composition, not a registered native grammar rule.'],native_composable=False)
freeze(D/'tensor-service-candidate-v2.json',candidate)
print(json.dumps(dict(status='PASS',cases=len(rows),service_id=candidate['service_id'])))
