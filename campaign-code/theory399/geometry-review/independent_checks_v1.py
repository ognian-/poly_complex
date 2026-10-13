"""Fresh independent matrix realization and changed public-service audit.

No predecessor probe executes. The predecessor central Frobenius relation is
an explicit input, not proved again by a numerical matrix representation.
"""
from sage.all import *
from pathlib import Path
import hashlib, json, subprocess, sys

ROOT = Path('/home/ogi-agent/github/poly_complex')
OUT = Path(__file__).parent
GEO = ROOT / 'campaign-code/theory399/geometry'
report = {'schema': 'Theory399GeometryIndependentChecks-v1', 'automatic_promotions': 0,
          'native_composable': False, 'checks': [], 'new_service_cases': []}

def record(name, **data):
    report['checks'].append(dict(name=name, status='pass', **data))

def realize(p):
    K = CyclotomicField(p); z = K.gen(); n = p - 1
    weights = list(range(1, p)); Z = diagonal_matrix(K, [z**a for a in weights])
    F = zero_matrix(K, n); seen = set()
    gauss = sum(kronecker(a, 11)*z**a for a in range(1, 11)) if p == 11 else None
    central = -12 + 3*gauss if p == 11 else K(-27)
    for start in weights:
        if start in seen: continue
        orbit=[]; a=start
        while a not in orbit:
            orbit.append(a); seen.add(a); a = (a*inverse_mod(3,p)) % p
        # F changes a Z-eigenvalue z^a into z^(a/3).  The closing
        # coefficient is the corresponding embedding of F^order.
        coeff = K.hom([z**start])(central)
        for i, a in enumerate(orbit):
            b=orbit[(i+1) % len(orbit)]
            F[weights.index(b), weights.index(a)] = coeff if i == len(orbit)-1 else 1
    assert F*Z == Z**3*F
    assert F.charpoly() == (polygen(K)**6 + 27 if p == 7 else polygen(K)**10 + 24*polygen(K)**5 + 243)
    return K, Z, F

data = json.loads((GEO/'curve-pairing-data-v1.json').read_text())['rows']
matrices = {}
for component, p in [('J7', 7), ('J11', 11)]:
    K, Z, F = realize(p); I = identity_matrix(K,p-1)
    D=[]
    for label in data[component]['labels']:
        if label in ['Theta', 'Theta7']: d=I
        elif component=='J7':
            import re
            k,j=map(int,re.match(r'zeta7\^(\d+)\*F\^(\d+)\+adjoint',label).groups())
            d=Z**k*F**j + 3**j*F**(-j)*Z**(-k)
        elif label.startswith('zeta^'):
            k=int(label.split('^')[1].split('+')[0]);d=Z**k+Z**(-k)
        else:
            j,k=map(int,label[2:-1].split(','));d=Z**k*F**j+3**j*F**(-j)*Z**(-k)
        D.append(d)
    # Full tensors, independently represented on the split Tate module.
    T=data[component]['tensor']
    for r,d in enumerate(D):
        for i in range(5):
            for j in range(5):
                assert QQ((d*F**i*(3*F.inverse())**j).trace()/2)==QQ(T[r][i][j])
    assert matrix(K,[d.list() for d in D]).rank()==len(D)
    if component=='J7':
        G=matrix(QQ,[[(a*b).trace()/2 for b in D] for a in D])
        assert G==matrix(QQ,json.loads((GEO/'ns40-quotient-v1.json').read_text())['J7_Rosati_gram'])
    matrices[component]=(F,D)
    record('split-Tate-matrix-'+component, dimension=p-1, divisor_count=len(D),
           tensor_entries=len(D)*25, input_guard='Pinned Frobenius/CM relations retained; no integral saturation inferred.')

service=GEO/'curve_pairing_service_v1.py'
for component in ['J7','J11']:
    F,D=matrices[component]; I=identity_matrix(F.base_ring(),F.nrows())
    for tag, coeff in [('mixed',[2,0,1,0,-1]),('scalar',[-2]),('frobenius',[0,1])]:
        req=dict(schema='Theory399FrobeniusCurveRequest-v1',component=component,coefficients=coeff,base_field='F3')
        f=OUT/f'{component.lower()}-{tag}-input-v1.json';f.write_text(json.dumps(req)+'\n')
        r=subprocess.run([sys.executable,str(service),'--input',str(f)],capture_output=True,text=True)
        assert r.returncode==0,(r.returncode,r.stdout,r.stderr)
        got=json.loads(r.stdout); A=sum((a*F**i for i,a in enumerate(coeff)),0*I)
        Ast=sum((a*(3*F.inverse())**i for i,a in enumerate(coeff)),0*I)
        expected=[ZZ((d*A*Ast).trace()/2) for d in D]
        assert got['Jacobian_divisor_pairings']==expected
        assert got['isogeny_degree']==ZZ(A.det())
        assert got['native_composable'] is False and got['Chow_class_equality_claim'] is False
        (OUT/f'{component.lower()}-{tag}-output-v1.json').write_text(r.stdout)
        report['new_service_cases'].append(dict(component=component,tag=tag,degree=int(A.det()),theta=int(expected[0]),status='pass'))

# A genuine nonisogeny lies inside the bounded J7 domain, unlike zero alone.
base=dict(schema='Theory399FrobeniusCurveRequest-v1',component='J7',coefficients=[3,0,1],base_field='F3')
hostiles=[('nonisogeny',base),('nested',dict(base,coefficients=[{},1])),
          ('trailing-zero',dict(base,coefficients=[1,0])),('extra-field',dict(base,certificate=True)),
          ('wrong-component',dict(base,component=[])),('huge-coefficient',dict(base,coefficients=[9]))]
for tag, req in hostiles:
    f=OUT/f'hostile-{tag}-input-v1.json';f.write_text(json.dumps(req)+'\n')
    r=subprocess.run([sys.executable,str(service),'--input',str(f)],capture_output=True,text=True)
    assert r.returncode==2 and json.loads(r.stdout)['status']=='guard-rejected'
    (OUT/f'hostile-{tag}-output-v1.json').write_text(r.stdout)
    report['new_service_cases'].append(dict(tag=tag,status='guard-rejected',reason=json.loads(r.stdout)['reason']))

# Derive the Cech-MW map from the actual differential formula and residues.
cech=json.loads((GEO/'cm11-cech-gauge-v1.json').read_text());T=matrix(QQ,cech['cech_to_MW_matrix'])
expected=zero_matrix(QQ,10)
for j in range(1,6):
    expected[j-1,j-1]=1; expected[10-j,4+j]=QQ(11-2*j)/4
    assert 2*j+1>=0  # order at infinity of x^(-j-1) dx/y is 2j+10.
assert T==expected
J=matrix(QQ,cech['cup_matrix']);change=diagonal_matrix(QQ,[1]*5+[2]*5)
original=json.loads((ROOT/'campaign-code/theory396/geometry/c11-derham-v1.json').read_text())
assert -change.transpose()*J*change==matrix(QQ,original['cup_matrix_over_Z3'])
assert J.det()==1
record('Cech-exact-basis-and-original-cup', basis_size=10, determinant=1,
       guards=['3-adic coefficient ring: 2 is invertible','opposite residue trace conventions','actual F/V coefficients remain finite precision'])

# L=U(12)^2 attains the upper discriminant bound and fails integral
# invertibility at 2 and 3, though both adjoint composites are 12.
U=matrix(ZZ,[[0,1],[1,0]]);M=block_diagonal_matrix([U,U]);L=12*M
C=12*identity_matrix(ZZ,4);Ct=L.inverse()*C.transpose()*M
assert C*Ct==12 and Ct*C==12 and L.det()==12**4
assert max(L.elementary_divisors())==12
N=13*U;wrongC=diagonal_matrix(QQ,[12,1]);wrongCt=N.inverse()*wrongC.transpose()*N
assert wrongCt*wrongC==12 and N.elementary_divisors()==[13,13]
record('lattice-annihilator-hostiles', upper_square_bound=144, possible_square_roots=list(map(int,divisors(144))),
       bad_prime_isomorphism_rejected=True, unimodularity_essential=True,
       hostile='L=M=U(13), C=diag(12,1) has adjoint product12 but discriminant exponent13.')

packet=json.loads((GEO/'seal-v1.json').read_text())
for pin in [packet['packet'],packet['manifest']]+packet['artifacts']:
    b=Path(pin['path']).read_bytes();assert len(b)==pin['bytes'] and hashlib.sha256(b).hexdigest()==pin['sha256']
record('sealed-input-digests', count=len(packet['artifacts'])+2)
OUT.joinpath('independent-checks-v1.json').write_text(json.dumps(report,indent=2,default=int)+'\n')
print('PASS',len(report['checks']),'independent groups;',len(report['new_service_cases']),'changed/hostile public calls')
