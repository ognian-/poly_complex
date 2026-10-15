from sage.all import *
from pathlib import Path
import json,time
from hyperelliptic_cech_service_v1 import compute
D=Path(__file__).parent;start=time.time();rows=[compute(g,n)for g in [2,3]for n in [5,8,12]]
for g in [2,3]:
 r=[r for r in rows if r['genus']==g]
 for a,b in zip(r,r[1:]):assert matrix(Zmod(a['modulus']),a['F'])==matrix(Zmod(a['modulus']),b['F'])
# Independent polynomial differential reduction on changed precision5.
R=PolynomialRing(QQ,'x');x=R.gen()
def red(N,k,f):
 while k>0:
  S=((-2*inverse_mod(f.derivative(),f)*N)/(2*k-1))%f;dd=S.derivative()*f-QQ(2*k-1)/2*S*f.derivative();assert (N-dd)%f==0;N=(N-dd)//f;k-=1
 while N.degree()>=f.degree()-1:
  n=N.degree();j=n-f.degree()+1;a=N[n]/(QQ(f.degree())/2+j);N-=a*(j*x**(j-1)*f+x**j*f.derivative()/2)if j else a*f.derivative()/2
 return N
for g in [2,3]:
 d=2*g+1;f=x**d-1;F=matrix(QQ,2*g);C=matrix(QQ,2*g)
 for i in range(g):C[i,i]=1
 for j in range(1,g+1):C[d-j-1,g+j-1]=QQ(d-2*j)/2
 for i in range(2*g):
  q=sum((red(3**(k+1)*binomial(QQ(-1)/2,k)*x**(3*i+2+d*k),2*k+1,f)for k in range(18)),R(0));F[:,i]=vector(QQ,[q[j]for j in range(2*g)]).column()
 assert (C.inverse()*F*C).change_ring(Zmod(243))==matrix(Zmod(243),compute(g,5)['F'])
host=[]
for req in [dict(genus=4),dict(genus=True),dict(genus=2,precision=0),dict(genus=2,precision=33),dict(genus=2,prime=5),dict(genus=2,basis='isomorphic-gauge')]:
 try:compute(**req);raise AssertionError('accepted invalid')
 except ValueError as e:host.append(dict(request=req,rejection=str(e)))
# Characteristiczero CM rational deck gate only. Full End^0 assertion is an
# inherited simple CM receiver guard, never a statement about char3 reduction.
cm=[]
for n in [5,7]:
 K=CyclotomicField(n);P=PolynomialRing(K,'u');u=P.gen();fac=(u*u+u+1).factor();assert all(f.degree()==2 for f,e in fac);cm.append(dict(conductor=n,primitive_cube_root_in_CM_field=False,quadratic_factorization=str(fac),scope='Characteristiczero target with full End^0=Q(zeta_n); does not constrain special-fiber enlarged End algebra'))
(D/'hyperelliptic-adaptive-output-v1.json').write_text(json.dumps(dict(schema='Theory420AdaptiveOriginalFV-v1',status='PASS',rows=rows,independent_vertical_reduction_mod243=True,hostiles=host,CM_characteristiczero_deck_gate=cm,automatic_promotions=0,seconds=time.time()-start),indent=2)+'\n');print('PASS adaptive and independent',time.time()-start)
