from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent
K=CyclotomicField(8); z=K.gen(); s=z-z**3
R=PolynomialRing(K,6,'x'); x0,x1,x2,x3,x4,x5=R.gens(); xs=R.gens();A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;C=x2**4
F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
Q1=A*x5**2-B*x2**2;Q2=s*A**2*U-C*V;Q3=2*A**4-V**2+2*B**4
I=R.ideal(Q1,Q2,Q3).saturation(R.ideal(prod(xs)))[0]
J=R.ideal(F,Q1,Q2)
print('S hp',I.hilbert_polynomial(),flush=True)
print('J hp',J.hilbert_polynomial(),flush=True)
res=J.quotient(I)
print('res hp',res.hilbert_polynomial(),'gens',list(map(str,res.gens())),flush=True)
print('intersection exact',I.intersection(res)==J,'overlap dim', (I+res).dimension(),flush=True)
P0=PolynomialRing(K,'v'); v=P0.gen(); Rel=K.extension(v**2-z**2*s,'c'); LL=Rel.absolute_field('aa'); fromrel=LL.structure()[1]; zz=fromrel(Rel(z)); ss=fromrel(Rel(s)); cc=fromrel(Rel.gen());ii=zz**2
RRR=PolynomialRing(LL,6,'x'); xxx=RRR.gens();mp=R.hom(list(xxx),RRR,base_map=K.hom([zz],LL))
J2=RRR.ideal([mp(g)for g in J.gens()]);I2=RRR.ideal([mp(g)for g in I.gens()]);res2=RRR.ideal([mp(g)for g in res.gens()]);resT=res2.saturation(RRR.ideal(prod(xxx)))[0]
Zs=[]
for cval in [cc,-cc,ii*cc,-ii*cc]:
 aa=xxx[0]*xxx[1];bb=xxx[3]*xxx[4];uu=xxx[0]**4+xxx[1]**4;vv=xxx[3]**4+xxx[4]**4
 tt=cval**2/ss; Z=RRR.ideal(xxx[2]**2-cval*aa,xxx[5]**2-cval*bb,uu-tt*vv);Zs.append(Z)
 print('Z hp',Z.hilbert_polynomial(),'sat',Z.saturation(RRR.ideal(prod(xxx)))[0]==Z,'F',Z.reduce(mp(F)),flush=True)
ZZ=Zs[0]
for Z in Zs[1:]:ZZ=ZZ.intersection(Z)
print('res torus equality',resT==ZZ,'res torus hp',resT.hilbert_polynomial(),flush=True)
T0=RRR.ideal(xxx[0],xxx[2],mp(F));T1=RRR.ideal(xxx[1],xxx[2],mp(F))
print('support equality',res2.radical()==ZZ.intersection(T0).intersection(T1),'T hp',T0.hilbert_polynomial(),T1.hilbert_polynomial(),flush=True)

# Reduced residual CI surfaces indexed c^4=-2; use relative variable and reduction.
P=PolynomialRing(QQ,'c'); c=P.gen(); L=NumberField(c**4+2,'c'); c=L.gen()
RL=PolynomialRing(L,6,'x'); y=RL.gens(); a=y[0]*y[1]; b=y[3]*y[4]; u=y[0]**4+y[1]**4;v=y[3]**4+y[4]**4
# Need sqrt2 and c: use cyclotomic16 times fourthroot2 in common absolute field below.
L=QQbar
for cc in (P(c) if False else []): pass
# Symbolic determinant over Q(c,t)/(c4+2,t2+1,c2=s*t), retaining c variable then sum roots.
RR=PolynomialRing(QQ,names=('x0','x1','x2','x3','x4','x5','c','t')); yy=RR.gens()[:6];c,t=RR.gens()[6:]; a=yy[0]*yy[1];b=yy[3]*yy[4];u=yy[0]**4+yy[1]**4;v=yy[3]**4+yy[4]**4
f1=yy[2]**2-c*a;f2=yy[5]**2-c*b;f3=u-t*v
g1=-sum(yy[2]**(2*(3-j))*(c*a)**j for j in range(4));g2=-sum(yy[5]**(2*(3-j))*(c*b)**j for j in range(4));g3=u+t*v
H=[f1,g1,f2,g2,f3,g3];det=matrix(RR,[[h.derivative(q)for q in yy]for h in H]).det()
red=RR.ideal([q**7 for q in yy]+[c**4+2,t**2+1]).reduce(det)
print('det reduced',red,flush=True)
print('monomial target',red.coefficient({yy[0]:0,yy[1]:4,yy[2]:5,yy[3]:0,yy[4]:4,yy[5]:5}),flush=True)
(D/'explore-linkage-v1.txt').write_text(str(red)+'\n')
