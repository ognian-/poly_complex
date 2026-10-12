from sage.all import *
import os
os.chdir("/home/ogi-agent/github/poly_complex")
from pathlib import Path
import json,hashlib
P=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory390/geometry')
s=Path('campaign-code/theory388/geometry/cm11_order_pairing_v1.py').read_text()
exec(s.split('old=json.load')[0].split('P=Path(__file__).parent;t0=time.time();')[1])
d=json.load(open('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json'));old=json.load(open('campaign-code/theory388/geometry/CM11-order-pairing-v1.json'))
L=matrix(QQ,d['divisor_lattice_basis']);G=matrix(QQ,old['rosati_gram']);F=matrix(QQ,old['divisor_action']);T=matrix(QQ,d['divisor_action'])
# Genuine Abel C / 5 on all 25 marked ambient NS divisors.
c=vector(QQ,G.row(0));pair=c*L.transpose();rat=pair/5
assert c[0]==5 and pair.denominator()==1 and rat.denominator()==5
assert rat*T.transpose()==rat
# Genuine new F243 endomorphism image and its Chow arithmetic transfer.
h=add([1/(1-z)]+[K(0)]*4,[K(0),1/(1-z**3),K(0),K(0),K(0)])
assert mul(h,add(one,[-x for x in mon(1,0)]))==add(pi,one)
hfun=dcoord(mul(h,adj(h)))*G;hnorm=sum((hfun*(F**(-j)).transpose()for j in range(5)),vector(QQ,[0]*25))
assert (hfun*L.transpose()).denominator()==1 and hnorm*F.inverse().transpose()==hnorm
normpair=hnorm*L.transpose();assert normpair.denominator()==1
# Entire geometric rank5 char-zero real cyclotomic divisor submodule specializes literally.
sp=identity_matrix(QQ,25)[:5,:]*L.inverse();assert sp.denominator()==1
sp=sp.change_ring(ZZ);smith=list(map(int,sp.elementary_divisors()));assert all(v==1 for v in smith)
F0=F[:5,:5];assert sp*T==F0*sp
# Actual multiplication maps [2]^* and [5]^* act by squares on NS.
N=sum((T**j for j in range(5)),zero_matrix(QQ,25));R=N/5
maps=[]
for m in [2,5]:
 pull=m*m*identity_matrix(QQ,25);scaled=pull*R
 maps.append({'abelian_multiplication':m,'NS_pullback_scalar':m*m,'scaled_Reynolds_denominator':int(scaled.denominator()),'connecting_class_multiplier_mod5':int(m*m%5),'retraction_on_fixed':m*m==1})
assert maps[0]['scaled_Reynolds_denominator']==5 and maps[1]['scaled_Reynolds_denominator']==1
out={'schema':'Theory390CM11RationalChowSpecialization-v1','automatic_promotions':0,'authority':'exact computation plus written geometric constructions; not a classification of Chow groups','full_NS_rational_C_over5_pairings':list(map(str,rat)),'full_NS_Abel_C_pairings':list(map(str,pair)),'denominator_exactly':5,'F3_defined_rational_Chow_cycle':'(1/5) i_*[C], with Abel map at rational infinity','new_h_curve_F243_full_NS_pairings':list(map(str,hfun*L.transpose())),'new_h_curve_theta_degree':str(hfun[0]),'new_integral_Chow_norm_full_NS_pairings':list(map(str,normpair)),'new_integral_Chow_norm_theta_degree':str(hnorm[0]),'actual_Chow_norm':'p_* (h_*[C_F243]) for p:A_F243→A_F3; base change is sum of five arithmetic conjugates','Chow_relation_claimed_from_numeric_equality':False,'specialization':{'source':'J(y²=x¹¹−1) over W(F243) with Teichmueller ζ11 and rational infinity','specialization_matrix_rank5_to_full_NS25':[list(map(int,r))for r in sp],'smith':smith,'free_cokernel_rank':20,'arithmetic_F3_square':True,'actual_divisor_marking':'theta, zeta^k+zeta^-k = (1+zeta^k)^*theta−2theta for k=1..4','full_NS_ranks_identified':False,'H1_marking_for_all_power_relation_missing':True},'changed_actual_multiplication_diagrams':maps,'hostiles':[{'claim':'C/5 is integral on full NS','rejected_by_denominator':5},{'claim':'rank5 characteristic-zero NS exhausts special NS','rejected_by_free_cokernel_rank':20},{'claim':'[5]^* scaled Reynolds is a retraction','rejected_by_fixed_scalar':25}],'missing_Chow_data':'No assertion that the norm equals any other Chow cycle with equal numerical vector; need rational-equivalence witness in ker(CH1→Hom(NS,Z)) and specified original target functional.','native_composable':False,'invocation':'sage campaign-code/theory390/geometry/cm11_rational_chow_specialization_v1.py'}
P.joinpath('CM11-rational-chow-specialization-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS C/5 all25 denominator5, h norm theta',hnorm[0],'; specialization smith',smith)
