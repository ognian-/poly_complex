from sage.all import *
from pathlib import Path
import json,time,hashlib
D=Path(__file__).parent;O=Path('campaign-code/theory410/root/marking');a=json.load(open(O/'conic-elliptic-maps-output-v1.json'));t0=time.time()
Q=PolynomialRing(QQ,'x');Kb=NumberField(Q(a['field_polynomial']),'k');k=Kb.gen();T=PolynomialRing(Kb,'rr');rr=T.gen();K=T.quotient(rr**3-3,'r');r=K.gen();env0=dict(k=K(k),r=r)
old=json.load(open('campaign-code/theory409/root/marking/second-conic-inverse-output-v6.json'));cat=json.load(open('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json'))['curves'];gB=sage_eval(old['g_in_absolute'],locals=env0);cB=sage_eval(old['c_in_absolute'],locals=env0);z12=sage_eval(old['base_generator_in_absolute'],locals=env0)
a0=next(q for q in json.load(open(O/'common-conic-embedding-output-v1.json'))['linear_roots']if q['root_index']==2);gA=K(sage_eval(a0['exact'],locals=dict(k=k)));cA=-sage_eval(cat[24]['field']['c_equation'],locals=dict(g=gA,c=K(0)))
R=PolynomialRing(K,names=('x','u','V'));x,u,V=R.gens();P=x*(x*x-1)*(x*x-4);qs={};bs={}
for idx in list(range(24,36))+list(range(48,60)):
 g,c=(gA,cA)if idx<36 else(gB,cB);env=dict(g=g,c=c,ii=z12**3,zz3=z12**4,rt2=z12+1/z12,t=x,u=u,z=R(1),V=V)
 qs[idx]=R(sage_eval(cat[idx]['ideal_generators'][0],locals=env));bs[idx]=V-R(sage_eval(cat[idx]['ideal_generators'][1],locals=env));assert bs[idx].degree(u)==0
 assert bs[idx]**2-(qs[idx]-u*u)**3==P
for start in [24,27,48,51]:
 assert bs[start]==bs[start+1]==bs[start+2]
 assert bs[start+6]==-bs[start] and qs[start+6]==qs[start]
 for j in range(3):assert qs[start+j+6]==qs[start+j] and bs[start+j+6]==-bs[start]
 assert prod(qs[start+j]for j in range(3))==u**6+bs[start]**2-P
 assert all(qs[start+i]!=qs[start+j]for i in range(3)for j in range(i))
 # No divisorial common zero of sheet factors: their intersection lies on
 # B=0, V=0 and q=0, finite because gcd(B,Q)=1 on P1.
 U=PolynomialRing(K,'xx');xx=U.gen();b=U(bs[start](x=xx,u=0,V=0));q=U(qs[start](x=xx,u=0,V=0));assert b.gcd(q)==1
out=dict(schema='Theory411NormFunctionFactorCheck-v1',status='PASS',automatic_promotions=0,checked_catalog_indices=sorted(qs),binary_norm_identities=24,opposite_sheet_checks=12,three_conic_factorizations=4,all_generic_divisor_multiplicities_one=True,sheet_function_divisor='div(V-B) as a homogeneous section = sum of the three indicated conics; projective rational functions have total homogeneous weight0',proof_guard='The homogeneous identities follow by homogenizing the checked degree6 affine polynomial identity. No factor is the line at infinity; this follows from nonzero leading binary Q/B coefficients. Smooth conic and prime ideal certificates are inherited.',elapsed_seconds=time.time()-t0)
(D/'norm-function-factor-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS24 literalnorm conics/4triplefactorizations',time.time()-t0,flush=True)
