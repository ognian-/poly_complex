from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
# Line-convention projective jet chart. The quotient line transforms by det(g)/tautological scalar.
R=PolynomialRing(QQ,names=('z','s','t','a'));z,s,t,a=R.gens();K=R.fraction_field();g=matrix(K,[[1,0],[1/z,1]]);v=vector(K,[1,s]);gv=g*v
assert gv==vector(K,[1,s+1/z]) and g.det()==1
# For any GL2 transition, exterior product identifies V/ell with det(V) tensor ell^-1.
R2=PolynomialRing(QQ,names=('a','b','c','d','s','v','w'));aa,b,c,d,s,vv,ww=R2.gens();G=matrix(R2,[[aa,b],[c,d]]);l=vector(R2,[1,s]);v=vector(R2,[vv,ww]);det=lambda q,r:q[0]*r[1]-q[1]*r[0]
assert det(G*l,G*v)==G.det()*det(l,v)
conductor=dict(schema='Theory414ConductorDeterminantTheta-v1',status='PASS',receiver='Actual cuspidal Ferrand curve with elliptic normalization and doubled conductor 2O; line-convention P(E2).',universal_sequence='0 -> F -> nu_*L -> i_*Q -> 0, Q=(L|2O)/tautological_line',determinant_identity='det Rp_*F = det Rp_*L tensor Q^-1',global_cusp_theta='Theta_F = O_P(E2)(1) tensor pi^*O_E(O), for the fixed degree-one rigidified normalization family L=Poincare tensor O_E(O).',line_convention='Q=det(E2) tensor O(1), det(E2)=O with its rigidification.',nodal_guard='For D=p+q the same formula retains det(V); do not silently identify it with1 or with an older translated theta convention.',global_cocycle='Wedge determinant identity proves quotient-line gluing on every true transition; the actual first jet g=[[1,0],[1/z,1]] has det1 and line coordinate s->s+1/z.',base_twist='chi(F)=0 at arithmetic genus2 and degree1, so det RΓ(F tensor M)=det RΓF under base-line twists.',hostile='Using the tautological line instead of its quotient reverses O(1) toO(-1), giving vertical theta degree-1 instead of+1.',remaining='Global simultaneous node-cusp determinant comparison with the fixed earlier rigidification, stability/fine-stack identification and original15/6 maps. The determinant family is actual; those identifications are not implied.',automatic_promotions=0,native_composable=False)
(D/'conductor-determinant-theta-output-v1.json').write_text(json.dumps(conductor,indent=2)+'\n')
# Integral multiplicative self-End cohomology on the same circle; the other four circles and S2 tensor independently.
R=PolynomialRing(ZZ,'g');g=R.gen();N=matrix(R,[[0,1],[0,0]]);I=identity_matrix(R,2);T=I+g*N;B=[matrix(R,2,2,[int(i==j)for i in range(4)])for j in range(4)];A=matrix(R,4,4)
for j,b in enumerate(B):A.set_column(j,vector(R,(T*b*T.inverse()-b).list()))
L=matrix(R,4,4);Rt=matrix(R,4,4)
for j,b in enumerate(B):L.set_column(j,vector(R,(N*b).list()));Rt.set_column(j,vector(R,(b*N).list()))
assert L*A==A*L and Rt*A==A*Rt and L*Rt==Rt*L and L*L==0 and Rt*Rt==0
checks=[]
for gg in [1,2,3,6,15]:
 M=A.apply_map(lambda x:ZZ(x(gg))); image=M.column_module();n=vector(ZZ,[0,1,0,0]);h=vector(ZZ,[1,0,0,-1]);assert gg*n in image and gg*h in image
 assert all(k*n not in image for k in range(1,gg))
 # left minus right on E11 is -N, of exact orderg in coker.
 e11=vector(ZZ,[1,0,0,0]);delta=(L-Rt).apply_map(lambda x:ZZ(x(gg)))*e11;assert delta==-n
 checks.append(dict(g=gg,commutator_class_order=gg,cokernel_smith=[int(x)for x in M.smith_form()[0].diagonal()],rational_commutator_vanishes=True))
(D/'moment-integral-End-product-output-v1.json').write_text(json.dumps(dict(schema='Theory414MomentIntegralEndProduct-v1',status='PASS',receiver='Same T5 x S2 moment carrier with unipotent rank2 local system I+a_iN, gcd nonzero g.',H0='Z[N]/N^2',H1_circle='Z^2 plus (Z/g)^2, with torsion classes[N] and[E11-E22]',left_N_matrix=[[str(x)for x in r]for r in L],right_N_matrix=[[str(x)for x in r]for r in Rt],new_multiplicative_result='[N] left-action minus right-action on the H1 class[E11] is -[N], of exact additive orderg. Thus integral End multiplication remembers noncentral torsion invisible after rationalization.',checks=checks,full_carrier='Tensor with exterior algebra on four untwisted circles and H*(S2); total ranks from413 remain inputs.',source_guard='This is the actual local-system cellular composition product. Ambient Floer m2, higherAinfinity/quilt/Novikov/orientation and physical6 insertions require their own comparison.',hostile='A graded-commutative scalar coefficient replacement erases the nonzero g-torsion commutator for g>1.',automatic_promotions=0,native_composable=False),indent=2)+'\n');print('PASS global determinant/quotient-line identity and integral End left-right torsion')
