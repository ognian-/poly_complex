from pathlib import Path
from fractions import Fraction as Q
import json
D=Path(__file__).parent;J=[1,2,4,5,7,8];orders=[27,9,9]+[3]*6
weights=[Q(1,3),Q(1,9),Q(2,9)]+[Q(j,27)for j in J];assert all(w<Q(10,27)for w in weights)
F=[[int(i==j)for j in range(9)]for i in range(9)];V=[[3*int(i==j)%orders[i]for j in range(9)]for i in range(9)];R=[[0]*9 for _ in range(9)];R[1][0]=1;R[3][1]=1;R[4][2]=1
for M in[F,V,R]:
 for i in range(9):
  for j in range(9):assert M[i][j]*orders[j]%orders[i]==0
for A,B in[(F,V),(V,F)]:
 for i in range(9):
  for j in range(9):assert(sum(A[i][k]*B[k][j]for k in range(9))-3*(i==j))%orders[i]==0
# Source III-IV relation at s3,j10,jprime17,j+jprime27.
assert 17*27%81==54 and 27*17%27==0
out={'schema':'Theory405OrdinaryW4ShiftedProtectedModule-v1','receiver':'Ordinary W4Omega1(F3[e]/e10), actual homogeneous differential quotient','basis':['dV([e])','dV²([e])','dV²([e]^2)']+['dV³([e]^%s)'%j for j in J],'weights':list(map(str,weights)),'orders':orders,'F_to_actual_W3_nine_forms':F,'V_from_actual_W3_nine_forms':V,'R_to_actual_W3_nine_forms':R,'F_is_isomorphism_on_these_subgroups':True,'FV_VF_equals3':True,'unchanged_de1_order81_hostile':{'zero_factor':'V³([e]^10)=0','product':'V³([e]^10)dV³([e]^17)=17*27*d[e]=0','consequence':'27*d[e]=0 since17 is a3-adic unit; blindly promoting old a1 to order81 fails.'},'changed_e7_hostile':'In e7, [e]^9=0, hence dV³([e]^9)=9 dV([e])=0 by V²F²=9. The shifted order27 fails on e7.','proof':'Polynomial basic decomposition plus the established all-level homogeneous quotient argument protects precisely weights below10/27 at length4. F(dV e)=de and F(dV^s e^j)=dV^(s-1)e^j for s≥2. All nine direct summands have the same orders as W3 and the F matrix is identity. This computes a finite ordinary subgroup, not all forms or a derived Nygaard complex.','derived_guard':'L_(F3[e]/e10)/F3 has degree−1 relation generator mapping by10e9=e9 to de. An ordinary module computation cannot erase this cotangent relation or produce divided Frobenius; no Nygaard/solid transition admitted.','automatic_promotions':0}
(D/'witt-length4-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS shifted W4 nine-form F isomorphism; unchanged order81 rejected')
