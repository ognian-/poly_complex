from sage.all import *
from pathlib import Path
import json,numpy as np,time,math
D=Path(__file__).parent;start=time.time();E=CyclotomicField(19);z=E.gen()
def census(p):
 d=next(a for a in range(2,p)if kronecker(a,p)==-1);F=GF(p);R=PolynomialRing(F,'a');a=R.gen();K=GF(p*p,'a',modulus=a*a-d);gg=K.multiplicative_generator();g0,g1=map(int,gg._vector_());N=p*p;X=np.arange(N,dtype=np.int64)%p;Y=np.arange(N,dtype=np.int64)//p
 char=np.full(N,-1,dtype=np.int64);u,v=1,0
 for j in range(N-1):char[u+p*v]=j%19;u,v=(u*g0+d*v*g1)%p,(u*g1+v*g0)%p
 assert (u,v)==(1,0) and np.count_nonzero(char<0)==1
 rel=int(discrete_log(F(gg**(p+1)),F.multiplicative_generator()))%19;c1=np.full(p,-1,dtype=np.int64);u=1;g=int(F.multiplicative_generator())
 for j in range(p-1):c1[u]=j%19;u=u*g%p
 def mul(U,V,W,Z):return ((U*W+d*V*Z)%p,(U*Z+V*W)%p)
 b0,b1=X.copy(),Y.copy();h0,h1=(1-X)%p,(-Y)%p
 for j in range(18):b0,b1=mul(b0,b1,h0,h1)
 rows=[]
 for lam in range(2,p):
  f0,f1=mul(b0,b1,(1-lam*X)%p,(-lam*Y)%p);codes=char[f0+p*f1];cnt=np.bincount(codes[codes>=0],minlength=19);cnt1=[0]*19
  for t in range(p):
   yy=t*pow(1-t,18,p)*(1-lam*t)%p
   if yy:cnt1[int(c1[yy])]+=1
  tr=-sum(ZZ(cnt1[j])*z**j for j in range(19));tr2=-sum(ZZ(int(cnt[j]))*z**(rel*j)for j in range(19));det=(tr*tr-tr2)/2;ratio=tr*tr/det;disc=tr*tr-4*det
  # Both separate conditions retained; nonintegrality alone does not remove rational eigenline.
  integ=bool(ratio.is_integral());sq=bool(disc.is_square())
  rows.append({'lambda':lam,'trace':str(tr),'determinant':str(det),'ratio_integral':integ,'disc_square':sq,'excluded':not sq and not integ,'Fp_counts':cnt1,'Fp2_counts':list(map(int,cnt))})
 out={'prime':p,'rows':rows,'unexcluded_residues':[r['lambda']for r in rows if not r['excluded']],'norm_character_relabelling':rel};print('census',p,out['unexcluded_residues'],'elapsed',time.time()-start,flush=True);return out
new=[census(p)for p in [229,419,457]]
old=json.load(open('campaign-code/theory410/geometry/CM19-all-residue-output-v1.json'))
sets={191:set(r['lambda']for r in old['rows']if not r['specified_rank_one_excluded'])};sets.update({d['prime']:set(d['unexcluded_residues'])for d in new})
H=500;counts={'total':0,'excluded':0,'survivors':0};survivors=[];first={p:0 for p in sets}
for b in range(1,H+1):
 for a in range(-H,H+1):
  if math.gcd(a,b)!=1 or a in[0,b]:continue
  counts['total']+=1;witness=None
  for p,ss in sets.items():
   if (a*b*(a-b))%p==0:continue # bad reduction must never be treated as lambda0/1 usable data
   lam=(a*pow(b,-1,p))%p
   if lam not in ss:witness=p;break
  if witness:counts['excluded']+=1;first[witness]+=1
  else:survivors.append([a,b])
counts['survivors']=len(survivors)
# Existing explicit harmonic CM type failure is an input, not a new exclusion credit.
out={'schema':'Theory411CM19MultiplaceRationalDonorFilter-v1','family':'y^19=x(1-x)^18(1-lambda*x), same original donor family','new_censuses':new,'inherited_prime191':'campaign-code/theory410/geometry/CM19-all-residue-output-v1.json','rational_height_bound':H,'height_convention':'gcd(a,b)=1,1<=b<=H,abs(a)<=H,lambda=a/b !=0,1','counts':counts,'first_excluding_prime_counts':first,'survivors':survivors,'good_reduction_guard':'p does not divide a*b*(a-b), p=1 mod19','proof':'For each qualifying good prime, an E-linear rank-one characteristiczero factor forces a split quadratic Frobenius polynomial after some finite extension. A nonsquare discriminant blocks an E-rational eigenline and nonintegral trace^2/determinant blocks a root-of-unity eigenvalue ratio. The exact bounded rational enumeration retains bad primes and combines only proved exclusions.','hostile':'Bad reduction lambda=0,1 or denominator0 is skipped; nonintegrality without nonsquare test is not used; harmonic survivor is not declared new donor.','remaining':'Beyond height500, algebraic lambda with higher residue degree, different families, field/CM type/polarization and actual six mixed CH2 supports; no universal exclusion.','automatic_promotions':0,'seconds':time.time()-start}
(D/'CM19-multiplace-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',counts,'survivors',survivors,flush=True)
