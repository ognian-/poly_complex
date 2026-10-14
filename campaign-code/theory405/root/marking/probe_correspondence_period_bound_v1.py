"""Bounded original C reconstruction using actual integrality and Hodge norm.

Legendre cycle/normalization and geometric norm premises require written review.
Every candidate surviving certified enumeration is checked exactly afterward.
"""
from sage.all import ZZ, QQ, QQbar, PolynomialRing, matrix, vector, identity_matrix, ComplexBallField, RealBallField, ceil
from pathlib import Path
from hashlib import sha256
import json
import re

D=Path(__file__).parent
CB=ComplexBallField(512); RB=RealBallField(512); ii=CB.gen(0)
R=PolynomialRing(QQ,'X'); X=R.gen()

def parse(s):
    m=re.fullmatch(r'(\[.*?\]|[^\[ ]+) \+ (\[.*?\]|[^\[ ]+)\*I',s)
    return CB(RB(m[1]))+ii*CB(RB(m[2])) if m else CB(RB(s))
def pin(p):
    raw=Path(p).read_bytes()
    return dict(path=str(p),bytes=len(raw),sha256=sha256(raw).hexdigest())
def enc(M):return [[str(x) for x in row] for row in M.rows()]
def elliptic_periods(f):
    roots=[r for r,m in f.roots(QQbar)]
    assert len(roots)==3
    e1=next(r for r in roots if r.imag()==0)
    e2=next(r for r in roots if r.imag()>0)
    e3=next(r for r in roots if r.imag()<0)
    a,b,c=map(CB,[e1,e2,e3]); m=(b-c)/(a-c)
    p=4*m.elliptic_k()/(a-c).sqrt()
    q=4*ii*(1-m).elliptic_k()/(a-c).sqrt()
    assert (p.conjugate()*q).imag()>0
    return p,q,dict(polynomial=str(f),root_order=list(map(str,[e1,e2,e3])),legendre_parameter=str(m),periods=list(map(str,[p,q])))

# Eplus: x=1/(T+2), y=Z/(T+2)^2, X=(4/3)x, Y=(4/3)y.
# dT/Z=-dX/Y. Choose negatives of both Legendre cycles on Eplus;
# their omega_plus periods are the positive formulas below.
a,b,plus=elliptic_periods(X**3+9*X**2-8*X+QQ(16)/9)
c,d,omega=elliptic_periods(X**3-1)
# Replace second omega cycle by beta-alpha to match sigma=[[0,-1],[1,-1]].
d=d-c
zeta=(-CB(1)+ii*CB(3).sqrt())/2
assert (d-zeta*c).contains_zero()
w=vector(CB,[a*c,a*d,b*c,b*d])
J=matrix(ZZ,[[0,1],[-1,0]])
S=-J.tensor_product(J)
Q=(w*S*w.conjugate()).real()
assert Q>0
H=matrix(RB,4,lambda i,j:4*(w[i]*w[j].conjugate()).real()/Q-S[i,j])
for k in range(1,5):assert H[:k,:k].det()>0
Hi=H.inverse()
last=matrix(RB,[[w[2].real(),w[3].real()],[w[2].imag(),w[3].imag()]])
assert not last.det().contains_zero()
lastinv=last.inverse()
period_path=Path('campaign-code/theory404/root/marking/actual-original-pham-period-comparison-v1.json')
oldperiod=json.loads(period_path.read_bytes())
old=json.loads(Path('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json').read_bytes())
K=matrix(ZZ,old['actual_complement_basis_in_Pham_cycles'])
N=K*matrix(ZZ,old['intersection_Gram'])*K.transpose()
sym=json.loads((D/'original-second-symmetry-v1.json').read_bytes())
P=matrix(QQ,sym['original16_transcendental_projector'])
factor=-12/(RB(3)**(RB(2)/3))
columns=[]; rows=[]
for j in range(16):
    target=CB(factor)*parse(oldperiod['literal_four_by_sixteen_periods'][0][j])
    square=12*(N*P)[j,j]
    norm=4*(target*target.conjugate()).real()/Q-square
    # A zero projector column is exactly killed; no broad near-zero inference.
    if P.column(j)==0:
        columns.append(vector(ZZ,[0,0,0,0])); rows.append(dict(column=j,exact_kernel=True,candidate=[0]*4)); continue
    assert norm>0
    bounds=[int(ceil((norm*Hi[i,i]).sqrt().upper())) for i in range(4)]
    assert max(bounds)<=200, ('declared pilot cap',bounds)
    candidates=[]; enumerated=0
    for n0 in range(-bounds[0],bounds[0]+1):
        for n1 in range(-bounds[1],bounds[1]+1):
            enumerated+=1
            rest=target-n0*w[0]-n1*w[1]
            sol=lastinv*vector(RB,[rest.real(),rest.imag()])
            ns=[]
            for i,value in enumerate(sol):
                n=ZZ(value.center().round())
                # Every possible integer in this enclosure is the nearest one.
                assert value-n>RB(-1)/2 and value-n<RB(1)/2
                if not (value-n).contains_zero() or abs(n)>bounds[i+2]:break
                ns.append(n)
            if len(ns)!=2:continue
            v=vector(ZZ,[n0,n1]+ns)
            if v*S*v != square:continue
            assert (w*v-target).contains_zero()
            candidates.append(v)
    rows.append(dict(column=j,square=str(square),target_period=str(target),hodge_norm=str(norm),
                     coordinate_bounds=bounds,enumerated_first_pairs=enumerated,candidates=[list(map(int,v)) for v in candidates]))
    assert len(candidates)==1, rows[-1]
    columns.append(candidates[0])
C=matrix(ZZ,columns).transpose()
Ct=N.inverse()*C.transpose()*S
assert all(v in ZZ for v in Ct.list())
Ct=Ct.change_ring(ZZ)
assert C*Ct==12*identity_matrix(ZZ,4)
assert Ct*C==12*P
assert C.transpose()*S*C==12*N*P
assert C.rank()==4
assert C.right_kernel().basis_matrix().row_module()==matrix(ZZ,sym['original16_algebraic_kernel_basis']).row_module()
T=matrix(ZZ,sym['original16_transcendental_integral_basis'])
image=T.transpose().solve_right(Ct).change_ring(ZZ)
assert abs(image.det())==3
out=dict(schema='Theory405BoundedOriginalCorrespondenceReconstruction-v1',automatic_promotions=0,
    status='COMPUTATIONAL-PASS-PENDING-GEOMETRIC-PERIOD-BASIS-REVIEW',
    verifier=pin(__file__),original_periods=pin(period_path),original_projector=pin(D/'original-second-symmetry-v1.json'),
    Eplus_periods=plus,Eomega_Legendre_periods=omega,
    period_marking='Eplus negative Legendre cycles for omega_plus=-dX/Y; Eomega secondcycle beta-alpha, with sigma=[[0,-1],[1,-1]]; product order aa,ab,ba,bb.',
    W_Gram=enc(S),W_periods=list(map(str,w)),omega_pairing=str(Q),positive_Hodge_Gram=enc(H),
    C_original_four_by_sixteen=enc(C),C_transpose_original_sixteen_by_four=enc(Ct),
    C_transpose_image_T_coordinates=enc(image),C_transpose_image_index=3,
    all_original_columns=rows,unique_integral_candidates=True,
    required_geometric_premises=['Actual integral C exists with stated transpose period and polarization identities.',
                                'The written Legendre cycles are actual primitive symplectic bases with the stated form normalizations.',
                                'Hodge norm bounds contain every integral C-column, so enumeration is exhaustive.'],
    named_divisor_coordinates=False,full_compact_gluing=False)
target=D/'original-correspondence-period-bound-v1.json';assert not target.exists()
target.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],C=enc(C),maximum_bound=max(max(r.get('coordinate_bounds',[0])) for r in rows),enumerated_pairs=sum(r.get('enumerated_first_pairs',0) for r in rows))))
