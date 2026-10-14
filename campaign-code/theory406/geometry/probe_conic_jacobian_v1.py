from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
src=json.load(open('campaign-code/theory405/geometry/pencil-output-v1.json'))
F=GF(src['finite_instance_prime']);A=PolynomialRing(F,'lam');lam=A.gen();K=A.fraction_field();R=PolynomialRing(K,names=('x','t','z'));x,t,z=R.gens();rows=[]
for old in src['finite_instances'][:3]:
 H=R(old['eliminated_x_equation']);L=R(old['L']);B=H.coefficient({x:1});C=H.coefficient({x:0});disc=B*B-4*lam*lam*C
 dd,rem=disc.quo_rem(L*L);assert rem==0
 assert dd.total_degree()==2
 # intersection of two quadrics in [u,t,z,w]
 T=PolynomialRing(K,names=('u','t','z','w'));u,tt,zz,w=T.gens()
 def cast(q):return T(q(x=0,t=tt,z=zz))
 q0=w*w-cast(dd);q1=2*lam*lam*u*u+cast(B)-cast(L)*w
 def matrixq(q):
  vs=T.gens();return matrix(K,4,4,lambda i,j:q.monomial_coefficient(vs[i]*vs[j])/(1 if i==j else 2))
 Q0,Q1=matrixq(q0),matrixq(q1);Z=PolynomialRing(K,'r');r=Z.gen();quart=(Q0+r*Q1).det();coeff=Z(quart).list()+[K(0)]*5;e,d,c,b,a=coeff[:5]
 I=12*a*e-3*b*d+c*c;J=72*a*c*e-27*a*d*d-27*b*b*e+9*b*c*d-2*c*c*c
 delta=4*I**3-J**2;j=6912*I**3/delta
 assert delta!=0
 changed=[]
 for lv in [1,2,3]:
  if delta.denominator()(lv)==0 or delta.numerator()(lv)==0:continue
  iv,jv=I(lv),J(lv);EE=EllipticCurve(F,[-27*iv,-27*jv]);assert EE.j_invariant()==j(lv)
  changed.append({'lambda':lv,'Jacobian_ab':[int(-27*iv),int(-27*jv)],'j':int(j(lv)),'points':int(EE.cardinality())})
 rows.append({'pair':old['pair'],'Q0':str(q0),'Q1':str(q1),'binary_quartic':str(quart),'I':str(I),'J':str(J),'j':str(j),'nonconstant_j':not j.derivative().is_zero(),'discriminant_factors':str(delta.factor()),'changed_fibres':changed,'lambda_zero_rejected':'birational inverse divides by lambda; use separate chart'})
 print('pair',old['pair'],'nonconstant',not j.derivative().is_zero(),'degreej',j.numerator().degree(),j.denominator().degree(),flush=True)
(D/'conic-jacobian-output-v1.json').write_text(json.dumps({'schema':'Theory406ConicJacobian-v1','rows':rows,'field':str(F),'authority':'Exact finite-field instances plus symbolic characteristic-zero derivation; no characteristic-zero coefficient evaluation or section claim','automatic_promotions':0},indent=2)+'\n')
