"""Changed Hermitian F4 receiver advisory: literal census and integral Gram block."""
from pathlib import Path
from itertools import combinations,product
import json,hashlib
from sage.all import matrix,ZZ,QQ
D=Path(__file__).resolve().parent
M=[[0]*4 for _ in range(4)]
for a in range(4):
 for b in range(4):
  r=0;x=a;y=b
  while y:
   if y&1:r^=x
   y>>=1;x<<=1
   if x&4:x^=7
  M[a][b]=r
bar=[M[x][x]for x in range(4)];inv=[0,1,3,2]
def hp(u,v):
 r=0
 for x,y in zip(u,v):r^=M[x][bar[y]]
 return r
def rank(rows):
 a=[list(r)for r in rows];k=0
 for j in range(6):
  i=next((i for i in range(k,len(a))if a[i][j]),None)
  if i is None:continue
  a[k],a[i]=a[i],a[k]
  a[k]=[M[x][inv[a[k][j]]]for x in a[k]]
  for i in range(k+1,len(a)):
   if a[i][j]:
    c=a[i][j];a[i]=[x^M[c][y]for x,y in zip(a[i],a[k])]
  k+=1
 return k
def intersect(A,B):return (1-(-2)**(6-rank(A+B)))//3
planes=[];total=0;charts=[]
for piv in combinations(range(6),3):
 free=[(i,j)for i in range(3)for j in range(piv[i]+1,6)if j not in piv]
 ct=0;hit=0
 for coeff in product(range(4),repeat=len(free)):
  total+=1;ct+=1
  A=[[int(j==piv[i])for j in range(6)]for i in range(3)]
  for (i,j),x in zip(free,coeff):A[i][j]=x
  if any(sum(bool(x)for x in u)%2 for u in A):continue
  if any(hp(A[i],A[j])for i in range(3)for j in range(i+1,3)):continue
  assert all(hp(u,v)==0 for u in A for v in A)
  planes.append(A);hit+=1
 charts.append({'pivots':piv,'points':ct,'contained_planes':hit})
print('census',total,len(planes),flush=True)
p=101;basis=[];indexes=[];B=[];bi=[]
for ix,A in enumerate(planes):
 v=[intersect(A,C)%p for C in basis]
 w=[sum(z*y for z,y in zip(row,v))%p for row in bi]
 s=(3-sum(z*y for z,y in zip(v,w)))%p
 if not s:continue
 si=pow(s,-1,p);n=len(basis)
 bi=[[((bi[i][j]if i<n and j<n else 0)+((w[i]if i<n else -1)*(w[j]if j<n else -1)*si))%p for j in range(n+1)]for i in range(n+1)]
 basis.append(A);indexes.append(ix)
 if len(basis)==23:break
G=matrix(ZZ,[[intersect(A,B)for B in basis]for A in basis]);det=int(G.det())
assert G.rank()==23 and det%p
assert total==376805 and len(planes)==891
out=dict(schema='Theory359ActualHermitianCubicFourfoldCensus-v1',receiver='sum Zi^3=0 in P5 over F4, q=2,r=3, dimension4',field='F2[a]/(a^2+a+1), bitencoding0,1,a,a+1; involution square',complete_grassmannian_points=total,literal_isotropic_plane_count=len(planes),rref_charts=charts,literal_planes=planes,chosen_gram_indices=indexes,integral_intersection_gram=[list(map(int,row))for row in G.rows()],gram_rank=int(G.rank()),gram_determinant=det,gram_determinant_factorization=str(ZZ(det).factor()),integer_block_elementary_divisors=list(map(int,G.elementary_divisors())),selection_prime=p,source_intersection_formula='(1-(-q)^dim(vector intersection))/(q+1)',guards=['Actual F4 Hermitian receiver, not characteristic-zero cubic','Rank23 block is not full-lattice saturation','Selected-block Smith factors are not full891generator-matrix factors','Middle Betti upper23 and clean-intersection formula require source root adjudication'],automatic_promotions=0)
(D/'hermitian-fourfold.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('rank',out['gram_rank'],'det',det,out['gram_determinant_factorization'],'ed',out['integer_block_elementary_divisors'],flush=True)
