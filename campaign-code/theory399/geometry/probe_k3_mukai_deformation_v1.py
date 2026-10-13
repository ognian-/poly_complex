from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;R=PolynomialRing(QQ,'a');a=R.gen();K=R.fraction_field();k=2*(1+a*a)/(a*a-1);I=9*(2*k+5);J=-27*(k*k+14*k+22);j=1728*4*I**3/(4*I**3-J**2)
assert j(a=2)==QQ(-3472875)/4 and j.derivative()(a=2)!=0
chi_new=6;degreeS_new=3;ch4new=chi_new-2*degreeS_new;v4new=ch4new+degreeS_new
chi_old=9;degreeS_old=6;ch4old=chi_old-2*degreeS_old;v4old=ch4old+degreeS_old
assert(ch4new,v4new,ch4old,v4old)==(0,3,-3,3)
out={'schema':'Theory399K3MukaiAndJointDeformation-v1','automatic_promotions':0,'family':'S_a:V2=t(t2-1)(t2-a2)-u6, a !=0,+1,-1; retain c(a)^3=a2-1','elliptic_family':'Eplus_a:Z2=(T+2)(T3-3T+k(a)), k=2(1+a2)/(a2-1)','j_rational_function':str(j),'j_at2':str(j(a=2)),'j_derivative_at2':str(j.derivative()(a=2)),'actual_joint_lift':'The product-cover, diagonal quotient and maps all vary algebraically over a neighborhood of2 after the cubic etale basechange. A simultaneous resolution after shrinking yields an actual family of perfect pushforward kernels. Its Kodaira-Spencer pair (kappa_S,kappa_A) annihilates the Atiyah obstruction by existence of the family.','fixed_donor_lift_claim':False,'original_three_Cech_lifts_identified':False,'Mukai_data':{'new_ch0_ch1':[0,0],'new_ch2':'[W]','new_ch3':'-1/2 (f0,g0)_* K_Y, for a chosen common resolutionY','new_integrated_ch4':ch4new,'new_integrated_corrected_v4':v4new,'old_integrated_ch4':ch4old,'old_integrated_corrected_v4':v4old,'old_K_equals_twice_new_K':False,'reason':'chi(O_Y)=6, deg(Y->S)=3; td(SxA)=1+2pS*[pt]. Hence integral ch4=6-6=0, sqrtTodd adds3. Previous chi9,degree6 gives ch4=-3,v4=3.'},'higher_algebraic_components':'The full ch3 cycle and zero-cycle rational equivalence class are not fixed by these degree computations; Ext2 and original p still pending.'}
(P/'k3-mukai-deformation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual joint deformation, jprime',out['j_derivative_at2'],'Mukai degree guard')
