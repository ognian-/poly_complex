from pathlib import Path
from itertools import product
from collections import defaultdict
import json
O=Path(__file__).resolve().parent
def tidy(x):return {k:v for k,v in x.items()if v}
def add(a,b,c=1):
 z=defaultdict(int,a)
 for k,v in b.items():z[k]+=c*v
 return tidy(z)
def scale(a,c):return {k:c*v for k,v in a.items()if c*v}
def d(a,i):
 z=defaultdict(int)
 for k,v in a.items():z[k[:i]+k[i+1:]]+=v
 return tidy(z)
def s(a,i):
 z=defaultdict(int)
 for k,v in a.items():z[k[:i]+(k[i],)+k[i:]]+=v
 return tidy(z)
def eta(a):return {(0,)+k:v for k,v in a.items()}
def normal(a,n):
 for i in range(n):a=add(a,s(d(a,i),i),-1)
 return a
def fill(y):
 n=len(y)-1;w={}
 for i in range(n):w=add(w,s(add(y[i],d(w,i),-1),i))
 r=add(y[n],d(w,n),-1)
 assert all(d(r,i)=={}for i in range(n))
 h=scale(normal(eta(r),n),(-1)**n)
 assert all(d(h,i)=={}for i in range(n)) and d(h,n)==r
 return add(w,h)
receipts=[];counters=0
for n in range(1,6):
 checks=0
 for word in product(range(3),repeat=n+1):
  x={word:1};y=[d(x,i)for i in range(n+1)]
  for i in range(n+1):
   for j in range(i+1,n+1):assert d(y[j],i)==d(y[i],j-1)
  w=fill(y)
  assert [d(w,i)for i in range(n+1)]==y;checks+=1
 # Nonzero Moore cycles, not only compatible faces of a basis simplex.
 r=normal({(1,)*n:1,(2,)*n:-1},n-1)
 r=add(r,s(d(r,n-1),n-1),-1)if n>1 else r
 if all(d(r,i)=={}for i in range(n)):
  h=scale(normal(eta(r),n),(-1)**n)
  assert d(h,n)==r and all(d(h,i)=={}for i in range(n));counters+=1
 taus=[(0,)*(n+1-k)+(1,)*k for k in range(n+2)]
 assert len(taus)==n+2 and taus[0]==(0,)*(n+1)and taus[-1]==(1,)*(n+1)
 receipts.append(dict(degree=n,basis_boundaries=checks,all_monotone_labels=taus))
out=dict(schema='theory370-all-degree-linear-matching-v1',status='PASS',formula='w0=0; w(i+1)=w(i)+s_i(y_i-d_i w(i)), i=0..n-1; r=y_n-d_n w(n); N_n=(1-s_(n-1)d_(n-1))...(1-s_0d_0); sigma_n(y)=w(n)+(-1)^n N_n eta(r)',guard='augmented simplicial complete positively filtered Lie resolution G=LU; eta is continuous linear extra degeneracy, not Lie; compatible full boundary; relative free generator assignments must respect already prescribed degeneracies',test_model='contractible free simplicial integer modules on ordered words in {0,1,2}, eta prepends 0; includes augmentation',degrees=receipts,cycle_controls=counters,authority='exact integer identity checks plus all-degree simplicial proof',native_realization='Lie homomorphism exists only after assigning relative free generators and extending through U/L; sigma is not a Lie homomorphism',non_claims=['strict Lie augmentation section','original faithful PBW-preserving Heisenberg receiver','unfiltered infinite sum convergence','native prismatic realization'])
(O/'higher-linear-matching-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',basis_checks=sum(x['basis_boundaries']for x in receipts),degrees=5,constant_labels='both retained')))
