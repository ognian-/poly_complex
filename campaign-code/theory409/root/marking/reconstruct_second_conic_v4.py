from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,time
D=Path(__file__).parent;t0=time.time()
cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves']
from sage.rings.qqbar import number_field_elements_from_algebraics
c0=cat[48];Q=PolynomialRing(QQ,'w');w=Q.gen();gp=Q(c0['field']['g_polynomial'])
gA=QQbar.polynomial_root(gp,CIF(RIF('-2.236','-2.235'),RIF('-0.170','-0.169')))
print('isolated g',time.time()-t0,flush=True)
cA=(gA**2)**(QQ(1)/3);rA=QQbar(3)**(QQ(1)/3);zA=QQbar.zeta(12)
print('QQbar operands',time.time()-t0,flush=True)
base=json.load(open(D/'second-field-output-v1.json'));rel=json.load(open(D/'second-field-kummer-relation-v1.json'))
K0=CyclotomicField(12,'z12');zbase=K0.gen();TT=PolynomialRing(K0,'G');GG=TT.gen();ggpoly=sage_eval(base['g_factor'],locals=dict(G=GG,z12=zbase));L=K0.extension(ggpoly,'G');Kbase=L.absolute_field('k');toL,fromL=Kbase.structure();kb=Kbase.gen()
gb=fromL(L.gen());zb=fromL(L(zbase))
CB=ComplexBallField(1024)
def cb0(a):return sum((CB(aa)*CB(QQbar.zeta(12))**j for j,aa in enumerate(a.list())),CB(0))
beta=sum((cb0(a)*CB(gA)**j for j,a in enumerate(toL(kb).list())),CB(0))
def cbbase(a):return sum((CB(aa)*beta**j for j,aa in enumerate(a.list())),CB(0))
roots=[sage_eval(q,locals=dict(k=kb))for q in rel['roots']];good=[d for d in roots if (cbbase(d)-CB(cA)*CB(rA)).contains_zero()]
assert len(good)==1;db=good[0];assert db**3==3*gb**2
print('exact Kummer relation c*r=d in degree64 field',time.time()-t0,flush=True)
RR=PolynomialRing(Kbase,'rr');rr=RR.gen();LL=Kbase.extension(rr**3-3,'rr');K=LL.absolute_field('k');toLL,fromLL=K.structure();r=fromLL(LL.gen());g=fromLL(LL(gb.__pari__()));z12=fromLL(LL(zb.__pari__()));c=fromLL(LL(db.__pari__()))/r;ii=z12**3;zz3=z12**4;k=K.gen()
assert c**3==g**2 and r**3==3
print('field',K.degree(),'elapsed',time.time()-t0,flush=True)
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex');t,u,z,y=R.gens();P=t*z*(t*t-z*z)*(t*t-4*z*z);F=y**6+u**6-P
env=dict(g=g,c=c,ii=ii,zz3=zz3,rt2=z12+1/z12,t=t,u=u,z=z,V=y**3)
def poly(q,B):
    f1=q;f2=y**3-B;g2=y**3+B;g1,rem=(F-f2*g2).quo_rem(f1)
    assert rem==0
    Jac=matrix(R,[[f.derivative(a)for a in R.gens()]for f in [f1,g1,f2,g2]]).det()
    v,rem=Jac.quo_rem(y*y);assert rem==0 and v.degree(y)==0
    return v
pieces=[]
for idx in [49,52]:
    q=sage_eval(cat[idx]['ideal_generators'][0],locals=env)
    B=y**3-sage_eval(cat[idx]['ideal_generators'][1],locals=env)
    pieces.append((QQ(1)/2,poly(q,B)))
    print('anti',idx,time.time()-t0,flush=True)
for j,coef in [(1,-QQ(1)/2),(2,QQ(1)/2)]:
    cc=-zz3**j/r**2;B=-ii*zz3**(2*j)/r*u*(t*t+2*z*z)
    pieces.append((coef,poly(cc*u*u-t*z,B)))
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
out=dict(schema='Theory409SecondConicInversePeriodKernel-v1',status='QUADRATIC-RECOVERED',automatic_promotions=0,field_degree=int(K.degree()),field_polynomial=str(K.polynomial()),base_generator_in_absolute=str(z12),g_in_absolute=str(g),c_in_absolute=str(c),r_in_absolute=str(r),embedding='g is lexicographic complex root0; c is principal cube root of g^2; r=positive cube root3; z12=exp(pi*i/6)',candidate_source='campaign-code/theory409/root/marking/missing-coset-period-span-output-v2.json searches6 candidate0',original22=json.load(open(D/'missing-coset-period-span-output-v2.json'))['searches'][6]['candidates'][0]['original22'],quadratic=str(quad),kernel_rank=int(ker.nrows()),matrix_rank=int(A.rank()),quadratic_coefficients=list(map(str,ker[0])),ordered_monomials=list(map(str,q2)),period_polynomial=str(Pd),elapsed_seconds=time.time()-t0,guard='The one-dimensional period annihilator is a candidate equation until geometric containment, smoothness, sheet and marked-class reconstruction are checked.')
(D/'second-conic-inverse-output-v4.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE',time.time()-t0,flush=True)
