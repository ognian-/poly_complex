"""Exact interval obstructions for genuinely quadratic-y stationary streams."""
import sympy as S,ast
from pathlib import Path
from fractions import Fraction
from service_common_v1 import run,pin
r,y=S.symbols('r y',positive=True);A=S.Function('A')(r);B=S.Function('B')(r);C=S.Function('C')(r);p=Path('campaign-code/theory424/analytic/physical_gaussian_jet_v1.py');node=next(n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='curl');ns=dict(S=S,r=r,y=y);exec(compile(ast.Module(body=[node],type_ignores=[]),str(p),'exec'),ns)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','amplitude','branch'}or z['schema']!='Theory432PhysicalQuadraticRequest-v1'or z['receiver']!='original-rho-r-force-0-rminus1-quadratic-y-stationary-stream':raise ValueError('exact original forced quadratic stream required')
 if type(z['amplitude'])is not int or z['amplitude']not in[1,2,3]or z['branch']not in['constant-A-all-analytic-B-C','power-three-halves-B-minus-half']:raise ValueError('frozen nonzero amplitudes and analytic branch required')
 a=S.Integer(z['amplitude']);co=S.Poly(ns['curl'](A*y*y+B*y+C),y);coef={n:co.coeff_monomial(y**n)for n in range(4)};c0,c2,c3,b0,b2,b3=S.symbols('c0 c2 c3 b0 b2 b3')
 if z['branch']=='constant-A-all-analytic-B-C':
  aa=a;bb=b0+b2*r*r+b3*r**3;cc=-2*a*r*r*S.log(r)+c0+c2*r*r+c3*r**3+b2*b2*r**4/(4*a)+3*b2*b3*r**5/(10*a)+b3*b3*r**6/(8*a)
  qs=[S.simplify(coef[n].subs({A:aa,B:bb,C:cc}).doit())for n in range(4)];assert qs[1:]==[0,0,0]
  logcoeff=S.expand(qs[0]).coeff(S.log(r));assert S.simplify(logcoeff+8*a*b2+24*a*b3*r)==0
  residual=S.simplify(qs[0].subs({b2:0,b3:0}));assert residual==2*a/r**2-1
  proof='The cubic coefficient vanishes. The quadratic coefficient forces B=b0+b2*r²+b3*r³ on every positive interval. The linear coefficient forces the displayed complete C family. In the constant coefficient, independence of log(r) over rational functions forces b2=b3=0, leaving2a/r²−1, which cannot vanish on an open interval for nonzero constanta. Thus this whole nonlinear-y family fails the original force, not only its jets.'
 else:
  aa=a*r**S.Rational(3,2);bb=-S.Rational(1,2);cc=c0+c2*r**S.Rational(3,2)+c3*r**S.Rational(7,2)+a*S.Rational(1,7)*r**S.Rational(7,2)*S.log(r)
  qs=[S.simplify(coef[n].subs({A:aa,B:bb,C:cc}).doit())for n in range(4)];assert qs[1:]==[0,0,0];logcoeff=S.expand(qs[0]).coeff(S.log(r));assert logcoeff!=0;residual=qs[0]
  proof='The cubic and quadratic coefficients vanish for A=a*r^(3/2),B=−1/2. The linear coefficient is an Euler equation whose complete C family is displayed. The remaining force curl has nonzero log(r)/sqrt(r) coefficient, so no choice of its three integration constants yields a solution on any positive interval. General nonconstantB in this A branch remains open.'
 return dict(schema='Theory432PhysicalQuadraticOutput-v1',status='PASS',request=z,stream_A=str(aa),forced_B=str(bb),forced_C=str(cc),three_high_curl_coefficients_zero=True,remaining_force_curl=str(residual),log_coefficient=str(logcoeff),proof=proof,actual_velocity='u_r=(2A(r)y+B(r))/r, u_y=−(Aprim(r)y²+Bprim(r)y+Cprim(r))/r. Equal initial radii now have y-dependent radial velocities, so the old linear-y uniqueness obstruction is not being replayed.',momentum_residual='rho*(u dot grad)u−div(rho grad u)−(0,r−1), rho=r, viscosity1. Its curl must vanish for a pressure to exist.',source_function=pin(p),original_endpoint_data=pin('campaign-code/theory429/analytic/physical-output-v1.json'),remaining='General nonconstant quadraticA,B,C satisfying all four curl equations; higher-y or higher-coordinate physical realization and all12 common-time endpoints, pressure/boundary/global continuation and iid clock. No impossibility for the general stationary problem.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
