"""All ordinary degrees on actual singular coefficient map; bounded finite-free shadow verified."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=GF(3)
def complex(n,m,relative_e):
 c0=[(i,j)for i in range(n)for j in range(m)];c1=[('t',i,j)for i,j in c0]+[('e',i,j)for i in range(n)for j in range(relative_e)];c2=[(i,j)for i in range(n)for j in range(relative_e)];ix1={x:i for i,x in enumerate(c1)};ix2={x:i for i,x in enumerate(c2)}
 d0=matrix(K,len(c1),len(c0));d1=matrix(K,len(c2),len(c1))
 for c,(i,j)in enumerate(c0):
  if i:d0[ix1['t',i-1,j],c]=i
  if j and j-1<relative_e:d0[ix1['e',i,j-1],c]=j
 for c,(k,i,j)in enumerate(c1):
  if k=='t'and j and j-1<relative_e:d1[ix2[i,j-1],c]=-j
  if k=='e'and i:d1[ix2[i-1,j],c]=i
 assert d1*d0==0
 return c0,c1,c2,d0,d1
A=complex(9,10,9);B=complex(9,27,27);maps=[]
for degree in range(3):
 aa=A[degree];bb=B[degree];bi={v:i for i,v in enumerate(bb)};M=matrix(K,len(bb),len(aa))
 for c,v in enumerate(aa):
  if degree==0:
   i,j=v
   if 3*j<27:M[bi[i,3*j],c]=1
  elif degree==1:
   k,i,j=v
   if k=='t'and 3*j<27:M[bi[k,i,3*j],c]=1
 maps.append(M)
assert B[3]*maps[0]==maps[1]*A[3] and B[4]*maps[1]==maps[2]*A[4]
cycles1=A[4].right_kernel().basis_matrix().transpose();bound1=A[3].column_space().basis_matrix().transpose();btarget=B[3].column_space().basis_matrix().transpose();H1dim=cycles1.ncols()-bound1.ncols();image_rank=btarget.augment(maps[1]*cycles1).rank()-btarget.rank();assert H1dim==21 and image_rank==9
H2dim=len(A[2])-A[4].rank();assert H2dim==9
# Exact cohomology basis with arbitrary-t lift evident from monomial exponents mod3.
basis1=[]
for i in range(3):
 for j in range(4):basis1.append(('t',3*i+2,3*j))
 for j in range(3):basis1.append(('e',3*i,3*j+2))
C=matrix(K,len(A[1]),len(basis1));ia={x:i for i,x in enumerate(A[1])}
for k,v in enumerate(basis1):C[ia[v],k]=1
assert A[4]*C==0 and bound1.augment(C).rank()==bound1.rank()+21
out=dict(schema='Theory421PositiveDeRhamCohomology-v1',status='PASS',actual_receiver='A=F3[t,e]/e10 -> B=F3[t,d]/d27, e maps d3, t untruncated',bounded_verifier='Finite free specialization over F3[t3]/t9; characteristic3 makes t9 differential-stable. General module basis proof is by monomial exponents modulo3, not inferred from bounded ranks.',ordinary_H0='F3[t3] span{1,e3,e6,e9}',ordinary_H1='F3[t3] span{t2dt,t2e3dt,t2e6dt,t2e9dt,e2de,e5de,e8de}',ordinary_H2='F3[t3] span{t2e2 dt wedge de,t2e5 dt wedge de,t2e8 dt wedge de}',ordinary_H1_kernel='F3[t3] span{t2e9dt,e2de,e5de,e8de}',ordinary_H2_kernel='all H2; map kills de',finite_checks=dict(source_H1=H1dim,image_H1=image_rank,kernel_H1=H1dim-image_rank,source_H2=H2dim,kernel_H2=H2dim,chain_maps_commute=True,listed_cycles_independent=True),nonzero_product='[t2dt] wedge [e2de]=[t2e2 dt wedge de] is nonzero in source H2 and zero in target.',hostile='A naive smooth Cartier substitution discarding de would lose three free H1 generators and all three H2 generators. At higher Witt length d[e] need not map to0 because d[d3]=3[d2]d[d]; length-one de cannot be silently promoted to an all-length kernel.',remaining='Full positive-degree Witt presentation and F,V,R,d relations, PD/Nygaard/solid comparison, smooth AS3 deck and cup maps remain. Existing dV^k(te9) witness stays an input.',automatic_promotions=0,native_composable=False)
(D/'positive-de-rham-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS H1rank7/kernel4 H2rank3 all killed overF3[t3]')
