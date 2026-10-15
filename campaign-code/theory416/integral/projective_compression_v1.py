from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent
K=QuadraticField(2,'rt');rt=K.gen()
def canon(v,m):
 j=next(i for i,a in enumerate(v)if a%2);u=power_mod(v[j],-1,m);return tuple((u*a)%m for a in v)
def cells(n):
 m=2**n;return sorted({canon(v,m)for v in product(range(m),repeat=3)if any(a%2 for a in v)})
C=cells(1);C2=cells(2);E=matrix(K,28,7);T=matrix(K,28,7)
for i,x in enumerate(C2):
 E[i,C.index(canon(x,2))]=K(1)/2
 if x[0]%2:z=(x[0],2*x[1],2*x[2]);sqrtrho=K(1)/2
 else:z=(x[0]//2,x[1],x[2]);sqrtrho=rt
 T[i,C.index(canon(z,2))]=sqrtrho/2
assert E.T*E==1 and T.T*T==1
G=E.T*T;defect=identity_matrix(K,7)-G.T*G;assert defect and defect.is_positive_semidefinite()
U=matrix(K,7)
for j,x in enumerate(C):U[C.index(canon((x[0]+x[1],x[1],x[2]),2)),j]=1
assert U.T*U==1 and U**2==1
ones=vector(K,[1]*7);assert G*ones!=ones
out={'schema':'Theory416ActualProjectiveBoundaryCompression-v1','status':'PASS','automatic_promotions':0,'actual_receiver':'H=L2(P2(Q2),mu), P1 projects to7 normalized depth1 cylinders; common depth2 refinement has28 cylinders.','basis7':C,'inclusion28by7':list(map(list,E.rows())),'actual_g_image28by7':list(map(list,T.rows())),'g':'diag(2,1,1)','compression7':list(map(list,G.rows())),'unitarity_loss_gram':list(map(list,defect.rows())),'loss_rank':defect.rank(),'compact_shear7':list(map(list,U.rows())),'compact_shear_unitary':True,'normalized_trace_subunital_value':str((G.T*G).trace()/7),'one_vector_not_fixed':True,'proof':'T contains the actual rho_g square roots and pullback of original cylinders. T^*T=I is exact unitarity before compression. E^*T is the actual depth1 compression and its nonzero positive defect measures quotient loss. No generic arbitrary M7 representation is substituted.','M6_M81_M162_consumer':'Selecting6 of7 or embedding in larger matrix factors preserves an explicit corner but loses full-group invariance; this actual noncompact compression is subunital with normalized-trace loss. A correction channel changes the named action and requires its own state/clock comparison.','old_counting_obstruction':'Points remain null; no nonzero bounded map from old counting orbit is recovered.','remaining':'Originaldepth6marked building coefficients and original M6/M81/PF state/clock intertwiner; finite corner compression alone is not an equivariant representation.'}
(D/'projective-compression-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS exact actual7corner, loss rank',defect.rank(),'trace',out['normalized_trace_subunital_value'])
