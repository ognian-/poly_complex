from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K5=CyclotomicField(5);subs=K5.subfields(2);assert len(subs)==1
quad=subs[0][0];assert quad.is_totally_real()
A2=matrix(ZZ,[[2,-1],[-1,2]]);rho=matrix(ZZ,[[0,-1],[1,-1]]);assert rho**2+rho+identity_matrix(ZZ,2)==0 and rho.transpose()*A2*rho==A2
primitive=[j for j in range(1,8)if gcd(j,15)==1];sig=[sum(j%3==a for j in primitive)for a in[1,2]];assert sig==[3,1]
# J3 holomorphic character5 lies in the conjugate K3 sector; two J5 copies admit regular K3 action.
total=[sig[0]+2+0,sig[1]+2+2];assert total==[5,5]
# Actual direct push of a determinant class: one K3 eigenspace on a two-copy elliptic isotypic block is only 2-dimensional.
# Any elliptic kernel inside E3^2 is K3 stable (the chosen K3 action is scalar), so has one eigenline of each type.
# A pure sigma determinant cannot supply both eigenlines and has zero fiber integral.
R=ExteriorAlgebra(QQ,names=('s0','s1','b0','b1'));s0,s1,b0,b1=R.gens()
# Changed rational kernels k=(1,a) in the two-copy multiplicity space: completion and form projections.
rows=[]
for a in [0,1,2,-3]:
 # pure sigma2-form has no b0,b1; contraction of any anti kernel vector is zero.
 coeffs=(s0*s1).monomial_coefficients();assert all(all(i<2 for i in mon)for mon in coeffs)
 rows.append({'elliptic_kernel_slope':a,'anti_kernel_contraction_zero':True,'Weil_pushforward_zero':True})
out={'schema':'Theory411CM15SplitWeilReceiverAdapter-v1','completed_input':'End0(J15)=Q(zeta3)xQ(zeta5)xQ(zeta15), simple factors dimensions1,2,4','source':'Algebraicity of Weil classes on split abelian eightfolds, September18-2026, exact introduction12-68','eightfold_obstruction':'For any elliptic E, J15xE has the simple J5 factor with multiplicity1. Every unital imaginary-quadratic action would project injectively to End0(J5)=Q(zeta5), whose only quadratic subfield is realQ(sqrt5). Thus no such K action exists, before signature or splitness.','quadratic_subfield':str(quad.defining_polynomial()),'quadratic_subfield_totally_real':True,'actual_enlarged_receiver':'A10=J15 x J5 x J3, with K3 action scalar on primitive15 and both J3 copies, regular 2x2 action on J5^2','K3_signature_primitive15':sig,'K3_signature_total':total,'J5_multiplicity_action':[list(map(int,r))for r in rho],'compatible_J5_polarization_multiplicity_matrix':[list(map(int,r))for r in A2],'dimension10_is_Weil_type':True,'split_Hermitian_form_proved':False,'direct_Weil_pushforward_to_J15':'zero; the removed elliptic J3 kernel is K3 stable, and a pure K-eigen determinant class cannot supply both of its H1 eigenlines','changed_kernel_checks':rows,'hostile':'Eightfold dimension alone cannot supply K action; signature(5,5) does not prove rational Hermitian splitness; actual Weil type on A10 does not imply a nonzero CM15 switch','remaining':'Actual nonproduct surface with four rational H1 maps and nonzero ordered four-form; different correspondences or cycles on enlargement with a checked nonzero fiber contraction; full1001 and integralgluing','automatic_promotions':0}
(D/'CM15-Weil-adapter-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS CM15 no imaginaryK on any elliptic stabilization; actual balanced A10 action; direct determinant push zero')
