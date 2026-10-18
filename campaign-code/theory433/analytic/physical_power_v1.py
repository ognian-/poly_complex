"""Exact reduction of all pure-power quadratic leading streams; lower modes retained."""
import sympy as S,ast
from service_common_v1 import run,pin
from pathlib import Path
r,y=S.symbols('r y',positive=True);P=Path('campaign-code/theory424/analytic/physical_gaussian_jet_v1.py');node=next(n for n in ast.parse(P.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='curl');ns=dict(S=S,r=r,y=y);exec(compile(ast.Module(body=[node],type_ignores=[]),str(P),'exec'),ns)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','amplitude','translation'}or z['schema']!='Theory433PhysicalPowerRequest-v1'or z['receiver']!='actual-rho-r-quadratic-y-pure-power-leading':raise ValueError('actual forced stream receiver required')
 if any(type(z[k])is not int or not -3<=z[k]<=3 for k in ['amplitude','translation'])or z['amplitude']==0:raise ValueError('bounded nonzero leading amplitude and translation required')
 a,p=S.symbols('a p',real=True,nonzero=True);A=S.Function('A')(r);B=S.Function('B')(r);C=S.Function('C')(r);co=S.Poly(ns['curl'](A*y*y+B*y+C),y);top=S.factor(co.nth(3).subs(A,a*r**p).doit());assert S.simplify(top-4*a*a*p*r**(2*p-4)*(2*p-3))==0
 q=S.symbols('q');ind=S.factor(32*q*(q-1)*(q-2)-88*q*(q-1)+40*q+18);assert S.expand(ind-2*(2*q-3)*(8*q*q-34*q-3))==0
 aa=S.Integer(z['amplitude']);bb=S.Integer(z['translation']);c0,c2,c3=S.symbols('c0 c2 c3');Av=aa*r**S.Rational(3,2);Bv=bb*r**S.Rational(3,2)-S.Rational(1,2);Cv=c0+c2*r**S.Rational(3,2)+c3*r**S.Rational(7,2)+aa*r**S.Rational(7,2)*S.log(r)/7
 actual=S.Poly(ns['curl'](Av*y*y+Bv*y+Cv),y);assert all(S.simplify(actual.nth(i))==0 for i in [1,2,3]);res=S.expand(actual.nth(0));assert S.simplify(res.coeff(S.log(r))-3*aa/(4*S.sqrt(r)))==0
 return dict(schema='Theory433PhysicalPowerOutput-v1',status='PASS',request=z,leading_power_residual=str(top),necessary_exponents=['0','3/2'],all_analytic_B_in_three_halves_branch='B(r)=-1/2+b0*r^(3/2)+bminus*r^((17-sqrt(313))/8)+bplus*r^((17+sqrt(313))/8)',indicial_polynomial=str(ind),translated_family_residual=str(res),translated_family_excluded_on_open_positive_interval=True,precise_remaining_system='For either or both irrational B modes nonzero, solve the forced third-order linear Euler equation for C from the y coefficient, then impose the constant curl coefficient. General non-power A satisfies the original nonlinear leading ODE; it is not excluded.',remaining='No unrestricted quadratic-y obstruction, all12 initialized common-time endpoint solution, global pressure/boundary condition or physical iid clock. Old time-dependent kinematics and local linear-y family remain complete.',actual_force_source=pin(P),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
