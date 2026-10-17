"""Full original84 residue marking and retainedmetric through the genuine CM3 product map."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json
D=Path(__file__).resolve().parent;R=D.parents[2];src=json.load(open(R/'campaign-code/theory430/root/cm-carrier-probe-output-v1.json'));V=matrix(ZZ,src['CM3']['V']);M=V.inverse();G=matrix(QQ,src['doubled']['metric']);vs=list(product(range(3),repeat=4));idx={v:i for i,v in enumerate(vs)};T=vector(QQ,[QQ(1)/6]*4)
K=matrix(QQ,80,4,lambda j,i:-QQ(vs[j+1][i])/3);E=block_matrix([[identity_matrix(QQ,4),zero_matrix(QQ,4,80)],[K,zero_matrix(QQ,80)]])
def full(M):
 e=M.det();assert e in[-1,1];N=M.inverse().T;C=e*N;perm=[idx[tuple(int(z%3)for z in M*vector(ZZ,j))]for j in vs];P=matrix(ZZ,80,80,lambda i,j:e*int(perm[j+1]==i+1));B=matrix(ZZ,80,4,lambda j,i:-e*floor(sum(N[k,i]*vs[j+1][k]for k in range(4))/3+QQ(1)/6));F=block_matrix([[C,zero_matrix(ZZ,4,80)],[B,P]])
 return F,perm
F,perm=full(M);Fi,_=full(V);assert F*Fi==identity_matrix(ZZ,84) and Fi*F==identity_matrix(ZZ,84);assert F*E==E*F
q8=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));squares=0
for r in q8['rows']:
 Q=matrix(ZZ,r['linear']);old=matrix(ZZ,r['full84']);new,_=full(M*Q*V);assert F*old==new*F;squares+=1
Gprod=V.T*G*V;assert M.T*Gprod*M==G
pts=[zero_vector(QQ,4)]+[vector(QQ,[int(i==j)for i in range(4)])for j in range(4)];checks=[]
for i,j in combinations(range(5),2):
 dx=pts[i]-pts[j];dy=M*dx;lhs=dx*G*dx;rhs=dy*Gprod*dy;assert lhs==rhs;checks.append(dict(pair=[i,j],squared_distance=str(lhs),false_product_Euclidean_squared=str(dy*dy)))
assert any(z['squared_distance']!=z['false_product_Euclidean_squared']for z in checks)
def cm(points,H):
 n=len(points);C=matrix(QQ,n+1,n+1);C[0,1:]=matrix(QQ,1,n,[1]*n);C[1:,0]=matrix(QQ,n,1,[1]*n)
 for i in range(n):
  for j in range(n):v=points[i]-points[j];C[i+1,j+1]=v*H*v
 return C.det()
cm0=cm(pts,G);cm1=cm([M*x for x in pts],Gprod);assert cm0==cm1==-16*G.det()
# Native open-product obstruction under doubled newJ: a smooth deleted component is not invariant.
C8=matrix(ZZ,src['doubled']['complex_numerator']);W=matrix(ZZ,8,4,lambda i,j:int(i==4+j));assert W.rank()==4 and W.augment(C8*W).rank()==8
out=dict(schema='Theory430OriginalCM3FullMarkedTransport-v1',status='PASS',root_candidate_input='campaign-code/theory430/root/cm-carrier-probe-output-v1.json',map='f(x)=T+V^-1(x-T) on actualR4/Z4, using root chosenCM3 complex structure and producttarget; affine torsiontranslation is retained',matrix_M=[[str(x)for x in r]for r in M],compact_H3_matrix=[[str(x)for x in r]for r in F[:4,:4]],full84_matrix=[[str(x)for x in r]for r in F],puncture_permutation=perm,real_orientation=-1,residue_orientation=-1,all8_Q8_conjugacy_squares=True,unimodular_full84_inverse=True,order3_MHS_projector_intertwines=True,transported_retained_metric=[[str(x)for x in r]for r in Gprod],ten_exact_simplex_distances=checks,cayley_menger_determinant=str(cm0),gram_determinant=str(G.det()),doubled_original_open_product=dict(deleted_smooth_component_real_tangent_rank=4,span_with_J_rank=8,complex_subvariety=False,scope='For mixedCMminus15 complex structure, (AminusP)x(AminusP) is not obtained by deleting complex subvarieties P×A andA×P; doubledcompactreceiver remains algebraic, alternativeisolatedpunctureopen remains possible.'),guard='Actualoriginalpuncturedsurface receives newly chosenCM3 Hodge data. Full84 map is a genuine topological/cup and metrictransport for the specified retainedG; its holomorphic product interpretation depends on rootCM3 proof. Targetmetric is displayedGprod, not Euclideanproductmetric or Work2weightedmetric. No primitiveC15fourfoldH1map, no highercycleororiginalV map.',automatic_promotions=0)
(D/'cm3-marked-transport-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualCM3full84 Q8eight metric10 doubledopenobstruction',flush=True)
