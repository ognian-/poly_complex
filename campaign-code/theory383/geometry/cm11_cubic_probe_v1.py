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
e=[ext(M)for M in D];labels=list(itertools.combinations_with_replacement(range(5),3));cols=[wedge(wedge(e[i],e[j]),e[k])for i,j,k in labels];out={'A_cubic':smith(cols,10,6),'actual_divisor_matrices':[[list(map(int,r))for r in M.rows()]for M in D],'labels':labels}
print('A',out['A_cubic']['smith'],flush=True)
# First mixed (4,2) block on A^2: D_left^2 D_right and Poincare^2 D_left.
Z=zero_matrix(ZZ,10);L=[ext(block_matrix([[M,Z],[Z,Z]]))for M in D];R=[ext(block_matrix([[Z,Z],[Z,M]]))for M in D];Q=[]
for k in range(10):
 T=mul(z**k);Q.append(ext(block_matrix([[Z,B*T.transpose()],[T*B,Z]])))
cols=[wedge(wedge(L[i],L[j]),R[k])for i,j in itertools.combinations_with_replacement(range(5),2)for k in range(5)]
cols += [wedge(wedge(Q[i],Q[j]),L[k])for i,j in itertools.combinations_with_replacement(range(10),2)for k in range(5)]
rows=[I+tuple(10+j for j in J)for I in itertools.combinations(range(10),4)for J in itertools.combinations(range(10),2)]
M=matrix(ZZ,len(rows),len(cols),lambda i,j:cols[j].get(rows[i],0));print('block',M.dimensions(),flush=True)
T=M.smith_form(transformation=False);sf=[int(abs(T[i,i]))for i in range(min(T.dimensions()))if T[i,i]]
out['square_4_2']=dict(shape=list(M.dimensions()),rank=len(sf),smith=sf);out['automatic_promotions']=0
(P/'cm11-cubic-probe-v1.json').write_text(json.dumps(out,indent=2));print('square',len(sf),{d:sf.count(d)for d in set(sf)},flush=True)
