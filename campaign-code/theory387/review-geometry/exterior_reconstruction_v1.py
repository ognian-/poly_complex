from sage.all import *
from pathlib import Path
from itertools import combinations, combinations_with_replacement,product
import gzip,json,time
P=Path(__file__).parent;t0=time.time();d=json.loads(gzip.decompress((P.parent/'geometry/CM11-A3-411-certificate-v1.json.gz').read_bytes()))
K=CyclotomicField(11);z=K.gen();J=matrix(ZZ,10,10,lambda i,j:(((z-z**-1)/11)*z**(i-j)).trace());B=J.inverse();assert B.denominator()==1 and abs(J.det())==1
M=lambda k:matrix(ZZ,10,10,lambda i,j:(z**(k+j))[i])
D=[B]+[(1+M(k))*B*(1+M(k)).transpose()-2*B for k in range(1,5)]
forms=[{(i,j):int(A[i,j])for i,j in combinations(range(10),2)if A[i,j]}for A in D]
def cross(a,b,k):
 A=B*M(k).transpose();return{(10*a+i,10*b+j):int(A[i,j])for i in range(10)for j in range(10)if A[i,j]}
def exterior(a,b):
 out={}
 for u,x in a.items():
  for v,y in b.items():
   if len(set(u+v))<len(u)+len(v):continue
   w=tuple(sorted(u+v));inversions=sum(s>r for s in u for r in v);out[w]=out.get(w,0)+((-1)**inversions)*x*y
 return {u:x for u,x in out.items()if x}
P12=[cross(0,1,k)for k in range(10)];P13=[cross(0,2,k)for k in range(10)];P23=[cross(1,2,k)for k in range(10)]
cols=[exterior(exterior(a,b),c)for a,b in combinations_with_replacement(forms,2)for c in P23]+[exterior(exterior(a,b),c)for a in forms for b in P12 for c in P13]
labels=[tuple(v)for v in d['labels']];ix={v:i for i,v in enumerate(labels)}
A=matrix(ZZ,21000,650,{(ix[u],j):v for j,c in enumerate(cols)for u,v in c.items()},sparse=True)
Ap=matrix(ZZ,21000,650,{(i,j):v for i,row in enumerate(d['rows'])for j,v in row},sparse=True);assert A==Ap
W=matrix(ZZ,d['right_inverse']);M0=A[d['selected_rows'],:];assert M0*W==1
AW=A*W;assert AW==matrix(ZZ,d['ambient_split']) and AW*M0==A
weights=[]
for k in [4,1,1]:weights.append([tuple(sum((1 if j==i else -1 if j==9-i else 0)for j in u)for i in range(5))for u in combinations(range(10),k)])
count=sum(all(a[i]+b[i]+c[i]==0 for i in range(5))for a,b,c in product(*weights));assert count==340
(P/'exterior-reconstruction-v1.json').write_text(json.dumps(dict(all_650_ordinary_columns_independently_rebuilt=True,all_21000_rows_equal=True,integer_right_inverse_checked=True,full_reconstruction_identity=True,weight_count=340,primitive_integral_column_image=True,same_characteristic_zero_marking_only=True,automatic_promotions=0,seconds=time.time()-t0),indent=2));print('PASS',time.time()-t0)
