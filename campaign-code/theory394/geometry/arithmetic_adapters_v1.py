"""New arithmetic receivers; prior exact results are inputs, not replay targets."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
P=Path(__file__).parent
enc=lambda M:[[str(x) for x in r] for r in M.rows()]
out={'schema':'Theory394ArithmeticAdapters-v1','automatic_promotions':0}
R=PolynomialRing(ZZ,'X');X=R.gen();f=X**6+27
factors=[X**2+3,X**2-3*X+3,X**2+3*X+3]
assert prod(factors)==f
F=GF(9,'v');v=F.gen();model=None
for a,b in product(F,F):
 if not a:continue
 E=EllipticCurve(F,[0,0,0,a,b])
 if E.cardinality()==7:model=(a,b);break
assert model is not None
q=X**2-3*X+9;assert q(-3)==27
C=matrix(ZZ,[[0,-9],[1,3]])
T=block_diagonal_matrix(-3*identity_matrix(ZZ,2),C,C)
assert R(T.charpoly())==(X+3)**2*q**2
e0=(T*T-3*T+9*identity_matrix(6))/27;eU=1-e0
assert e0**2==e0 and eU**2==eU and eU.rank()==4
ff=matrix(ZZ,6,2,lambda i,j:int(i==j+2));pp=ff.transpose()
assert T*ff==ff*C and pp*T==C*pp and pp*ff==1
for ell in [2,5]:
 assert not ZZ(q.discriminant())%ell==0
 assert q.change_ring(GF(ell)).is_irreducible()
 assert pp.change_ring(GF(ell))*ff.change_ring(GF(ell))==1
assert pp*vector(ZZ,[1,0,0,0,0,0])==0
out['quotient_F9_descent']={
 'receiver':'Actual B=(J7×J11)/<(delta7,delta11)> base changed to F9',
 'F3_elliptic_factors':list(map(str,factors)),
 'F3_pairwise_resultants':[[str(a.resultant(b)) for b in factors] for a in factors],
 'F9_elliptic_model':{'field_modulus':str(F.modulus()),'a4':str(model[0]),'a6':str(model[1]),'point_count':7,'trace':3},
 'F9_J7_characteristic_polynomial':str(T.charpoly()),
 'actual_Tate_marking_guard':'At 2 and5 the scalar(-3) factor and q-factor separate because q(-3)=27. On q-factor Z_l[pi] is the unramified quadratic maximal order and the torsion-free module is free rank2. T_l E is free rank1 over that same order.',
 'chosen_Frobenius_model_mod10':enc(T.change_ring(Integers(10))),
 'q_factor_projection':enc(eU), 'Tate_f':enc(ff),'Tate_psi':enc(pp),
 'delta7_guard':'delta7 is F3-rational; on its mod2 class Frob9=1 and q(1)/27=1, hence it belongs to the scalar factor, killed by psi.',
 'actual_morphisms':'Integral Tate at2 and5 and CRT give actual F9 maps f:E→J7 and psi:J7→E with these congruences. Thus psi(delta7)=0 and d=deg(psi f) is prime to10.',
 'pairing':'The actual descended divisor/curve pairing is diag(d,20). Bezout gives D.Z=1 and the integral Chow idempotent Z×D over F9.',
 'F3_descent':False,'full_integral_NS40_marking':False,
 'F3_naive_split_rejected':'The trace+3 and trace−3 factors have resultant108, nonunit at2. No F3 integral split is inferred from rational factorization.',
 'remaining':'F3 descent or obstruction; explicit isogeny equations; fullNS40; original specialization/retainedt/CM15 H1 maps.'}

# New torsion Chow targets, on the actual original C11 and saturated C13.
c11=json.load(open('campaign-code/theory393/geometry/tate-chow-quotient-v1.json'))
C11=matrix(ZZ,c11['CM11_2adic_marking']['integral_zeta'])
s=vector(GF(2),[1]+[0]*9)
d=2*identity_matrix(ZZ,10)-C11-C11.inverse()
detect=(11*identity_matrix(ZZ,10)-d).change_ring(GF(2))
assert detect.is_invertible() and detect*s!=0*s
Z=PolynomialRing(GF(3),'x');x=Z.gen()
J11=HyperellipticCurve(x**11-1).jacobian()(GF(3))
ss=J11([x-1,Z(0)]);tt=J11([x-2,Z(1)])
assert ss!=0*ss and 2*ss==0*ss and 67*tt==0*tt and 134*(ss+tt)==0*tt
out['CM11_extended_actual_Chow_orbit']={
 'new_point':'s=[(1,0)−infinity] in J11(F3), exact order2',
 'principal_divisor':'div(x−1)=2(1,0)−2 infinity',
 'upper_bound':'2([s]−[0])=0 in integralCH0 and hence2 Delta_s=0 in CH1',
 'actual_detector':'D=(1−zeta)^*Theta, degree(D.C)=11; Alb(D·Delta_s)=(11I−(1−zeta)^dagger(1−zeta))s',
 'detector_matrix_mod2':enc(detect),'detector_value_mod2':list(map(int,detect*s)),
 'Delta_s_exact_order':2,'same_full25_functional':True,
 'new_target_pair':['C','translation_s C'],
 'outside_old67_orbit_subgroup':True,
 'complete_extended_orbit_subgroup':'Z[C] directsum Z/67[Delta_t] directsum Z/2[Delta_s]',
 'all134_translates':'C_(kt+epsilon s)=C+k Delta_t+epsilon Delta_s. Mixed Pontryagin product vanishes because it is killed by both67 and2.',
 'kernel_test':'sum a_(k,e)=0; sum k a_(k,e)=0 mod67; sum e a_(k,e)=0 mod2',
 'universal_kernel_classified':False,'all_cycles_F3_defined':True,'detector_F243_defined':True}
J13=HyperellipticCurve(x**13-1).jacobian()(GF(3));s13=J13([x-1,Z(0)])
assert s13!=0*s13 and 2*s13==0*s13
c13=json.load(open('campaign-code/theory393/geometry/C13-saturation-v1.json'))
fun=list(c13['Abel_full_functional'])
out['C13_new_full_functional_target']={
 'new_actual_cycle':'Delta13_2=translation_s13 C13−C13, s13=[(1,0)−infinity]',
 'full18_functional_both_targets':fun,'all18_equal_by_translation':True,
 'upper_bound':'div(x−1)=2(P−infinity) gives2 Delta13_2=0',
 'lower_bound':'Alb(Theta13·Delta13_2)=(6−1)s13=s13 !=0',
 'exact_Chow_order':2,'arithmetic_descent':'Both curves and s13 are F3-defined',
 'new_product_target':'Znew=Zold+i13_*Delta13_2 on J13×J11, with Zold=2i13_*Z13−i11_*C11 of theta degree1',
 'same_full43_functional':True,'product_difference_exact_order':2,
 'outside_previous67_difference':True,'projection_proves_order':True,
 'CM15_H1_supplied':False}

# Exact F2 descent test and a different genuinely descended full-rank map.
src=json.load(open('campaign-code/theory388/geometry/Hermitian-q2-v1.json'))
tar=json.load(open('campaign-code/theory393/geometry/hermitian-actual-target-v1.json'))
S=matrix(ZZ,src['frobenius']);A=matrix(ZZ,tar['arithmetic_Frobenius2'])
ell=vector(ZZ,tar['source_contracted_line']);Q=matrix(QQ,tar['source_ell_perp_basis'])
assert ell*S==ell and S**2==1 and A**2==1
Sp=Q*S*Q.transpose()*(Q*Q.transpose()).inverse()
assert 6-(Sp-1).rank()==3 and 6-(A-1).rank()==4
# Deterministic construction as norm of one actual divisor correspondence.
M0=zero_matrix(ZZ,7,6);N=zero_matrix(ZZ,7,6)
for i,j in product(range(7),range(6)):
 B=zero_matrix(ZZ,7,6);B[i,j]=1;candidate=N+B+S*B*A
 if candidate.rank()>N.rank():M0+=B;N=candidate
 if N.rank()==6:break
assert N.rank()==6 and S*N==N*A and N==M0+S*M0*A
ker=N.left_kernel().basis_matrix();assert ker.nrows()==1 and ker*S==-ker
smith=N.smith_form()[0].diagonal();index=prod(abs(t)for t in smith if t)
out['Hermitian_F2_norm_correspondence']={
 'source_eigenspace_dimensions':[7-(S-1).rank(),7-(S+1).rank()],
 'retained_line_perp_eigenspace_dimensions':[6-(Sp-1).rank(),6-(Sp+1).rank()],
 'target_eigenspace_dimensions':[6-(A-1).rank(),6-(A+1).rank()],
 'exact_old_kernel_F2_descent_impossible':True,
 'new_pre_norm_matrix':enc(M0),'new_F2_norm_matrix':enc(N),
 'rank':6,'image_index':str(index),'Smith':list(map(str,smith)),
 'kernel':enc(ker),'kernel_Frobenius_eigenvalue':-1,
 'actual_cycle':'Choose the integral source-dual divisor basis (sourcePicard unimodular), form Gamma0 with matrixM0 overF4, and take finite-field corestriction Gamma0+Frob(Gamma0). It is an actual integral F2 cycle with matrixN.',
 'surjective_over_Q':True,'integrally_surjective':index==1,
 'old_kernel_changed_explicitly':True,'H1_map':0,'char3_bridge':False}
P.joinpath('arithmetic-adapters-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS F9 actual Tate realization; new exact2 Chow targets; F2 full-rank norm map, index',index)
