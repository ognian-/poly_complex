from pathlib import Path
from fractions import Fraction as Q
import json
O=Path(__file__).resolve().parent
# Literal prospective tests for importing the newly supplied rank-one producer.
# On the first open stair segment its derivative is diag(4,0,0,0).
D=[[4 if i==j==0 else 0 for j in range(4)] for i in range(4)]
metric=[[sum(D[k][i]*D[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
assert metric==[[16,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
# Flat target coordinate y1 has Gamma=1 but its pullback on this branch is constant.
gamma_source_pullback=sum(D[1][i]**2 for i in range(4));assert gamma_source_pullback==0
# Sign character chi(target n)=(-1)^n1 restricts along A=v e0^T to (-1)^n0.
sign=[]
for i in range(4):
 same=-1 if i==1 else 1;restricted=-1 if i==0 else 1
 sign.append(dict(source_axis=i,fixed_sign=same,required_restricted_sign=restricted))
assert sign[0]['fixed_sign']!=sign[0]['required_restricted_sign']
# Integral UT6 matrices are group representations, not unitary star representations.
u=[[int(i==j)+int(i==0 and j==1) for j in range(6)] for i in range(6)]
utu=[[sum(u[k][i]*u[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
assert utu[1][1]==2 and sum(u[i][i] for i in range(6))==6
# A unit differential does not supply a global inverse in characteristic three.
AS=[(x,(x**3-x)%3) for x in range(3)];assert [y for x,y in AS]==[0,0,0]
# New finite filtered specialization: multiplication 3 is injective over Z,
# but its derived mod3 reduction has a kernel AND cokernel, each F3.
derived=dict(complex_degrees=[-1,0],integer_differential=3,integer_kernel_rank=0,integer_cokernel='Z/3',derived_mod3_differential=0,derived_mod3_Hminus1='F3',derived_mod3_H0='F3',underived_tensor_loses_Hminus1=True)
out=dict(schema='Theory377ProspectiveReceiverGuardControls-v1',rank_one_metric=dict(actual_branch_D=D,pullback_flat_metric=metric,rank=1,four_volume_jacobian=0,flat_Gamma_target_coordinate=1,flat_Gamma_pullback_coordinate=gamma_source_pullback,conclusion='Reject isometry, full-dimensional volume/state preservation and flat heat intertwining for this actual new F. A singular-chain homotopy does not repair these failed predicates.'),coefficient_variance=sign,UT6_star_guard=dict(U=u,UtransposeU=utu,normalized_matrix_trace=1,free_group_canonical_trace_generator=0,conclusion='Reject this literal integral-matrix assignment as a unitary state-preserving group-von-Neumann star representation; other CP correspondences remain open.'),formal_inverse_guard=dict(characteristic=3,map='x^3-x',derivative=2,points=AS,conclusion='The local unit-linear formal inverse remains valid; a global inverse is impossible on these three points.'),derived_specialization=derived,automatic_promotions=0)
(O/'prospective-receiver-guards-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',metric_rank=1,Gamma_square=[1,0],sign_restriction_mismatch=True,UT6_nonunitary=True,AS_collision=3,derived_mod3_two_degrees=True)))
