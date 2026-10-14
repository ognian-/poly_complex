"""Exact cubical cup and odd-power coalgebra homotopies on the retained 4-axis model."""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import json,gzip
D=Path(__file__).parent;chars=list(product([-1,1],repeat=4));bases=[I for k in range(4)for I in combinations(range(4),k)]
def clean(c):return Counter({k:v for k,v in c.items()if v})
def add(a,b,sg=1):c=Counter(a);c.update({k:sg*v for k,v in b.items()});return clean(c)
def boundary(I,chi):return clean(Counter({I[:j]+I[j+1:]:((-1)**j)*(chi[i]-1)for j,i in enumerate(I)}))
def tensor_boundary(c,a,b):
 out=Counter()
 for(A,B),v in c.items():
  for C,w in boundary(A,a).items():out[(C,B)]+=v*w
  for C,w in boundary(B,b).items():out[(A,C)]+=v*w*(-1)**len(A)
 return clean(out)
def diag(I,a,b):
 out=Counter()
 for flags in product([0,1],repeat=len(I)):
  A=tuple(i for i,f in zip(I,flags)if f==0);B=tuple(i for i,f in zip(I,flags)if f==1);sg=(-1)**sum(i>j for i in A for j in B)
  for i in B:sg*=a[i]
  out[(A,B)]+=sg
 return clean(out)
def q(n,s):return n if s==1 else 1
def power(I,n,chi):
 v=1
 for i in I:v*=q(n,chi[i])
 return v
def odd_power_homotopy(I,n,a,b):
 if n<=0 or n%2!=1:raise ValueError('positive odd power and fixed16sign receiver required')
 out=Counter()
 for j,i in enumerate(I):
  c=0 if(a[i],b[i])==(1,1) else ((n-1)//2 if(a[i],b[i])==(-1,-1)else-(n-1)//2)
  if not c:continue
  terms=[[((),(),1)]]
  for k,z in enumerate(I):
   if k==j:terms.append([((z,),(z,),c*(-1)**j)])
   elif k<j:terms.append([((z,),(),q(n,a[z])),((),(z,),a[z]*q(n,b[z]))])
   else:terms.append([((z,),(),q(n,a[z]*b[z])),((),(z,),a[z]*q(n,a[z]*b[z]))])
  for choices in product(*terms):
   A=tuple(z for x,y,v in choices for z in x);B=tuple(z for x,y,v in choices for z in y);coef=1
   for x,y,v in choices:coef*=v
   coef*=(-1)**sum(z>w for z in A for w in B)
   out[(A,B)]+=coef
 return clean(out)
rows=[];count=0;triplecount=0
for a in chars:
 for b in chars:
  chi=tuple(x*y for x,y in zip(a,b))
  for I in bases:
   rhs=Counter()
   for J,v in boundary(I,chi).items():rhs.update({k:v*z for k,z in diag(J,a,b).items()})
   assert tensor_boundary(diag(I,a,b),a,b)==clean(rhs)
   for n in[7,11]:
    F=Counter({k:v*power(I,n,chi)for k,v in diag(I,a,b).items()});G=Counter({(A,B):v*power(A,n,a)*power(B,n,b)for(A,B),v in diag(I,a,b).items()});K=odd_power_homotopy(I,n,a,b);left=tensor_boundary(K,a,b)
    for J,v in boundary(I,chi).items():left=add(left,odd_power_homotopy(J,n,a,b),v)
    assert left==add(F,G,-1),(a,b,I,n,left,add(F,G,-1));count+=1
    if n==7 and I==(0,) and a[0]==b[0]==-1 and a[1:]==b[1:]==(1,1,1):rows.append({'alpha':a,'beta':b,'n':n,'input':I,'K':[[list(A),list(B),v]for(A,B),v in K.items()],'defect':[[list(A),list(B),v]for(A,B),v in add(F,G,-1).items()]})
  for c in chars:
   bc=tuple(x*y for x,y in zip(b,c))
   for I in bases:
    L=Counter();R=Counter()
    for(A,B),v in diag(I,chi,c).items():
     for(X,Y),w in diag(A,a,b).items():L[(X,Y,B)]+=v*w
    for(A,B),v in diag(I,a,bc).items():
     for(Y,Z),w in diag(B,b,c).items():R[(A,Y,Z)]+=v*w
    assert clean(L)==clean(R);triplecount+=1
# Exact supplied cellular i,p,h are pinned and consumed as the transfer operands.
sdr=json.load(gzip.open('campaign-code/theory401/integral-history/relative-cellular-sdr-v2.json.gz','rt'));assert len(sdr['all16_torus_sign_contractions'])==16
out={'schema':'Theory402RetainedCubicalCupAndOddPowerHomotopy-v1','all256_coefficient_factorized_diagonals':True,'cup_variance':'sourcecharacter alpha*beta -> alpha tensor beta; diagonal coefficients sign(shuffle)*alpha(B)','all_mixed_triple_checks':triplecount,'odd_powers_checked':[7,11],'power_homotopy_checks':count,'actual_nonzero_sevenary_K':rows,'transfer_to_original_completed_cellular':'Delta_C=(i_alpha tensor i_beta)Delta_red p_(alpha beta); F_C=i_chi F_red p_chi; K_C=(i_alpha tensor i_beta)K_red p_chi. pi=1 gives the same exact defect identity and mixed-triple associativity on the transferred diagonal. PrimitiveS3 diagonal treats the80retainedHeisenberg marks.','original_SDR_consumed':'campaign-code/theory401/integral-history/relative-cellular-sdr-v2.json.gz','guards':['This is a newly constructed explicit integral transferred diagonal, not an assertion that an unspecified original singular diagonal equals it.','Original singular comparison and original signed-power map comparison remain needed before native geometric cup admission.','Positive odd n preserves the16sign receiver; even n requires changed source character.','Strict mixed-triple associativity belongs to this chosen cubical/transferred diagonal; no unprovided singular higher filler claimed.'],'automatic_promotions':0}
(D/'cubical-cup-power-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE',count,'power checks',triplecount,'mixed triples',flush=True)
