import json
from sage.all import QQ,ComplexBallField
C=ComplexBallField(192);a=C(4).log();i=C(0,1);rows=[]
for z in [C(QQ(1)/16),C(QQ(1)/8,QQ(1)/7)]:
 lhs=1/((a*z).exp()-1);rhs=(-a*z/2).exp()*(1+i*a*z/(2*C.pi())).gamma()*(1-i*a*z/(2*C.pi())).gamma()/(a*z);defect=lhs-rhs;assert defect.contains_zero();rows.append({'z':str(z),'defect':str(defect),'contains_zero':True})
print(json.dumps({'schema':'Theory390ComplexGammaLeadingTrace-v1','status':'checked-two-complex-points','rows':rows,'proof':'Euler reflection gives the meromorphic identity; numerical points are controls only.','full_trace_finite_Gamma_identity':False,'automatic_promotions':0},indent=2))
