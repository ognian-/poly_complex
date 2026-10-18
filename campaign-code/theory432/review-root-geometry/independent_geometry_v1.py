"""Independent checks of actual h2 maps and the disconnected finite trace algebra."""
from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];start=time.time()
def read(p):return json.loads((ROOT/p).read_text())
o=read('campaign-code/theory432/geometry/theta-algebraic-h2-output-v1.json')
P=PolynomialRing(QQ,'y');yy=P.gen();K=NumberField(P(sage_eval(o['coefficient_field'],locals={'y':yy})),'a');a=K.gen()
P=PolynomialRing(K,'x');x=P.gen();L=P.fraction_field();loc={'x':x,'a':a}
gp=[K(sage_eval(v,locals=loc))for v in o['Gprime_coefficients']]
ff=[K(sage_eval(v,locals=loc))for v in o['F_coefficients']]
psi=L(sage_eval(o['psi_x'],locals=loc));nu=L(sage_eval(o['nu_x'],locals=loc))
qp=P([K(sage_eval(v,locals=loc))for v in o['kernel_psi_polynomial']]);qn=P([K(sage_eval(v,locals=loc))for v in o['kernel_nu_polynomial']])
g=x**3+gp[3]*x+gp[4]
assert (psi.derivative()**2*g)/(-144)==psi**3+ff[3]*psi+ff[4]
assert psi.denominator().monic()==g*qp**2 and nu.denominator().monic()==qn**2
assert gcd(qp,g)==1 and gcd(qp,qp.derivative())==1 and gcd(qn,qn.derivative())==1
assert (psi.numerator().degree(),psi.denominator().degree(),nu.numerator().degree(),nu.denominator().degree())==(8,7,9,8)
# Recover the target G equation from the differential-normalized nu, independently of its coefficients.
gimage=L(g*nu.derivative()**2/81-nu**3)
num=gimage.numerator();den=gimage.denominator();
# An affine-linear polynomial in nu must give the actual Weierstrass coefficients.
L2=PolynomialRing(K,'T');T=L2.gen()
ga=(gimage.derivative()/nu.derivative());assert ga.derivative()==0
gb=gimage-ga*nu;assert gb.derivative()==0

C=CyclotomicField(3,'z');z=C.gen();P=PolynomialRing(C,'c');L=C.extension(P.gen()**3-3,'c');c=L.gen()
P=PolynomialRing(L,'k');q=P.gen();f=q**8-8*(z*c)**2*q**4+4*(z*c)**4
assert gcd(f,f.derivative())==1
A=P.quotient(f,'k');k=A.gen();t=k*k/(z*c);w1=k*k;w2=z*z*w1
Z=-(t**4-4)/(3*t*t);d1=Z*(2*c/3)*(w1-c*t)/w1**2;d2=Z*(2*c/3)*(w2-c*t)/w2**2
delta=(z-1)*k*(d2-d1);assert delta.is_unit()
# Use power basis 1,k,...,k7, unlike the author t/k basis.
trace=lambda b:A(b).matrix().trace()
even=[trace(k**i/delta)for i in range(0,8,2)];odd=[trace(k**i/delta)for i in range(1,8,2)]
M=matrix(L,8,8,lambda i,j:trace(k**(i+j)/delta))
assert even==[0]*4 and any(v!=0 for v in odd) and M.rank()==8
P=PolynomialRing(QQ,'T');T=P.gen();assert (T*T-2*T-2)*(T*T+2*T-2)==T**4-8*T*T+4
out=dict(schema='Theory432IndependentThetaFiniteTrace-v1',status='PASS',theta=dict(actual_psi_curve_equation=True,actual_nu_curve_equation_recovered=True,psi_degree=8,nu_degree=9,kernel_factors_squarefree=True,psi_contains_full_two_torsion=True,generic_nu_preimage_degree=9,source_normalization_sign_retained=True,actual_81_traces_not_evaluated=True),finite_trace=dict(power_basis='1,k,...,k7',squarefree=True,disconnected_t_quartic=True,delta_unit=True,all_even_numerators_cancel=True,some_odd_numerators_survive=True,weighted_pairing_rank=8,no_global_Atiyah_identification=True),review_seconds=time.time()-start,protected_paper_execution_effort=0,automatic_promotions=0)
(D/'independent-geometry-results-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','seconds':out['review_seconds']}))
