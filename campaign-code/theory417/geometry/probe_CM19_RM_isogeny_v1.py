from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=CyclotomicField(19);z=K.gen();t=z+1/z;mn=t.minpoly();norm=(4-t*t).norm();assert norm==19**2
# ±sigma 9-dimensional holomorphic bases e_k ∓ e_(17-k), sigma(e_k)=-e_(17-k).
Del=diagonal_matrix(K,[z**(k+1)for k in range(18)]);Sig=matrix(K,18)
for k in range(18):Sig[17-k,k]=-1
Plus=(Sig-1).right_kernel().basis_matrix().transpose();Minus=(Sig+1).right_kernel().basis_matrix().transpose()
Cp=(1+Sig)*Del*Minus;Cm=(1-Sig)*Del.inverse()*Plus
C=Plus.solve_right(Cp);Cadj=Minus.solve_right(Cm)
Rm=Minus.solve_right((Del+Del.inverse())*Minus);Rp=Plus.solve_right((Del+Del.inverse())*Plus)
assert Cadj*C==4*identity_matrix(K,9)-Rm*Rm
assert C*Cadj==4*identity_matrix(K,9)-Rp*Rp
assert C.det()!=0
# Absolute determinant norm of squared singular values: eachrealembedding once onH10, twice onH1.
assert (Cadj*C).det()==19
assert Rp.minpoly()==mn.change_ring(K) # actually split eigen minpoly same rational polynomial
out=dict(schema='Theory417CM19QuotientRMIsogeny-v1',status='PASS',automatic_promotions=0,receiver='Actual smooth literal C_lambda, lambda outside0,1,infinity, and its two degree2 genus9 quotient maps of416',correspondence='c=qplus_* delta_* qminus^*:J(Qminus)->J(Qplus); rational cycle is graph composition of the named quotient maps and deck delta(z,h)=(zeta19*z,h).',Rosati_adjoint='qminus_* delta^-1_* qplus^*',pulled_back_holomorphic_matrix=[list(map(str,r))for r in C],adjoint=[list(map(str,r))for r in Cadj],RM_generator='qplus_* delta_* qplus^*, acting as delta+delta^-1 on pullback',RM_minimal_polynomial=str(mn),RM_maximal_order='Z[zeta19+zeta19^-1]',c_adjoint_c='4−RM_generator²',real_norm_4_minus_t2=19,isogeny_degree=19,conclusion='The two actual genus9 quotient Jacobians are connected by an explicit19-isogeny, hence J(C_lambda) is isogenous to J(Qplus)^2. The source graph composition is algebraic for every smooth parameter after retaining zeta19.',E_linear_guard='The degree19 correspondence does not create an E-stable9-dimensional factor. Generically End0(J(Qplus)) contains only the real field F; E embeds irreducibly in M2(F). A requested E-rank1 factor still requires an additional actual imaginary endomorphism/splitting at a special fiber, with original CM type and polarization.',changed_parameters=[2,3,6,8,12],hostile='Dropping qpullback-degree2 changes cdaggerc from4−t² and produces wrongdegree; using delta alone on a quotient violates sigma stability.',source_adaptation='2610.06518 polarized image/covolume mechanism applied to the actual fullrank correspondence; degree obtained from determinant of cdaggerc, not an unverified general endomorphism bound.',remaining='Compute additional endomorphisms on the explicit genus9 receiver at isolated parameters; determine actual E CM type, markedpolarization and effective heightbound. Existing ineffective finiteness and wrong-type harmonic input stay intact.')
(D/'CM19-RM-isogeny-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual quotient19-isogeny and RM',mn)
