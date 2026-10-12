from sage.all import *
from pathlib import Path
import json,gzip
P=Path(__file__).parent;d=json.load(open('campaign-code/theory385/geometry/k3-actual-curve-marking-v1.json'));c1,c2=d['curves'];H=matrix(ZZ,c2['integral_H1_cochains']);B1=matrix(ZZ,c2['boundary1']);J1=matrix(ZZ,c1['cup_matrix']);J2=matrix(ZZ,c2['cup_matrix']);T1=matrix(ZZ,c1['deck_pullback']);T2=matrix(ZZ,c2['deck_pullback']);E=[(j,k)for j in range(6)for k in range(2)];at={e:i for i,e in enumerate(E)}
HR=matrix(ZZ,4,12,lambda i,e:H[i,at[((E[e][0]+1)%6,E[e][1])]])
full=matrix(ZZ,list(B1.rows())+list(H.rows()));R=matrix(ZZ,[list(full.transpose().solve_right(x)[-4:])for x in HR.rows()]);assert R**6==1 and R*J2*R.transpose()==J2 and R*T2==T2*R
D2=T2*R.inverse();T=T1.tensor_product(D2);J=-J1.tensor_product(J2)
# Rowcochains act byT, hence invariantrowlattice is leftkernel(T-I).
K=(T-1).left_kernel_matrix().change_ring(ZZ);assert K.nrows()==16 and K*T==K
G=K*J*K.transpose();S=G.smith_form()[0];diag=[abs(int(S[i,i]))for i in range(16)];det=abs(G.det());assert diag==[2]*4+[6]*12
index2=ZZ(6)**16*ZZ(3)**4/det;assert index2==3**8
out=dict(actual_curve_rotation_matrix=[list(map(int,r))for r in R.rows()],actual_quotient_deck_C2=[list(map(int,r))for r in D2.rows()],invariant_basis=[list(map(int,r))for r in K.rows()],invariant_gram=[list(map(int,r))for r in G.rows()],invariant_smith=diag,invariant_det=int(det),actual_graph_degree=6,exceptional_curves=12,exceptional_action='sixpairs permutedbysourceg; eigenvaluesplus/minus1, thus sigma=g^2 fixed',K3_non_sigma_invariant_lattice_rank=16,K3_non_sigma_invariant_lattice_discriminant=81,source_for_discriminant='theory384actualfixedlocusplusArtebaniSarti3elementaryclassification; notnewlyreproved',pairing_scaled_by=6,cokernel_order=int(index2.sqrt()),cokernel_annihilated_by=6,no_two_primary_cokernel=True,abstract_pullback_smith=[1]*12+[3]*4,explicit_K3_basis_matrix_produced=False,reason='Existingactualdegree6graph givesmapand6annihilator; actualstarbasisnowidentifiesinvariantlattice. Determinantforcesorder3^4; annihilationby6forcesexponent3, henceexactSmith.',all_prescribed_Poincare_tensor_normalization_checked=False,automatic_promotions=0)
(P/'k3-actual-invariant-index-v1.json').write_text(json.dumps(out,indent=2));print('PASS',diag,'index',out['cokernel_order'])
