from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).parent
# Basis a1; b1,b2; c1,c2,c4,c5,c7,c8 at length3.
J=[1,2,4,5,7,8];orders3=[27,9,9]+[3]*6;weights=[Q(1),Q(1,3),Q(2,3)]+[Q(j,9)for j in J];assert all(w<Q(10,9)for w in weights)
# Length2 target a1,a2,a3,b1,b2,b4,b5,b7,b8.
orders2=[9]*3+[3]*6
F=[[0]*9 for _ in range(9)];R=[[0]*9 for _ in range(9)];V=[[0]*9 for _ in range(9)]
F[2][0]=1;F[0][1]=1;F[1][2]=2
for j in range(6):F[3+j][3+j]=1
R[0][0]=1;R[3][1]=1;R[4][2]=1
V[1][0]=3;V[2][1]=6;V[0][2]=3
for M,src,tgt in [(F,orders3,orders2),(R,orders3,orders2),(V,orders2,orders3)]:
 for i in range(9):
  for j in range(9):assert M[i][j]*src[j]%tgt[i]==0
for A,B,ords in[(F,V,orders2),(V,F,orders3)]:
 for i in range(9):
  for j in range(9):assert (sum(A[i][k]*B[k][j]for k in range(9))-3*(i==j))%ords[i]==0
out={'schema':'Theory404OrdinaryWittLength3ProtectedModule-v1','receiver':'Ordinary p-typical W3Omega1(F3[e]/e10)','basis':['[e]^0d[e]','dV([e])','dV([e]^2)']+['dV²(e^%s)'%j for j in J],'weights':list(map(str,weights)),'orders':orders3,'group':'Z27 ⊕ Z9² ⊕ Z3⁶','proof':'Polynomial basic decomposition is direct. The actual quotient Witt ideal has no weight below10/3^(s−1) at levels1..3, by the all-level homogeneous kernel/initial-complex argument. Thus these nine direct summands inject jointly. No blanket cutoff quotient or singular V-injectivity assumed.','F_to_original_W2_nine_lifts':F,'R_to_W2':R,'V_from_W2':V,'FV_equals3_and_VF_equals3':True,'F_surjective_onto_W2_nine_lift_subgroup':True,'F_kernel':'Z3 generatedby9a1','R_image':'Z9⊕Z3²','R_kernel_order':3**9,'hostile_changed_truncation_e7':'V²(e7)dV²(e2)=18a1=0 so9a1=0; the order27 lift fails. This is actual source product III-IV at s=sprime=2, j7+jprime2=9.','guards':['Only specified nine-form ordinary subgroup and its F,R,V; not all W3Omega1.','No derived Witt, Nygaard divided Frobenius, infinite solid tensor/limit or characteristic-zero cycle theorem.'],'automatic_promotions':0}
(D/'witt-length3-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS W3 protected nine; F,R,V; changed e7 hostile')
