from pathlib import Path
from itertools import product
from collections import Counter
from sage.all import matrix,vector,ZZ
import json,gzip
D=Path(__file__).parent;e=(0,0,0)
def mul(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def bd(g,h,k):
 out=Counter()
 for p,c in [((h,k),1),((mul(g,h),k),-1),((g,mul(h,k)),1),((g,h),-1)]:
  if e not in p:out[p]+=c
 return{p:c for p,c in out.items()if c}
def ori(g,h,k):return -(g[0]*h[2]*k[1]+g[0]*(g[0]-1)//2*h[1]*k[1])
E=[g for g in product([0,1],[0,1],[-1,0,1])if g!=e];triples=list(product(E,repeat=3));cols=[bd(*t)for t in triples];pairs=sorted(set().union(*(set(c)for c in cols)));idx={p:i for i,p in enumerate(pairs)}
A=matrix(ZZ,len(pairs)+1,len(triples),{(idx[p],j):c for j,col in enumerate(cols)for p,c in col.items()}|{(len(pairs),j):ori(*t)for j,t in enumerate(triples)if ori(*t)},sparse=True);v=vector(ZZ,[0]*len(pairs)+[1]);print('solve',A.dimensions(),flush=True)
# An exact integral row-module solve retains denominator-one certification.
H=A.transpose().row_module();assert v in H
co=H.coordinate_vector(v);B=H.basis_matrix();assert co*B==v
# solve_right returns rational; use Smith unimodular solve to enforce Z.
S,U,V=A.smith_form();q=U*v;z=vector(ZZ,A.ncols())
for i,d in enumerate(S.diagonal()):
 if d:assert q[i]%d==0;z[i]=q[i]//d
 else:assert q[i]==0
c=V*z;assert A*c==v
cycle=[{'triple':t,'coefficient':int(a)}for t,a in zip(triples,c)if a];print('cycle support',len(cycle),flush=True)
# Transport actual cycle under lattice monodromy; pairing unchanged because delta(-B).
def phi(g):return(g[0]+g[1],g[1],g[2]+g[1]*(g[1]+1)//2)
push=[{'triple':[phi(g)for g in row['triple']],'coefficient':row['coefficient']}for row in cycle];dd=Counter()
for row in push:
 for p,a in bd(*row['triple']).items():dd[p]+=a*row['coefficient']
assert not any(dd.values());pair=sum(r['coefficient']*ori(*r['triple'])for r in push);assert pair==1
out={'schema':'Theory388HeisenbergFundamentalCycle-v1','group':'integral Heisenberg (x,y,z)*(a,b,c)=(x+a,y+b,z+c+xb)','normalized_bar_cycle':cycle,'boundary_zero':True,'minus_c_pairing':1,'monodromy_pushforward_cycle':push,'pushed_pairing':pair,'orientation':'Pairing with -c equals+1, matching positive central orientation. H3 of compact oriented Heisenberg nilmanifold is Z; hence cycle fundamental.','mapping_torus_correction':'Use minusB from Theory387; phi*(-c)-(-c)=d(-B). Since boundary cycle=0 pairing difference=0 checked directly.','original_work2_loop_map':'pi1(originalX3)=Z4. If axes0,1 map to A=(1,0,0),B=(0,1,0), attaching commutator maps C=(0,0,1), hence no extension. Restricted axes0,2 map A,C and commute; it extends to subgroupZ2 but H3 image0.','positive_metric_obstruction':'For M=[[1,1],[0,1]], symmetric G=[[a,b],[b,c]] has M^TGM-G=[[0,a],[a,a+2b]]. Invariance forces a=b=0; no positive definite invariantG.','automatic_promotions':0}
(D/'heisenberg-cycle-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0))
