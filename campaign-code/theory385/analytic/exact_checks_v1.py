from pathlib import Path
import json,sympy as s
P=Path(__file__).resolve().parent
x,k,A,b,eps,eta,y=s.symbols('x k A b eps eta y',positive=True);f=x**(-k)
ode=s.simplify(x*s.diff(f,x,2)+(A-b*x)*s.diff(f,x)-(b*k+k*(k+1-A)/x)*f);assert ode==0
inverse=eta*s.exp(-y);jac=s.simplify(-s.diff(inverse,y));assert jac==inverse
w,z1,z2=s.symbols('w z1 z2',real=True);D=s.Matrix([[0,w],[w,0]]);B=s.diag(z1,z2);comm=D*B-B*D;assert s.simplify(comm-s.Matrix([[0,w*(z2-z1)],[w*(z1-z2),0]]))==s.zeros(2)
Y=s.symbols('Y');test=s.exp(-Y);target=s.simplify(Y*s.diff(test,Y,2)+(1-Y)*s.diff(test,Y));assert target==(2*Y-1)*s.exp(-Y)
q=s.Rational(1,3);c=(1-q)*q**(q/(1-q));star=q**(1/(1-q));assert s.simplify(star**q-star-c)==0
M=s.Matrix([[1,2],[0,1]]);v=s.Matrix([0,1]);assert (M*v).dot(M*v)==5
out=dict(status='exact-symbolic-checks-pass',CIR_joint_ODE=str(ode),conditional_inverse_Jacobian=str(jac),Dirac_commutator=str(comm),Gamma_generator_mismatch=str(target),rational_shape_envelope_stationary_value=str(c),contact_mode_energy_factor=5,authority='exact finite algebra; full analytic arguments are in primary-proofs-v1.md',automatic_promotions=0)
(P/'exact-primary-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS')
