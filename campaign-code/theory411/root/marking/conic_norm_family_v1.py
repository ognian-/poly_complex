from sage.all import *
from pathlib import Path
import json,time,hashlib
D=Path(__file__).parent;t0=time.time()
a=json.load(open('campaign-code/theory410/root/marking/conic-elliptic-maps-output-v1.json'))
Q0=PolynomialRing(QQ,'x');Kb=NumberField(Q0(a['field_polynomial']),'k');k=Kb.gen();S=PolynomialRing(Kb,'rr');rr=S.gen();K=S.quotient(rr**3-3,'r');r=K.gen();R=PolynomialRing(K,'x');x=R.gen();env=dict(k=K(k),r=r,x=x)
P=x*(x*x-1)*(x*x-4);data=[];polys=[]
for row in a['maps']:
 if row['catalog_index'] not in [24,27,48,51]:continue
 q=R(sage_eval(row['Q2'],locals=env));b=R(sage_eval(row['B3'],locals=env));assert b*b-q**3==P
 gcd,s,t=b.xgcd(q*q);assert gcd==1
 def lift(p):
  dq=-(p*t% b)/3;db,rem=(p+3*q*q*dq).quo_rem(2*b);assert rem==0 and dq.degree()<=2 and db.degree()<=3
  assert 2*b*db-3*q*q*dq==p
  return db,dq
 dP=-4*x*(x*x-1);b1,q1=lift(dP);b2,q2=lift(-x*(x*x-1)-b1*b1+3*q*q1*q1)
 assert 2*b*b2+b1*b1-3*q*q*q2-3*q*q1*q1==-x*(x*x-1)
 # Seven independent changed tangent inputs; no matrix inversion needed.
 tests=[]
 for j in range(7):
  db,dq=lift(x**j);tests.append(bool(2*b*db-3*q*q*dq==x**j))
 res=b.resultant(q);assert res!=0
 data.append(dict(catalog_index=row['catalog_index'],resultant_nonzero=True,all_seven_basis_lifts=tests,a_family='P_a=x(x^2-1)(x^2-a^2), a=2+epsilon',B1=str(b1),Q1=str(q1),B2=str(b2),Q2=str(q2),second_order_identity=True,Q_squarefree=bool(q.gcd(q.derivative())==1)))
 polys.append((row['catalog_index'],q,b))
 print('lift',row['catalog_index'],time.time()-t0,flush=True)
# Monic normalization is essential for the source pairing formula.
old=json.load(open('campaign-code/theory409/root/marking/second-conic-inverse-output-v6.json'))
z12=K(sage_eval(old['base_generator_in_absolute'],locals=env));zeta=z12**4;assert zeta*zeta+zeta+1==0
E=zero_matrix(GF(3),4);pairs=[]
for i,(ii,q,b) in enumerate(polys):
 for j,(jj,Q,B) in enumerate(polys):
  if j<=i:continue
  assert q.gcd(Q)==1
  h=q.monic();H=Q.monic();lam=-q.leading_coefficient()**3;Lam=-Q.leading_coefficient()**3
  num=(B-b).resultant(H);den=(b-B).resultant(h);assert den!=0
  val=Lam/lam*num/den;assert val**3==1
  e=next(n for n in range(3)if val==zeta**n);E[i,j]=e;E[j,i]=-e
  pairs.append(dict(indices=[ii,jj],pairing_exponent=int(e),root='zeta12^4',monic_lambda_normalization=True))
  print('pair',ii,jj,e,time.time()-t0,flush=True)
# A common-factor hostile case fails the tangent lifting hypothesis.
qb=x*x;bb=x*x*x;cols=[2*bb*x**j for j in range(4)]+[-3*qb**2*x**j for j in range(3)];host=matrix(K,[[c[i]for c in cols]for i in range(7)]).rank();assert host<7
out=dict(schema='Theory411ConicNormFamily-v1',status='PASS',automatic_promotions=0,source='BFT1401.0580 Lemmas3-4; Stacks03PA/06NE',maps=data,pairings=pairs,pairing_matrix=[list(map(int,row))for row in E],pairing_rank=int(E.rank()),hostile_common_factor_tangent_rank=int(host),etale_domain='char0, Res(B3,Q2) nonzero, smooth squarefree binarysextic and smooth conic; local base change retaining chosen solution',limits=['Actual retained target0/1 have general u-cross terms and are not claimed covered by this norm shortcut.','No global monodromy matrices, integral Betti labels or relation between torsion and full original134 marking inferred.','A rank4 pairing certifies four independent torsion points only if actually obtained; zero pairings are preserved.'],elapsed_seconds=time.time()-t0)
(D/'conic-norm-family-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS pairingrank',E.rank(),flush=True)
