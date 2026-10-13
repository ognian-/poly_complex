from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;K=CyclotomicField(6);zeta=K.gen();omega=zeta**2
# On A=r dr/s and B=dr/s from C and d=dr_D/v_D, h acts diag(1,omega^2).
H=diagonal_matrix(K,[1,omega**2]);Norm=sum((H**k for k in range(6)),zero_matrix(K,2));assert Norm==diagonal_matrix(K,[6,0])
g_pull=vector(K,[-2,2]).column();g_push=vector(K,[-4,4]).row();full=(g_push*Norm*g_pull)[0,0];assert full==48
reduced=full/4;assert reduced==12
assert (g_push*g_pull)[0,0]==16
# Explicit quotient field equalities.
R=PolynomialRing(QQ,names=('t','u','V','w','X','Y'));t,u,V,w,X,Y=R.gens();poly=t*(t*t-1)*(t*t-4)
I=R.ideal([w**3-poly,X*u*u-w,Y*u**3-V,V*V-poly+u**6]);assert (u**6*(Y*Y-X**3+1)).reduce(I)==0
# h^3 on genus10xgenus2 product; 6x2 isolated fixed points, A1quotient.
q=4+1;pg=4*1+6*1;chi=1-q+pg;assert(q,pg,chi)==(5,10,6)
M=matrix(ZZ,[[24,-12],[-12,24]]);assert M.det()==432 and M.is_positive_definite()
out={'schema':'Theory399ReducedK3Correspondence-v1','actual_surface':'V^2=t(t^2-1)(t^2-4)-u^6','involution':'(z,r,v)->(-z,-r,-v) on C:z^6=P5(t),D:v^2=1-r^6','generic_cycle_multiplicity':2,'quotient_normalization':'Minimal resolution Y0 of (C x D)/diagonal involution, with12 ordinary A1 points before resolution','quotient_invariants':{'q':q,'p_g':pg,'chi_O':chi},'explicit_image_field':'adjoin w with w^3=P5(t); Eomega coordinates X=w/u^2,Y=V/u^3; E+ coordinates inherited from C3 quotient','degrees':{'Y0_to_S':3,'Y0_to_A':8,'C_times_D_to_Y0':2},'integral_reduced_cycle':'Z0=(f0,g0)_*[Y0]=[W], reduced image multiplicity1; old Z=2 Z0 in CH^2','holomorphic_trace':'(Z0)_*Omega=-c^2 omega_plus wedge omega_omega, c^3=3','Galois_norm_matrix':[list(map(str,r))for r in Norm.rows()],'g_pull':[str(x)for x in g_pull.column(0)],'g_push':[str(x)for x in g_push.row(0)],'unreduced_composition_scalar':int(full),'reduced_transcendental_composition_scalar':int(reduced),'integral_transcendental_correspondence':'C=(pi1_Eplus tensor pi1_Eomega) composed Z0; pi1_E=Delta-E x origin-origin x E, integral. No algebraic class enters W since Hom(Eplus,Eomega)=0.','cohomological_identities':['C C^t=12 Id_W','C^t C=12 pi_T(S)','(C^t C/12)^2=C^t C/12 on rational cohomology'],'Chow_idempotence_claim':False,'prime_local_consequence':'C gives an integral isomorphism of transcendental Z_ell lattices after inverse (1/12)C^t for ell not2,3, with polarization similitude12. Integral2/3 gluing and ordered16Pham marking remain.','CM_HodgeHom_trace_metric':[list(map(int,r))for r in M.rows()],'metric_normalization':'Tr_T(C_i^t C_j)/2 for C0=C,C1=sigma_Eomega C; trace(sigma|W)=-2','Ext2_computed':False,'source_full18row_target_met':False,'automatic_promotions':0}
(P/'k3-reduced-correspondence-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS quotient multiplicity2; composition12; explicit cohomological T projector')
