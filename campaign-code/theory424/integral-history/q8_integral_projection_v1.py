from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
p=json.load(open('campaign-code/theory423/integral-history/q8-primitive-detector-v1.json'));m=json.load(open('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'));rho={int(k):matrix(ZZ,matrix(ZZ,v).inverse().T)for k,v in m['right_representation'].items()};A={int(k):matrix(ZZ,v)for k,v in p['actions'].items()};S=matrix(ZZ,p['primitive_embedding'])
basis=[]
for a in range(4):
 for b in range(8):
  P=matrix(ZZ,4,8);P[a,b]=1;basis.append(P)
rows=[]
for g in rho:
 for i in range(4):
  for j in range(8):rows.append([(P*rho[g]-A[g]*P)[i,j]for P in basis])
C=matrix(ZZ,rows);K=C.right_kernel_matrix().T;assert C*K==0
projs=[matrix(ZZ,4,8,K.column(j))for j in range(K.ncols())];R=matrix(ZZ,[(P*S).list()for P in projs]).T;I=vector(ZZ,identity_matrix(ZZ,4).list());SD,U,V=R.smith_form();q=U*I;rank=R.rank();assert all(x==0 for x in q[rank:]);den=lcm(QQ(q[j]/SD[j,j]).denominator()for j in range(rank));coeff=vector(ZZ,R.ncols());
for j in range(rank):coeff[j]=den*q[j]/SD[j,j]
x=V*coeff;P=sum((a*b for a,b in zip(x,projs)),zero_matrix(ZZ,4,8));assert P*S==den*identity_matrix(ZZ,4)and all(P*rho[g]==A[g]*P for g in rho)
projector=S*P;assert projector*projector==den*projector
# The index ofimage ofthe restriction map determines minimalpossible denominator; numeratoralone fails idempotency unlessden1.
rows=[]
for mult in [1,2,3,4,7,8]:rows.append(dict(multiplier=mult,integral_equivariant_retraction_to_multiplier_identity=all((mult*q[j])%SD[j,j]==0 for j in range(rank))))
T=P.right_kernel_matrix().T;W=S.augment(T);assert abs(W.det())==1
B={g:matrix(ZZ,T.solve_right(rho[g]*T))for g in rho}
assert all(W.inverse()*rho[g]*W==block_diagonal_matrix([A[g],B[g]])for g in rho)
out=dict(schema='Theory424ActualQ8EquivariantProjection-v1',status='PASS',original_rank8=True,integral_complement=[list(map(int,r))for r in T],unimodular_split_basis=[list(map(int,r))for r in W],split_basis_determinant=int(W.det()),complement_actions={str(g):[list(map(int,r))for r in b]for g,b in B.items()},chosen_primitive_rank4=True,equivariant_Hom_rank=K.ncols(),minimal_denominator=int(den),projection_numerator=[list(map(int,r))for r in P],rank8_projector_numerator=[list(map(int,r))for r in projector],restricted_denominator_tests=rows,integral_equivariant_direct_summand=den==1,changed_input_tests='All multipliers1,2,3,4,7,8 checked against exact Smith divisibility.',guard='The kernel is for the actual original integral rank8 representation and retained chosen primitive rank4 embedding. This is not a geometric classifying map or a canonical choice.',remaining='Evaluate actual original arithmetic higher cells; construct original period/cochain comparison; study alternative primitive summands without assuming this chosen one splits.',automatic_promotions=0)
(D/'q8-integral-projection-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS exactminimalQ8projectiondenominator',den,flush=True)
