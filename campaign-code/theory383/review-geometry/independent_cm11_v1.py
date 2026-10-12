from sage.all import *
from itertools import combinations,combinations_with_replacement
from pathlib import Path
import json,time,hashlib
P=Path(__file__).parent
start=time.time();K=CyclotomicField(11);z=K.gen();alpha=(z-1/z)/11
J=matrix(ZZ,10,lambda i,j:(alpha*z**(i-j)).trace());B=J.inverse().change_ring(ZZ)
def mult(q):return matrix(ZZ,[list(q*z**j)+[0]*(10-len(list(q*z**j)))for j in range(10)]).transpose()
Ds=[B]+[mult(1+z**i)*B*mult(1+z**i).transpose()-2*B for i in range(1,5)]
# Independent exterior product by adjoining each exterior coordinate sequentially.
def form(M,offset=0):return {tuple(offset+i for i in I):ZZ(M[I[0],I[1]])for I in combinations(range(M.nrows()),2)if M[I[0],I[1]]}
def wedge(F,G):
 out={}
 for I,a in F.items():
  for J,b in G.items():
   cur=list(I);v=a*b
   for j in J:
    if j in cur:v=0;break
    v*=(-1)**sum(i>j for i in cur);cur.append(j);cur.sort()
   if v:out[tuple(cur)]=out.get(tuple(cur),0)+v
 return {I:v for I,v in out.items()if v}
fs=list(map(form,Ds));cols=[wedge(wedge(fs[i],fs[j]),fs[k])for i,j,k in combinations_with_replacement(range(5),3)]
rows=list(combinations(range(10),6));M=matrix(ZZ,[[F.get(I,0)for F in cols]for I in rows]);baseline=json.loads((P.parent/'geometry/cm11-cubic-probe-v1.json').read_text());assert M==matrix(ZZ,baseline['A_cubic']['matrix'])
D=M.transpose().smith_form(transformation=False);diag=[abs(int(D[i,i]))for i in range(min(D.dimensions()))if D[i,i]];assert diag==[1]*10
out={'schema':'Theory383IndependentGeometryCM11-v1','A_cubic':{'shape':list(M.dimensions()),'smith':diag,'entrywise_primary_matrix_agreement':True}}
print('A reconstructed',time.time()-start,flush=True)
# Poincare off-diagonal coefficients, built directly without block matrices.
qs=[]
for k in range(10):
 Q=B*mult(z**k).transpose();qs.append({(i,10+j):Q[i,j]for i in range(10)for j in range(10)if Q[i,j]})
cols=[wedge(wedge(fs[i],fs[j]),Q)for i,j in combinations_with_replacement(range(5),2)for Q in qs]
rows=[I+(10+j,)for I in combinations(range(10),5)for j in range(10)]
M=matrix(ZZ,[[F.get(I,0)for F in cols]for I in rows]);D=M.transpose().smith_form(transformation=False);diag=[abs(int(D[i,i]))for i in range(min(D.dimensions()))if D[i,i]];assert diag==[1]*60
out['A2_5_1']={'shape':list(M.dimensions()),'smith':diag,'integer_transpose_smith':True};out['elapsed_seconds']=time.time()-start;out['status']='PASS';out['automatic_promotions']=0
(P/'independent-cm11-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)
