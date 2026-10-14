from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent; start=time.time()
K=GF(729,'a'); g=K.multiplicative_generator(); c=g**13
M=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]])*matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]])
L=diagonal_matrix(K,[1,g**26,1]); P=[diagonal_matrix(K,[g**(182*i),g**(52*j),1]) for i in range(4) for j in range(14)];Q=[diagonal_matrix(K,[g**(52*i),g**(104*j),1]) for i in range(14) for j in range(7)]
R=PolynomialRing(K,names=('x','y'));x,y=R.gens(); U1=PolynomialRing(K,'s');s=U1.gen();cache={}
def fixed(A,p):
 key=(p,)+tuple(A.list()[i]/next(v for v in A.list() if v) for i in range(9))
 if key in cache:return cache[key]
 A=matrix(K,3,3,key[1:]); w=A*vector(R,[x**p,y**p,1]); I=R.ideal([w[0]-x*w[2],w[1]-y*w[2],x**28+y**28+1]); n=I.vector_space_dimension()
 # Disjoint boundary x2=0, x1=1; univariate gcd, independent of the bivariate chart implementation.
 b=A*vector(U1,[s**p,1,0]); h=gcd([b[0]-s*b[1],b[2],s**28+1]); n+=h.degree()
 # [1:0:0] is never on Fermat28.
 assert 0<=n<=p*p+p+1
 cache[key]=p+1-n; return cache[key]
left=[M,L*M.apply_map(lambda z:z**27)];right=[L*M.apply_map(lambda z:z**3),M.apply_map(lambda z:z**81)]
rows=[]
for i,U in enumerate(left):
 for j,V in enumerate(right):
  total=sum(fixed(G*V.inverse()*H*L*U.apply_map(lambda z:z**3),3) for G in P for H in Q)
  rows.append({'left':i,'right':j,'Frob_degree':3,'trace_sum':int(total)}); print(rows[-1],flush=True)
assert [r['trace_sum'] for r in rows]==[0]*4
# One complete changed-degree component checks Frobenius-square normalization.
U=left[0];V=right[0]; inserted=L*L.apply_map(lambda z:z**3)*U.apply_map(lambda z:z**9)
total=sum(fixed(G*V.inverse()*H*inserted,9) for G in P for H in Q)
rows.append({'left':0,'right':0,'Frob_degree':9,'trace_sum':int(total)}); assert total==36
G=matrix(ZZ,[[15,-6,-6],[-6,15,-6],[-6,-6,15]]); assert G.det()==1323
out={'status':'PASS','rows':rows,'unique_fixed_schemes':len(cache),'whole_degree':int(G.det()),'all_entries_dependent_on_inherited_circulant_receiver':True,'scope':'one complete offdiagonal pair with four component sums, one independent square component; other two pairs inspected but not recomputed','elapsed_seconds':time.time()-start,'automatic_promotions':0}
(D/'weighted-trace-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
