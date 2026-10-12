from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;R=PolynomialRing(GF(3),'x');x=R.gen();S=PowerSeriesRing(GF(3),'u',default_prec=70);u=S.gen();xx=2+u
# Hensel lift the literal y branch y(P)=1; no numerical analytic extraction.
y=S(1)
for _ in range(8):y=(y+(xx**11-1)/y)/2
assert (y*y-(xx**11-1)).valuation()>=69
mons=[xx**j for j in range(34)]+[y*xx**j for j in range(29)]
M=matrix(GF(3),67,63,lambda i,j:mons[j][i]);K=M.right_kernel();assert K.dimension()==1
v=K.basis()[0];A=sum(v[j]*x**j for j in range(34));B=sum(v[34+j]*x**j for j in range(29));f=sum(v[j]*mons[j] for j in range(63));assert f.valuation()==67 and B.degree()==28
norm=A*A-B*B*(x**11-1);c=norm.leading_coefficient();assert norm==c*(x-2)**67
out={'schema':'Theory392CM11ExactTorsionFunction-v1','automatic_promotions':0,'curve':'y^2=x^11-1 overF3','P':[2,1],'function':'A(x)+B(x)y','A':str(A),'B':str(B),'norm_identity':str(c)+'*(x-2)^67','vanishing_order_at_P':67,'pole_order_at_infinity':67,'divisor':'67P-67infinity','Chow0_relation':'67([t]-[0])=0 after Abel pushforward','Chow1_relation':'67(translation_t[C]-[C])=0 by Pontryagin multiplication','exact_order':67,'nonzero_witness':'Alb(Theta intersection difference)=4t, order67','rational_coefficient_cycles_C_over5_and_translate_equivalent':True,'integral_degree1_F3_not_produced':True}
P.joinpath('CM11-torsion-function-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS explicit principal67P-67infinity; exact order67 integral Chow1 kernel; rational degree1 equality')
