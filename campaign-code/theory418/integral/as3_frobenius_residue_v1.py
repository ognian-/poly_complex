from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
# Exact residue implementation of source cup recipe with finite p-adic Frobenius lifts.
# Receiver is the actual v³-v=y⁴-y² curve. Finite Laurent/p-adic windows are reported, not silently fullcohomology proof.
prec=600;L=LaurentSeriesRing(QQ,'t',default_prec=prec);t=L.gen();w=t**4
for _ in range(12):w=w-(w-w**3-t**4+t**2*w**2)/(1-3*w**2+2*t**2*w)
w=w.add_bigoh(500);y=t/w;v=1/w;om=-w/(1-3*w*w+2*t*t*w);fs=[om,y*om,v*om,y*y*om,y*v*om,y*y*v*om];pr=[]
for f in fs:
 assert f[-1]==0;pr.append(sum(f[i]/(i+1)*t**(i+1)for i in range(f.valuation(),400)if i!=-1).add_bigoh(401))
Q=matrix(QQ,6,6,lambda i,j:(pr[i]*fs[j])[-1]);assert Q==matrix(QQ,json.load(open('campaign-code/theory417/integral/as3-polar-basis-v1.json'))['cup'])
rows=[]
for N in [3,4,6]:
 Z=Zmod(3**N);K=LaurentPolynomialRing(Z,'t');tt=K.gen()
 def red(f,top=220):return sum(Z(f[i])*tt**i for i in range(f.valuation(),top))
 yy,vv=red(y),red(v);p=vv**3;target=yy**12-yy**6
 def trunc(z):return K({k:v for k,v in z.dict().items() if k<220})
 def invden(z):return trunc(sum(trunc((3*z*z)**j) for j in range(N)))
 for _ in range(N):
  e=p**3-p-target;p=trunc(p+e*invden(p))
 err=p**3-p-target;low=min(int(err.valuation()),0) if err else 0;assert all(err[k]==0 for k in range(low,30))
 omega=-3*yy*yy*yy.derivative()*invden(p);forms=[omega,yy**3*omega,p*omega,yy**6*omega,yy**3*p*omega,yy**6*p*omega]
 cup=matrix(QQ,6)
 for i in range(6):
  for j,F in enumerate(forms):
   low=int(F.valuation());val=QQ(0)
   for k in range(low,1-int(pr[i].valuation())):
    if F[k]:val+=ZZ(F[k])*pr[i][-1-k]
   cup[i,j]=val
 Mat=Q.inverse()*cup
 # Rational representatives have denominators powers3 from termwiseprimitive; exact precision loss retained.
 loss=max([max(0,-x.valuation(3))for x in Mat.list()if x]+[0]);precision=N-max([ZZ(k).valuation(3)for k in range(1,1-min(f.valuation()for f in forms))]+[0])
 mod3=[]
 for row in Mat:
  mod3.append([int(Zmod(9)(x)) if x.valuation(3)>=0 else 'nonintegral:'+str(x) for x in row])
 rows.append(dict(working_power=N,lowest_form_exponent=min(map(lambda f:int(f.valuation()),forms)),nominal_conservative_precision=precision,integrality_loss=loss,F_mod9_candidate=mod3,all_affine_relation_coefficients_through29_zero=True))
 print('N',N,'precision',precision,'integralityloss',loss,'Fmod9',mod3,flush=True)
(D/'as3-frobenius-residue-v1.json').write_text(json.dumps(dict(schema='Theory418AS3FrobeniusResidueCandidate-v1',status='EXPLORATORY-EXACT-FINITE-WINDOW',automatic_promotions=0,rows=rows,remaining='Establish source coefficient precisionbound and actual global Cech identification before admission as integral F. Stabilization alone cannot prove fullF/V.'),indent=2,default=int)+'\n')
