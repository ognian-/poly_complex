"""Actual branch-divisor differences versus the original resonant Pham sector."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
K=QuadraticField(-1,'ii');ii=K.gen()
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex');t,u,z,y=R.gens()
P=t*z*(t*t-z*z)*(t*t-4*z*z);F=y**6+u**6-P
Hess=matrix(R,[[F.derivative(a,b)for b in R.gens()]for a in R.gens()]).det()
J=R.ideal([F.derivative(a)for a in R.gens()]);hb=J.reduce(Hess)
mon=hb.monomials()[0];coef=hb.monomial_coefficient(mon)
rows=[];values=[]
for root in [-2,-1,0,1,2]:
    f1=t-root*z;g1,rem=(-P).quo_rem(f1);assert rem==0
    f2=y**3-ii*u**3;g2=y**3+ii*u**3
    assert f1*g1+f2*g2==F
    Jac=matrix(R,[[h.derivative(a)for a in R.gens()]for h in [f1,g1,f2,g2]]).det()
    val=[]
    for a in range(4):
        red=J.reduce(3*y*y*t**a*u*u*z**(4-a)*Jac)
        ratio=red.monomial_coefficient(mon)/coef;assert red==ratio*hb
        period=ii*QQ(625)/3*ratio
        assert period in QQ;val.append(QQ(period))
    values.append(val);rows.append(dict(root=root,line_ideal=[str(f1),'V-ii*u^3'],periods_over_2pi=list(map(str,val)),Jacobian=str(Jac)))
X=PolynomialRing(QQ,'x');x=X.gen();f=prod(x-j for j in range(5));fp=f.derivative()
Red=[];reductions=[]
for a in range(4):
    num=(x-2)**a;r=(num*fp.inverse_mod(f))%f;p,rem=(num-r*fp).quo_rem(f);assert rem==0
    # At b=2 the f-multiple vanishes in cohomology; no division by alpha=0.
    red=-r.derivative()/2
    Red.append([red[j]for j in range(4)])
    reductions.append(dict(a=a,r=str(r),p=str(p),identity='num=r*f_prime+p*f',reduced=str(red)))
Red=matrix(QQ,Red);assert Red.det()!=0
old=json.load(open('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json'))
Sig=matrix(ZZ,old['sigma_matrix']);G=matrix(ZZ,old['intersection_Gram'])
Inv=(Sig-identity_matrix(ZZ,20)).right_kernel().basis_matrix();assert Inv.nrows()==4
Gram=Inv*G*Inv.transpose()
# Original endpoint Beta normalization: beta(a,1/2,1/2)/30=pi/(6(j+1)).
Periods=matrix(QQ,4,20,lambda j,k:QQ(1)/3*(-1)**(k%5)*QQ((k//5+1)**(j+1)-(k//5)**(j+1))/(j+1))
M=Red*Periods*Inv.transpose();assert M.det()!=0
targets=matrix(QQ,4,4,lambda a,j:values[j+1][a]-values[0][a])
coords=M.solve_right(targets)
actual=coords.transpose()*Inv
assert all(v in ZZ for v in actual.list())
want=-3*(identity_matrix(QQ,4)+ones_matrix(QQ,4))
actualGram=actual*G*actual.transpose()
print('InvGram',Gram,'det',Gram.det(),flush=True)
print('coordinates',coords.transpose(),'gram',actualGram,flush=True)
assert actualGram==want
assert abs(coords.det())==1
K16=matrix(ZZ,old['actual_complement_basis_in_Pham_cycles'])
assert actual*G*K16.transpose()==zero_matrix(ZZ,4,16)
enc=lambda A:[[str(v)for v in row]for row in A.rows()]
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
out=dict(schema='Theory407ResonantBranchMarking-v1',status='PASS',automatic_promotions=0,
    branch_lines=rows,resonant_reduction=reductions,residue_to_period_matrix=enc(Red),
    original_omega_periods_over_2pi=enc(Periods),comparison_matrix_over_2pi=enc(M),
    comparison_determinant=str(M.det()),sigma_invariant_basis_original20=enc(Inv),
    branch_difference_coordinates=enc(coords.transpose()),branch_difference_original20=enc(actual),
    branch_difference_Gram=enc(actualGram),branch_difference_determinant=str(actualGram.det()),
    integral_span_index=1,orthogonal_to_originalK16=True,
    geometric_classes='L_a_plus-L_minus2_plus for a=-1,0,1,2, with V=+i*u^3',
    proof_scope='Exact original resonant sector comparison; actual cycle existence/affine lift and deRham reduction need independent mathematical review.',
    full_compact134=False,tau_plus_g_minus_insideK16_supplied=False,
    inputs=[pin('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json'),pin('campaign-code/theory406/root/marking/actual-conic-residue-v1.json')])
(D/'resonant-branch-marking-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact original affine invariant4 branch-difference marking',flush=True)
