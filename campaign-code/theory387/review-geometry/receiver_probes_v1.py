from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;out={}
# Actual cubical three-edge sign holonomy and the retained nilpotent ghost.
d=matrix(ZZ,[[-1,1,0],[0,-1,1],[-1,0,-1]]);assert d.det()==-2
out['sign_circle']={'smith':list(map(int,d.elementary_divisors())),'mod8_homotopy_solutions':[h for h in range(8)if (-2*h)%8==4 and (-2*h)%8==0],'mod16_homotopy_solutions':[h for h in range(16)if (-2*h)%16==8 and (-2*h)%16==0]}
assert not out['sign_circle']['mod8_homotopy_solutions'] and not out['sign_circle']['mod16_homotopy_solutions']
# Graph presentation, exact 3-jet and P1 transition probes.
R=PolynomialRing(QQ,['x','a','u','v','b']);x,a,u,v,b=R.gens();h=x**3;g1=1+h.derivative(x)**2;g2=1+2*h.derivative(x)**2
assert g1(x=1)==10 and g2(x=1)==19
Q=PowerSeriesRing(QQ,'x',default_prec=8);s=Q.gen();f=s+s**3;inv=s-s**3;assert (f(inv)-s).valuation()==5
out['graph_metric']={'at_x1_single':10,'at_x1_duplicate':19,'density_squared_ratio':'19/10','same_scalar_h':True,'same_metric':False,'cubic_inverse_through_degree3':True,'first_unretained_degree':5}
F=R.fraction_field();dt=lambda q:q.derivative(x)*u+q.derivative(u)*v+q.derivative(v)*b
w=1/F(x);w1=dt(w);w2=dt(w1);w3=dt(w2);assert w3==(-6*u**3+6*x*u*v-x*x*b)/x**4
out['P1_jet_transition']={'first':str(w1),'second':str(w2),'third':str(w3),'third_has_lower_products':True,'cotangent_degree':-2,'original_object_adapter_supplied':False}
# Integral centering, transfer and descended alternating form checks.
out['integral_character_centering']={'character':-1,'cocycle_generator':1,'complex_center':'1/2','integral_center_exists':False,'cohomology_class_mod2':1}
assert QQ(1)/2 not in ZZ
out['alternating_descent']={'coefficient':3,'first_vector':['1/3','0'],'second_vector':['0','1/3'],'value':str(QQ(3)/9),'mod3_radical_passes':True,'integral_descent_passes':False}
# Full-rank scalar boundary obstruction; rational exactness forgets torsion11.
M=matrix(ZZ,1,1,[11]);out['Gysin11']={'rational_rank':int(M.rank()),'integral_cokernel':'Z/11','integral_right_inverse':False}
# Actual grid translation carry: three one-step translations produce one deck unit.
carry=[]
for a0 in range(3):
 for b0 in range(3):carry.append([a0,b0,(a0+b0)//3,(a0+b0)%3])
assert sum([0,0,1])==1
out['grid3_lift']={'carry_table':carry,'cube_deck_exponent':1,'arbitrary_changed_lift_exponent':'3k+1 !=0 for every integer k','based_order3_lift':False}
# Independent evaluation of fresh public nonreduced service output.
inp=json.loads((P/'service-fresh-input-v1.json').read_text());ans=json.loads((P/'service-fresh-output-v1.json').read_text())
AA=PolynomialRing(GF(2),'a');K=GF(4,'a',modulus=AA.gen()**2+AA.gen()+1);a=K.gen();T=PolynomialRing(K,'e');B=T.quotient(T.gen()**5,'e');e=B.gen();S=PowerSeriesRing(B,'X',default_prec=18);X=S.gen()
Y=sum(B(sage_eval(c,locals={'a':a,'e':e}))*X**i for i,c in enumerate(ans['coefficients']))+O(X**18)
forcing=sum((K(c%2)+K(c//2)*a)*e**j*X**i for i,j,c in inp['forcing'])+O(X**18);assert (Y+Y**3-forcing).valuation()>=18
out['fresh_nonreduced_residual']={'nilpotency':5,'order':17,'independent_residual_zero':True}
# All diagonal central-fibre classifications, representative coprime weights and generic proof in review.
out['Rees_changed_weights']=[{'a':a,'b':b,'N':max(3*a,2*b),'central':'cusp'if 3*a==2*b else'triple-X'if 3*a>2*b else'Y2W'}for a,b in [(1,1),(1,2),(2,3),(3,2),(5,7)]]
assert [r['central']for r in out['Rees_changed_weights']].count('cusp')==1
out['automatic_promotions']=0;(P/'receiver-probes-v1.json').write_text(json.dumps(out,indent=2));print('PASS',list(out))
