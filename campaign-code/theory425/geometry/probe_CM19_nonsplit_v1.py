from sage.all import *
from pathlib import Path
import numpy as np,json,time
D=Path(__file__).parent;start=time.time();p=37;q=p*p;N=q*q;K=GF(N,'a');a=K.gen();assert a.multiplicative_order()==N-1
mod=list(map(int,K.modulus().list()[:-1]));exp=np.zeros(N-1,dtype=np.int64);logs=np.full(N,-1,dtype=np.int64);u=[1,0,0,0]
for j in range(N-1):
 code=u[0]+p*u[1]+p*p*u[2]+p**3*u[3];exp[j]=code;logs[code]=j;last=u[-1];u=[(-last*mod[0])%p,(u[0]-last*mod[1])%p,(u[1]-last*mod[2])%p,(u[2]-last*mod[3])%p]
assert u==[1,0,0,0] and np.count_nonzero(logs<0)==1
print('tables',N,time.time()-start,flush=True)
def add_const(c,constant):
 # c+constant where constant lies in prime field.
 return c-c%p+(c%p+constant)%p
def scale(c,s):
 out=np.zeros_like(c)
 for k in range(4):out+=((c//p**k)%p*s%p)*p**k
 return out
def plus(c,d):
 out=np.zeros_like(c)
 for k in range(4):out+=(((c//p**k)%p+(d//p**k)%p)%p)*p**k
 return out
def one_minus(c):return add_const(scale(c,-1),1)
def times(c,d):
 lc,ld=logs[c],logs[d];res=exp[(lc+ld)%(N-1)];return np.where((c==0)|(d==0),0,res)
sub=np.concatenate((np.array([0],dtype=np.int64),exp[np.arange(q-1,dtype=np.int64)*(q+1)]));allx=np.arange(N,dtype=np.int64)
E=CyclotomicField(19);z=E.gen();rows=[]
def sums(lam,X,extension):
 A=one_minus(X);B=one_minus(times(X,np.full_like(X,lam)));valid=(X!=0)&(A!=0)&(B!=0)
 exponent=(logs[X[valid]]+18*logs[A[valid]]+logs[B[valid]])%(N-1)
 if extension==1:
  assert np.all(exponent%(q+1)==0);exponent=exponent//(q+1)
 counts=np.bincount(exponent%19,minlength=19);tr=-sum(ZZ(int(counts[j]))*z**j for j in range(19));return counts,tr
for b,c in [(-3,8),(-1,6),(1,6),(3,8)]:
 assert kronecker(b*b-4*c,p)==-1
 polynomial=plus(plus(times(sub,sub),scale(sub,b)),np.full_like(sub,c));roots=sub[polynomial==0];assert len(roots)==2
 for lam0 in roots:
  lam=int(lam0);cnt,tr=sums(lam,sub,1);cnt2,tr2=sums(lam,allx,2);det=(tr*tr-tr2)/2;assert det!=0
  ratio=tr*tr/det;disc=tr*tr-4*det;integ=bool(ratio.is_integral());square=bool(disc.is_square());excluded=not integ and not square
  rows.append(dict(polynomial=[c,b,1],residue_characteristic=p,residue_degree=2,q=q,lambda_code=lam,lambda_vector=[(lam//p**k)%p for k in range(4)],trace=str(tr),determinant=str(det),trace2_over_determinant_integral=integ,discriminant_square=square,specified_E_line_excluded=excluded,Fq_character_counts=list(map(int,cnt)),Fq2_character_counts=list(map(int,cnt2))))
  print('donor',b,c,lam,excluded,time.time()-start,flush=True)
out=dict(schema='Theory425CM19NonsplitQuadraticDonors-v1',status='PASS',field_modulus=list(map(int,K.modulus().list())),primitive_generator='a',rows=rows,excluded_polynomials=sorted({tuple(r['polynomial'])for r in rows if r['specified_E_line_excluded']}),norm_character_compatibility='Base generator h=a^(q+1); chi_q(h)=zeta19 and chi_q2(a)=zeta19, so chi_q2=chi_q o Norm. Both degree2 residue embeddings retained.',proof='At each good residue degree2 place, q=1369 is1mod19. The two-dimensional E-character Frobenius polynomial has displayed trace/determinant from exact character counts. Nonsquare discriminant excludes an E-rational eigenline; nonintegral trace²/determinant excludes a root-of-unity eigenvalue ratio. Both together prevent a specified E-linear rank-one factor after every finite extension.',hostile='All zero branch values are removed from multiplicative characters; lambda0,1 and characteristic19 excluded. A nonsplit coefficient place is not mislabelled a degree1 place, and a nonsquare discriminant alone is not enough.',guard='Only four retained quadratic donors and these actual degree2 places; unrestricted algebraic lambda, other correspondences and requested marking/polarization remain open.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'CM19-nonsplit-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',time.time()-start,flush=True)
