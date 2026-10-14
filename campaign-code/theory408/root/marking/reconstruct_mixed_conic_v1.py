from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,time
D=Path(__file__).parent;t0=time.time()
cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves']
c0=cat[0];Q=PolynomialRing(QQ,'w');w=Q.gen();gp=Q(c0['field']['g_polynomial'])
gAA=AA.polynomial_root(gp,RIF(-62,-61))
K0=CyclotomicField(12,'z12');z12=K0.gen();emb=K0.hom([QQbar.zeta(12)],QQbar)
T=PolynomialRing(K0,'gg');gg=T.gen();factors=T(gp).factor();chosen=[]
for f,e in factors:
    if sum(emb(a)*gAA**j for j,a in enumerate(f.list()))==0:chosen.append(f)
assert len(chosen)==1
L=K0.extension(chosen[0],'gg');K=L.absolute_field('k');toL,fromL=K.structure()
g=fromL(L.gen());ii=fromL(L(z12**3));zz3=fromL(L(z12**4))
print('field',K.degree(),'elapsed',time.time()-t0,flush=True)
ceq=c0['field']['c_equation'];c=-sage_eval(ceq,locals={'g':g,'c':K(0)})
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex');t,u,z,y=R.gens();P=t*z*(t*t-z*z)*(t*t-4*z*z);F=y**6+u**6-P
env=dict(g=g,c=c,ii=ii,zz3=zz3,rt2=fromL(L(z12+1/z12)),t=t,u=u,z=z,V=y**3)
def poly(q,B):
    f1=q;f2=y**3-B;g2=y**3+B;g1,rem=(F-f2*g2).quo_rem(f1)
    assert rem==0
    Jac=matrix(R,[[f.derivative(a)for a in R.gens()]for f in [f1,g1,f2,g2]]).det()
    v,rem=Jac.quo_rem(y*y);assert rem==0 and v.degree(y)==0
    return v
pieces=[]
for idx in [1,4]:
    q=sage_eval(cat[idx]['ideal_generators'][0],locals=env)
    B=y**3-sage_eval(cat[idx]['ideal_generators'][1],locals=env)
    pieces.append((QQ(1)/2,poly(q,B)))
    print('anti',idx,time.time()-t0,flush=True)
for j in [0,2]:
    cc=-zz3**j;B=ii/cc*u*(t*t-2*z*z)
    pieces.append((QQ(1)/2,poly(cc*u*u-t*z,B)))
for a in [-2,1]:pieces.append((-1,poly(t-a*z,ii*u**3)))
Pd=sum(a*v for a,v in pieces)
# Binary Jacobian residue in its one-dimensional degree8 socle.
RR=PolynomialRing(QQ,names=('T','Z'),order='degrevlex');tt,zz=RR.gens();PP=tt*zz*(tt*tt-zz*zz)*(tt*tt-4*zz*zz)
JJ=RR.ideal(PP.derivative(tt),PP.derivative(zz));HH=PP.derivative(tt,tt)*PP.derivative(zz,zz)-PP.derivative(tt,zz)**2
hb=JJ.reduce(HH);mon=hb.monomials()[0];hc=hb.monomial_coefficient(mon)
rho=[JJ.reduce(tt**j*zz**(8-j)).monomial_coefficient(mon)/hc for j in range(9)]
def residue(f):
    ans=K(0)
    for e,a in f.dict().items():
        if e[1]==4 and e[3]==0:
            assert e[0]+e[2]==8
            ans+=a*rho[e[0]]
    return ans
def mons(d):return [t**a*u**b*z**(d-a-b)for b in range(d+1)for a in range(d-b+1)]
q2=mons(2);q4=mons(4)
A=matrix(K,[[residue(Pd*a*b)for a in q2]for b in q4]);ker=A.right_kernel().basis_matrix()
assert ker.nrows()==1
quad=sum(ker[0,j]*q2[j]for j in range(6));quad/=quad.leading_coefficient()
assert quad.degree()==2
print('quad found',time.time()-t0,flush=True)
out=dict(schema='Theory408MixedConicInversePeriodKernel-v1',status='QUADRATIC-RECOVERED',automatic_promotions=0,field_degree=int(K.degree()),field_polynomial=str(K.polynomial()),base_generator_in_absolute=str(fromL(L(z12))),g_in_absolute=str(g),embedding='g is the unique root in(-62,-61), z12=exp(pi*i/6)',candidate_source='campaign-code/theory408/root/marking/small-period-span-output-v2.json candidate1',quadratic=str(quad),kernel_rank=int(ker.nrows()),matrix_rank=int(A.rank()),quadratic_coefficients=list(map(str,ker[0])),ordered_monomials=list(map(str,q2)),period_polynomial=str(Pd),elapsed_seconds=time.time()-t0,guard='The one-dimensional period annihilator is a candidate equation until geometric containment, smoothness, sheet and marked-class reconstruction are checked.')
(D/'mixed-conic-inverse-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE',time.time()-t0,flush=True)
