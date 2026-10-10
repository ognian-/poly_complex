from pathlib import Path
from sympy import symbols,Matrix,diff,simplify,exp,sin,cos,integrate,pi,Rational,sqrt,gamma
import json
O=Path(__file__).resolve().parent
x,y,z,w=symbols('x y z w',real=True);rho=1+x*x+y*y+z*z
def bracket(f,g,h):return simplify(Matrix([[diff(a,t)for t in [x,y,z]]for a in [f,g,h]]).det()/rho)
inner=bracket(x,y,z);nested=bracket(x,y,inner);assert simplify(nested+2*z/rho**3)==0
assert nested!=0 and bracket(y,x,z)==-inner
fields=dict(density=str(rho),inner=str(inner),nested=str(nested),flat_divergence=str(diff(1/rho,z)),density_divergence=str(simplify(diff(rho/rho,z)/rho)))
assert fields['density_divergence']=='0'
# Genuinely weighted adjoint on a periodic compact carrier, no empty unit ball.
mu=2+cos(x);v=1/mu;adjoint_defect=simplify(diff(mu*v,x)/mu);assert adjoint_defect==0
fixed_v_defect=simplify(diff(mu,x)/mu);assert fixed_v_defect!=0
f=sin(x);u=cos(x)
pair=integrate(mu*v*diff(f,x)*u,(x,-pi,pi))+integrate(mu*v*f*diff(u,x),(x,-pi,pi));assert pair==0
norm=integrate((f*f+diff(f,x)**2),(x,-pi,pi));assert norm==2*pi
# Full ordinary nonlinear jet, not its top quotient.
w0,w1,w2,w3,w4=symbols('w0 w1 w2 w3 w4');jets=[w0,w1,w2,w3,w4]
def Dt(t):return sum(diff(t,jets[k])*jets[k+1]for k in range(4))
F=w0+w0**3;js=[F]
for n in range(1,5):js.append(simplify(Dt(js[-1])))
assert simplify(js[3]-(1+3*w0*w0)*w3-18*w0*w1*w2-6*w1**3)==0
assert js[3].subs({w0:0,w1:1,w2:0,w3:0})==6
assert js[4].subs({w0:0,w1:1,w2:1,w3:0,w4:0})==36
# Actual algebraic inverse graph point x=5/8,y=1/2, s=4/7.
s=Rational(4,7);g1=1+s*s;g3=1+3*s*s;assert g1==Rational(65,49)and g3==Rational(97,49)
# Fresh atom weighted-Stein calculation: inverse weighting invalidates zero mean.
t=symbols('t',positive=True);feature=exp(-2*t)*(t-Rational(1,3));unweighted=integrate(feature*exp(-t),(t,0,float('inf')));weighted=integrate(t**(-Rational(1,2))*feature*exp(-t),(t,0,float('inf')))
assert unweighted==0 and simplify(weighted+sqrt(pi)/(2*3**Rational(3,2)))==0
out=dict(schema='theory370-crossline-receiver-guards-v1',status='PASS',density_bracket=fields,weighted_PDE=dict(carrier='S1 periodic smooth functions',density=str(mu),transport=str(v),weighted_adjoint_defect=str(adjoint_defect),fixed_velocity_defect=str(fixed_v_defect),actual_pairing_sum=str(pair),nonempty_H1_squared_norm=str(norm),interval_control='zero endpoint flux and (mu v)prime=0 forces v=0 on a connected interval'),full_nonlinear_jets=list(map(str,js)),retained_inverse_graph=dict(point_x='5/8',point_y='1/2',s='4/7',g1=str(g1),g3=str(g3),volume_ratio=str(sqrt(g3/g1)),projection='actual diffeomorphism, not metric isometry'),weighted_Stein=dict(atom='Exp1',s=2,inverse_power='1/2',unweighted=str(unweighted),weighted=str(weighted),nonzero=True),authority='receiver-local exact symbolic plus direct smooth integrations on explicit periodic carrier',non_claims=['original prescribed force','original multidimensional PDE observer','real graph state/heat equivalence','native Nambu/EML interpretation','whole actual clock law identified with atom'])
(O/'crossline-guards-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',density_nested=str(nested),periodic_adjoint=0,thirdjet_critical_lowerterm=6,fourthjet_lowerterm=36,weighted_Stein=str(weighted))))
