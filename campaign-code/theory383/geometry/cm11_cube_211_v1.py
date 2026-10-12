from sage.all import *
import itertools,json,pathlib,sys
P=pathlib.Path(__file__).parent
K=CyclotomicField(11);z=K.gen();a=(z-z**-1)/11
J=matrix(ZZ,10,10,lambda i,j:(a*z**(i-j)).trace());B=J.inverse().change_ring(ZZ)
def mul(a):return matrix(ZZ,10,10,lambda i,j:(a*z**j).list()[i]if i<len((a*z**j).list())else 0)
D=[B]+[mul(1+z**k)*B*mul(1+z**k).transpose()-2*B for k in range(1,5)]
def ext(M):return{(i,j):int(M[i,j])for i in range(M.nrows())for j in range(i+1,M.nrows())if M[i,j]}
def wedge(a,b):
 out={}
 for I,x in a.items():
  for J,y in b.items():
   if set(I)&set(J):continue
   s=(-1)**sum(i>j for i in I for j in J);T=tuple(sorted(I+J));out[T]=out.get(T,0)+s*x*y
 return{k:v for k,v in out.items()if v}
def smith(cols,n,d):
 rows=list(itertools.combinations(range(n),d));M=matrix(ZZ,len(rows),len(cols),lambda i,j:cols[j].get(rows[i],0));T=M.smith_form(transformation=False);sf=[int(abs(T[i,i]))for i in range(min(T.dimensions()))if T[i,i]]
 return dict(shape=list(M.dimensions()),rank=len(sf),smith=sf,matrix=[list(map(int,r))for r in M.rows()])

Z=zero_matrix(ZZ,10)
L=[ext(block_matrix([[M,Z,Z],[Z,Z,Z],[Z,Z,Z]]))for M in D]
def cross(i,j,k):
 R=mul(z**k);blocks=[[matrix(Z)for q in range(3)]for p in range(3)];blocks[i][j]=B*R.transpose();blocks[j][i]=R*B;return ext(block_matrix(blocks))
P12=[cross(0,1,k)for k in range(10)];P13=[cross(0,2,k)for k in range(10)];P23=[cross(1,2,k)for k in range(10)]
cols=[wedge(d,p)for d in L for p in P23]+[wedge(a,b)for a in P12 for b in P13]
rows=[I+(10+j,20+k)for I in itertools.combinations(range(10),2)for j in range(10)for k in range(10)]
M=matrix(ZZ,len(rows),len(cols),lambda i,j:cols[j].get(rows[i],0));print('cube211',M.dimensions(),flush=True)
T=M.smith_form(transformation=False);sf=[int(abs(T[i,i]))for i in range(min(T.dimensions()))if T[i,i]]
out=dict(power=3,codimension=2,kunneth=[2,1,1],shape=list(M.dimensions()),rank=len(sf),smith=sf,actual_divisor_products=True,automatic_promotions=0)
(P/'cm11-cube-211-probe-v1.json').write_text(json.dumps(out,indent=2));print('PASS',len(sf),{d:sf.count(d)for d in set(sf)},flush=True)
