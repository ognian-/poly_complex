from sage.all import *
from pathlib import Path
import json,numpy as np,time
D=Path(__file__).parent;t0=time.time();p=191;d=next(a for a in range(2,p)if kronecker(a,p)==-1);F=GF(p);R=PolynomialRing(F,'a');a=R.gen();K=GF(p*p,'a',modulus=a*a-d);a=K.gen();gg=K.multiplicative_generator();vv=list(gg._vector_());g0,g1=map(int,vv)
# Integer paired coordinates in Fp², exact int64 operations.
N=p*p;X=np.arange(N,dtype=np.int64)%p;Y=np.arange(N,dtype=np.int64)//p
char=np.full(N,-1,dtype=np.int64);u,v=1,0
for j in range(N-1):char[u+p*v]=j%19;u,v=(u*g0+d*v*g1)%p,(u*g1+v*g0)%p
assert (u,v)==(1,0) and np.count_nonzero(char<0)==1
rel=int(discrete_log(F(gg**(p+1)),F.multiplicative_generator()))%19
c1=np.full(p,-1,dtype=np.int64);u=1;g=int(F.multiplicative_generator())
for j in range(p-1):c1[u]=j%19;u=u*g%p
# B=x(1-x)^18.
def mul(U,V,W,Z):return ((U*W+d*V*Z)%p,(U*Z+V*W)%p)
b0,b1=X.copy(),Y.copy();h0,h1=(1-X)%p,(-Y)%p
for j in range(18):b0,b1=mul(b0,b1,h0,h1)
E=CyclotomicField(19);z=E.gen();rows=[]
for lam in range(2,p):
 f0,f1=mul(b0,b1,(1-lam*X)%p,(-lam*Y)%p);codes=char[f0+p*f1];cnt=np.bincount(codes[codes>=0],minlength=19)
 cnt1=[0]*19
 for t in range(p):
  yy=t*pow(1-t,18,p)*(1-lam*t)%p
  if yy:cnt1[int(c1[yy])]+=1
 tr=-sum(ZZ(cnt1[j])*z**j for j in range(19));tr2=-sum(ZZ(int(cnt[j]))*z**(rel*j)for j in range(19));det=(tr*tr-tr2)/2;ratio=tr*tr/det;disc=tr*tr-4*det
 integ=bool(ratio.is_integral());square=bool(disc.is_square()) if integ else None
 rows.append({'lambda':lam,'trace':str(tr),'determinant':str(det),'ratio_integral':integ,'disc_square_if_ratio_integral':square,'ratio_denominator':int(ratio.denominator()),'F191_counts':cnt1,'F191_squared_counts':list(map(int,cnt))})
 if lam%30==0:print('lambda',lam,'elapsed',time.time()-t0,flush=True)
passres=[r['lambda']for r in rows if r['ratio_integral']]
# Need disc square for all nonintegral ratios to establish E eigenline absence; finite-extension argument requires both.
for r in rows:
 tr=E(r['trace']);det=E(r['determinant']);r['disc_square']=bool((tr*tr-4*det).is_square());r['specified_rank_one_excluded']=not r['disc_square'] and not r['ratio_integral']
(D/'CM19-all-residue-output-v1.json').write_text(json.dumps({'schema':'Theory410CM19AllGoodResidueProbe-v1','prime':p,'all_good_F191_lambdas':189,'rows':rows,'ratio_integral_residues':passres,'excluded_residue_count':sum(r['specified_rank_one_excluded']for r in rows),'source_mechanism':'Frobenius character and integral eigenvalue-ratio obstruction on actual four-branch CM19 donor family','scope':'At each displayed good prime specialization, excludes a characteristiczero donor withthatreduction onlywhenboth conditionshold. No classificationofallalgebraiclambda: residueextensionsandbadreductionremain.','automatic_promotions':0,'elapsed':time.time()-t0},indent=2)+'\n')
print('PASS completed189allresidue census; integralratios',passres,'excluded',sum(r['specified_rank_one_excluded']for r in rows),time.time()-t0)
