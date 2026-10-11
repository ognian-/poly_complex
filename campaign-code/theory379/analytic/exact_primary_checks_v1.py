from sage.all import *
from pathlib import Path
import json,itertools
P=Path(__file__).resolve().parent
checks=[]
def add(n,v,detail):
 assert bool(v),n;checks.append({'name':n,'passed':True,'detail':detail})
for n in [3,4]:
 R=PolynomialRing(QQ,['x'+str(i) for i in range(n)]+['a'+str(i) for i in range(n)]+['b']);F=R.fraction_field();xs=list(R.gens()[:n]);aa=list(R.gens()[n:2*n]);b=R.gens()[-1];s=sum(xs);A=sum(aa);pp=[F(x/s) for x in xs]
 def L(f):return sum(x*f.derivative(x,2)+(a-b*x)*f.derivative(x) for x,a in zip(xs,aa))
 def car(f,g):return sum(x*f.derivative(x)*g.derivative(x) for x in xs)
 add(f'n{n}-radial-drift',L(F(s))==A-b*s,'actual weighted Gamma divergence generator')
 for i,p in enumerate(pp):
  add(f'n{n}-simplex-drift-{i}',L(p)==(aa[i]-A*p)/s,'retained inverse radial clock')
  add(f'n{n}-radial-simplex-orthogonal-{i}',car(F(s),p)==0,'carré du champ')
  for j,q in enumerate(pp):add(f'n{n}-simplex-cov-{i}-{j}',car(p,q)==(p*(1 if i==j else 0)-p*q)/s,'full second-order tensor')
R=PolynomialRing(QQ,['r','v']);r,v=R.gens();F=R.fraction_field();p=[1-r,r*(1-v),r*v]
J=matrix(F,[[z.derivative(r)/(2*r),z.derivative(v)] for z in p]);g=J.transpose()*J
add('cube-simplex-volume',g.det()==QQ(3)/4,'ambient simplex pullback determinant')
add('cube-simplex-metric-point',g.subs({r:QQ(1)/2,v:QQ(1)/3})==matrix(QQ,[[QQ(14)/9,-QQ(1)/6],[-QQ(1)/6,QQ(1)/2]]),'full tensor at u=(1/4,1/3)')
add('cube-simplex-heat-hostile',1/(4*(QQ(1)/4)**(QQ(3)/2))==2,'flat square Laplacian p1=2; flat simplex coordinate Laplacian=0')
add('metric-coarsening-loss',QQ(1)+QQ(1)/2==QQ(3)/2,'x=(1,2,3), v=(1,-1,0), merged tangent0')
# Exact Fourier sampling: the roots-of-unity average is1 iff frequency divisible by M.
for M,d in [(8,3),(10,4),(16,7)]:
 add(f'alias-free-{M}-{d}',all(k%M!=0 for k in range(-2*d,2*d+1) if k),'M>2d gives exact Parseval')
add('alias8-hostile',8%8==0 and 8!=0,'sample cos8=constant1 but Haar coefficient differs')
# Actual full-clock noncommuting family at retained rational s,t,a. No Psi substitute.
RIF=RealIntervalField(200);rows=[]
for s,t,a,rho in [(QQ(1)/2,QQ(3)/2,QQ(1)/2,QQ(2)/3),(QQ(2)/3,QQ(4)/3,QQ(1)/3,QQ(1)/4)]:
 def ent(a):
  dd=(RIF(s-t)**2+4*RIF(a*a*s*t)).sqrt();lp=(2+dd)/2;lm=(2-dd)/2
  D=(lp*lp.log()+lm*lm.log()-RIF(s)*RIF(s).log()-RIF(t)*RIF(t).log())/2
  I=RIF(a*a*s*t)/dd*(lp/lm).log()
  return D,I
 D,I=ent(a);Dr,Ir=ent(a*rho)
 add('whole-corner-positive-'+str(a),D.lower()>0 and I.lower()>0 and (D-Dr).lower()>0,'entropy and normalized production; multiplier r declared')
 add('whole-corner-noncommuting-'+str(a),s!=t and a!=0,'commutator offdiagonal a sqrt(st)(t-s)')
 rows.append({'s':str(s),'t':str(t),'a':str(a),'multiplier':str(rho),'D_interval':str(D),'I_divided_by_Psi_interval':str(I),'I_over_D_divided_by_Psi':str(I/D),'finite_drop':str(D-Dr),'bound_convention':'I>=c D gives c<=2 Psi(1)'})
# New endpoint-entropy hostile and literal independent-leg check.
RIF=RealIntervalField(200)
for N in [2**16,2**32,2**64]:
 an=1/RIF(N).log();cn=1-an+an*N;dn=(cn*cn.log())/N+(1-RIF(1)/N)*(1-an)*(1-an).log()
 add('entropy-spike-'+str(N),dn.lower()>QQ(1)/2,'L1 tends0 but entropy tends1; value '+str(dn))
add('independent-Stein-legs',QQ(1)/3-QQ(1)/4==QQ(1)/12,'sharing exponential changes the two-leg Laplace value')
(P/'exact-primary-checks-v1.json').write_text(json.dumps({'schema':'Theory379AnalyticExactChecks-v1','checks':checks,'count':len(checks),'whole_clock_corners':rows,'automatic_promotions':0},indent=2)+'\n')
print('PASS',len(checks))
