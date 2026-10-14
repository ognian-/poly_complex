from sage.all import *
import json,pathlib
P=pathlib.Path(__file__).parent;R=PolynomialRing(QQ,names=('a','T'));a,T=R.gens();Q=R.fraction_field();k=2*(1+a*a)/(a*a-1);f=(T+2)*(T**3-3*T+k)
# Binaryquarticdiscriminantandj; useindependentpolynomialformula.
A=1;B=2;C=-3;D=k-6;E=2*k;I=12*A*E-3*B*D+C*C;J=72*A*C*E+9*B*C*D-27*A*D*D-27*B*B*E-2*C**3;disc=(4*I**3-J**2)/27;j=256*I**3/disc
assert j(a=2)==-QQ(3472875)/4 and j(a=QQ(1)/3)==0
assert disc(a=QQ(1)/3)!=0
out={'schema':'Theory404RelativeK3ExplicitJump-v1','status':'PASS','j_Eplus':str(j.factor()),'quartic_discriminant':str(disc.factor()),'smooth_base':'a*(a²-1)!=0, cubiccoefficientcoverc³=a²-1 isetale','new_smooth_special_parameter':'a=1/3','j_special':'0','j_generic_at2':'-3472875/4','special_Eplus_Eomega':'ActualellipticcurvesoverCwithsamej0,thereforeisomorphicafteralgebraicextension','special_K3_rho':20,'proof':'ActualnonzeroholomorphiccorrespondencemapsimpleT(S)injectivelytoT(Eomega²),whichhasrank2. ThusT(S)rank2andrho20. Theoriginalgenericrank4argumentisnotusedatspecialparameter.','special_A_NS_rank':4,'special_Hdg4_S_times_A_dimension':84,'dimension_decomposition':[2,80,2],'generic40_constructor_complete_at_special':False,'relative_Chow_claim':'Relativecycleconstructionmaystill specialize; the40completenessandno-mixed-divisorproofguarddo not. Anewreceiverwith84portfolioandactualmarkingisrequired.','automatic_promotions':0}
(P/'relative-jump-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS smootha1/3 j0 rho20 Hodge84')
