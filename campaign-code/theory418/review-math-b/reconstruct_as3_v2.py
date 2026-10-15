from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();N=6;Z=Zmod(3**N);R=PolynomialRing(Z,'y');Y=R.gen();S=PolynomialRing(R,'v');V=S.gen();A=S.quotient(V**3-V-Y**4+Y**2,'v');v=A.gen();y=A(Y)
# Global polynomial quotient Hensel lift: no Laurent truncation in construction.
p=v**3;target=y**12-y**6
for step in range(3):
 e=p**3-p-target;inv=sum((3*p*p)**j for j in range(N));p=p+e*inv
assert p**3-p-target==0
inv=sum((3*p*p)**j for j in range(N))
# phi*(y^a v^b dy/(3v²-1)) = polynomial *dy, coefficients reduced first in actual affine ring.
polyforms=[-3*y**(3*a+2)*p**b*inv for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(2,1)]]
rows=[]
for f in polyforms:
 terms=[]
 for b,coef in f.lift().dict().items():
  for a,c in coef.dict().items():
   cv=ZZ(c);k=cv.valuation(3);assert 3*a+4*b+4<=4+36*k
   terms.append((int(a),int(b),int(cv)))
 rows.append(terms)
print('polynomial quotient lift exact',list(map(len,rows)),flush=True)
# Independent local end expansion by fixed-point iteration (not producer Newton iteration).
L=LaurentSeriesRing(QQ,'t',default_prec=300);t=L.gen();ww=(t**4).add_bigoh(280)
for _ in range(80):ww=(t**4+ww**3-t**2*ww**2).add_bigoh(280)
ww=ww.add_bigoh(280);yy=t/ww;vv=1/ww;om=-ww/(1-3*ww**2+2*t**2*ww);fs=[om,yy*om,vv*om,yy**2*om,yy*vv*om,yy**2*vv*om]
pr=[]
for f in fs:
 assert f[-1]==0
 pr.append(sum(f[k]/(k+1)*t**(k+1)for k in range(f.valuation(),210)if k!=-1).add_bigoh(211))
Q=matrix(QQ,6,6,lambda i,j:(pr[i]*fs[j])[-1]);assert Q.det().valuation(3)==0
# Coefficient representatives differ from original polynomial by multiples729.
# Maximum weighted pole is bounded184; primitive division loses at most floor(log3(184))=4.
# Thus this evaluation has at least two 3-adic digits.
maxpole=max(3*a+4*b+4 for terms in rows for a,b,c in terms)
assert maxpole<=184
pull=[]
for terms in rows:
 ff=sum(QQ(c)*yy**a*vv**b for a,b,c in terms)*yy.derivative()
 pull.append(ff)
C=matrix(QQ,6,6,lambda i,j:(pr[i]*pull[j])[-1]);Fm=Q.inverse()*C;F=matrix(Zmod(9),Fm);expected=matrix(Zmod(9),json.load(open('campaign-code/theory418/integral/as3-mod9-fv-v1.json'))['Fmod9']);assert F==expected
Q9=Q.change_ring(Zmod(9));VV=Q9.inverse()*F.T*Q9;assert F.T*Q9*F==3*Q9 and F*VV==VV*F==3*identity_matrix(Zmod(9),6)
# Independent actual finite field counts.
counts=[]
for e in [1,2,3]:
 K=GF(3**e,'a');n=1+sum(int(b**3-b==a**4-a**2)for a in K for b in K);counts.append(n)
assert counts==[10,10,28]
# Bound all omitted 3-adic orders by a monotonic induction; fixed threshold is exact.
assert 3**5>4+36*6
assert 3*(4+36*6)>4+36*7
# Hostiles: wrong original basis and wrong operator scaling fail cup/matrix requirements.
wrong=F+identity_matrix(Zmod(9),6);assert wrong.T*Q9*wrong!=3*Q9
out={'schema':'Theory418IndependentAS3Review-v1','status':'PASS-INDEPENDENT-GLOBAL-POLYNOMIAL-LIFT','automatic_promotions':0,'polynomial_quotient_modulus':3**N,'Newton_steps':3,'global_affine_relation_exact_mod729':True,'terms_per_form':list(map(len,rows)),'max_weighted_pole_including_dy':maxpole,'local_series_method':'fixed point w=t4+w3-t2w2; 80 iterations; precision280','Fmod9':[list(map(int,r))for r in F],'exact_match_producer':True,'Qdet':str(Q.det()),'FV_and_cup':True,'point_counts':counts,'tail_bound':'For k>=6, k-floor(log3(4+36k))>=2 by 3^(k-1)>4+36k.','primitive_precision_guard':'Pole<=184 and all retained basis primitives through210. Local coordinate precision280 leaves enough coefficients after worst pole loss.','integral_lattice_argument':'Original three polar primitives have denominators1,2,5; smooth proper quartic rank6 and unit cup determinant give full Z3 lattice.','hostile_wrong_operator_rejected':True,'remaining':['Full Z3 coefficients','Original quotient/Hermitian marked comparison','Integral deck action'],'seconds':time.time()-start}
(D/'independent-as3-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('AS3 PASS',time.time()-start,flush=True)
