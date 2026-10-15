from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;rows=[]
for degree in [18,19]:
 data=json.load(gzip.open('campaign-code/theory417/integral/signed-degree'+str(degree)+'-matrix-checkpoint-v1.json.gz','rt'))
 ms={int(k):matrix(ZZ,*v['shape'],{(i,j):z for i,j,z in v['entries']},sparse=True)for k,v in data['maps'].items()}
 hs=[]
 for k in [4,5,6]:
  assert ms[k]*ms[k+1]==0
  K=ms[k].right_kernel_matrix().T
  C=K.solve_right(ms[k+1]);assert C.base_ring()==QQ or C.base_ring()==ZZ
  C=matrix(ZZ,C);assert K*C==ms[k+1]
  invariants=C.elementary_divisors();rank=C.rank();assert rank==K.ncols() and all(abs(x)==1 for x in invariants if x)
  hs.append({'degree':k,'kernel_rank':int(K.ncols()),'image_rank':int(rank),'nonunit_Smith':[]})
 assert ms[6].matrix_from_rows(range(ms[6].nrows()-ms[6].ncols(),ms[6].nrows()))==-2*identity_matrix(ZZ,ms[6].ncols())
 rows.append({'internal_degree':degree,'homology':hs});print('signed',degree,flush=True)
P=PolynomialRing(QQ,'a,h,u');a,h,u=P.gens();N=matrix(P,8)
for j in range(1,8):N[j-1,j]=j
T=lambda h:matrix(P,8,8,lambda i,j:binomial(j,i)*h**(j-i)if i<=j else 0)
assert T(a)*T(h)==T(a+h);assert T(a).det()==1
horizontal=T(-a);assert horizontal.derivative(a)+N*horizontal==0
pullback=T(a);assert pullback.derivative(a)-N*pullback==0
J=matrix(P,8)
for j in range(7):J[j+1,j]=1
U=a*identity_matrix(P,8)+J;assert U.trace()/8==a and (U-a)**8==0 and (U-a)**7!=0
out={'status':'PASS-WITH-VARIANCE-CLARIFICATION','signed':rows,'uniform_H6':'For every strand D6 has -2I block over a free integral module, so injective. No uniform H4/H5 conclusion.','octic':{'coordinate_pullback':'u_new=u_old+Delta_a gives Pascal T(+Delta_a)','horizontal_coefficient_transport_for_connection_d_a_plus_N':'T(-Delta_a)','horizontal_equation_verified':True,'trace_reconstruction_over_Q':True,'rank_one_normal_cone_guard':'Relative to restricted line v=0. Full smooth surface ideal ((u-a)^8,v) has regular sequence length2 and rank2 conormal.','full24_original_columns':'Still missing'}}
(D/'independent-signed-octic-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS signed and octic',flush=True)
