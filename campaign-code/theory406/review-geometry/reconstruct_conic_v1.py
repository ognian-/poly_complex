from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;root=D.parents[2]
source=json.loads((root/'campaign-code/theory402/geometry/k3-ordered-output-v1.json').read_text())
F=GF(source['split_prime']);S=PolynomialRing(F,'lam');lam=S.gen();K=S.fraction_field();R=PolynomialRing(K,names=('t','z'));t,z=R.gens();sections=[]
for row in source['ordered_sections']:
 a,b,c,d,e,f,g=map(F,row['coefficients']);sections.append((a*t*t+b*t*z+c*z*z,d*t**3+e*t*t*z+f*t*z*z+g*z**3))
P=t*z*(t*t-z*z)*(t*t-4*z*z);out=[]
for pair in [(0,4),(0,6),(1,3)]:
 a,b=sections[pair[0]];d,e=sections[pair[1]]
 assert b*b-a**3==P and e*e-d**3==P
 g=(a-d).gcd(b-e);L=(a-d)//g;Q=(b-e)//g
 assert L.gcd(Q).is_unit()
 T,rem=(b+e).quo_rem(L);assert not rem
 B=lam**2*(a+d)+2*lam*Q+L**2
 C=lam**2*a*d+2*lam*(a*Q-b*L)+Q**2-L**2*(a+d)
 D2=lam**4*g*g+4*lam**3*T+6*lam**2*(a+d)+4*lam*Q+L*L
 assert B*B-4*lam*lam*C==L*L*D2
 pol=PolynomialRing(K,names=('u','t','z','w'));u,tt,zz,w=pol.gens()
 cast=lambda h:pol(h(t=tt,z=zz))
 f0=w*w-cast(D2);f1=2*lam*lam*u*u+cast(B)-cast(L)*w
 # Different matrix construction: Hessian convention exactly as Fisher, then compare square16.
 h0=matrix(K,[[f0.derivative(v).derivative(ww)for ww in pol.gens()]for v in pol.gens()]);h1=matrix(K,[[f1.derivative(v).derivative(ww)for ww in pol.gens()]for v in pol.gens()])
 assert h0.rank()==3
 Z=PolynomialRing(K,'r');r=Z.gen();quart=Z((h0+r*h1).det()/16)
 assert quart[0]==0 and quart[1]!=0
 a4,b4,c4,d4=quart[4],quart[3],quart[2],quart[1]
 # Invert the known rational root to an actual cubic; its Jacobian agrees, including twist.
 E=EllipticCurve(K,[0,c4,0,b4*d4,a4*d4*d4])
 I=c4*c4-3*b4*d4;J=9*b4*c4*d4-27*a4*d4*d4-2*c4**3
 standard=EllipticCurve(K,[-27*I,-27*J])
 assert E.is_isomorphic(standard)
 j=E.j_invariant();assert j.derivative()!=0
 fibres=[]
 for lv in [1,2,3]:
  ev=EllipticCurve(F,[0,c4(lv),0,(b4*d4)(lv),(a4*d4*d4)(lv)])
  expected=EllipticCurve(F,[-27*I(lv),-27*J(lv)])
  assert ev.is_isomorphic(expected)
  fibres.append({'lambda':lv,'j':int(ev.j_invariant()),'cardinality':int(ev.cardinality())})
 out.append({'pair':list(pair),'rank_first_quadric':3,'determinant_square16_verified':True,'direct_root_inversion_Jacobian_matches':True,'j_numerator_degree':j.numerator().degree(),'j_denominator_degree':j.denominator().degree(),'nonconstant_j':True,'changed_fibres':fibres})
(D/'independent-conic-v1.json').write_text(json.dumps({'schema':'Theory406IndependentConic-v1','prime':int(F.characteristic()),'rows':out,'boundary':'Smooth compatible characteristic-zero lifts inherit nonconstant j by good reduction. No section or exact torsor index. Lambda*L inverse only on its open chart.','automatic_promotions':0},indent=2,default=int)+'\n')
print('PASS direct conic Jacobians, determinant normalization, three changed pairs and nine fibres')
