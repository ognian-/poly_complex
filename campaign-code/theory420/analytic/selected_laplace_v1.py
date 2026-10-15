"""Certified integer-Gamma-selected Laplace values via derivative jets of the actual clock."""
from sage.all import *
from pathlib import Path
import importlib.util,json,sys
sp=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(sp);sp.loader.exec_module(clock)
R=RealBallField(220);C=ComplexBallField(220);b=QQ(3)/4

def jet(z,u,n):
 if not z.real().lower()>0:raise ValueError('strict positive real jet argument')
 eps=QQ(1)/10**18;T=QQ(64);ls=[(-u*clock.psi(z)).exp()];derivs=[]
 for j in range(1,n+1):
  def f(y,analytic):
   den=y*y+b*z
   if analytic and den.contains_zero():return C(NaN)
   return (-y).exp()*(b/den)**j
  I=C.integral(f,eps,T,abs_tol=QQ(1)/10**28,rel_tol=QQ(1)/10**25,eval_limit=100000,depth_limit=60)
  bound=(R(eps)+(-R(T)).exp())/R(z.real().lower())**j
  pad=R(0,bound.upper());I+=C(pad,pad)
  derivs.append(-u*QQ(1)/2*(-1)**(j-1)*factorial(j-1)*I)
 for j in range(1,n+1):ls.append(sum(binomial(j-1,k-1)*derivs[k-1]*ls[j-k]for k in range(1,j+1)))
 return ls

def evaluate(req):
 keys={'schema','receiver','u','a','s_real','s_imag','absolute_error'}
 if type(req)is not dict or set(req)!=keys or req['schema']!='Theory420SelectedLaplaceRequest-v1'or req['receiver']!='original-k1-r2-Gamma-selected-law':raise ValueError('exact schema and selected-law receiver required')
 u,a,sr,si,err=[clock.rat(req[k])for k in ['u','a','s_real','s_imag','absolute_error']]
 if not a in [1,2,3,4]or not QQ(1)/4<=u<=12 or not 0<=sr<=3 or abs(si)>1 or(sr==0 and si!=0):raise ValueError('integer a1..4;u1/4..12;Re(s)0..3;|Im(s)|<=1;zero-real only at0')
 if not QQ(1)/10**10<=err<=QQ(1)/10**4:raise ValueError('bounded absolute error1e-10..1e-4')
 def numerator(z):
  L=C(1)if z==0 else(-u*clock.psi(z)).exp();J=jet(z+1,u,int(a)-1)
  return L-sum((-1)**j*J[j]/factorial(j)for j in range(int(a)))
 norm=numerator(C(0));z=C(sr,si);num=numerator(z)
 if not norm.real().lower()>0 or not norm.imag().contains_zero():raise ValueError('normalizer positivity certificate')
 val=num/norm.real()
 if not val.real().is_finite()or not val.imag().is_finite()or max(val.real().rad(),val.imag().rad())>=err:raise ValueError('quadrature precision refusal')
 if si==0 and not(val.real().lower()>0 and val.real().upper()<=1+err and val.imag().contains_zero()):raise ValueError('probability range guard')
 return dict(schema='Theory420SelectedLaplaceOutput-v1',status='PASS',request=req,value=str(val),real_interval=[str(QQ(val.real().lower())),str(QQ(val.real().upper()))],imag_interval=[str(QQ(val.imag().lower())),str(QQ(val.imag().upper()))],normalizer=str(norm),formula='E[exp(-sZ)P(a,Z)] = L(s)-sum_{j=0}^{a-1}(-1)^j L^(j)(s+1)/j!',derivative_formula='psi^(j)(z)=(1/2)(-1)^(j-1)(j-1)! integral_0^infty exp(-y)(b/(y^2+b z))^j dy,b3/4',branch_guard='clock analytic half-plane Re(z)>0; derivative rational integrands reject any complex integration ball whose denominator contains0',observer_port='Same original selected k1,r2 law, integer selection shape; four node values do not equal original unselected k2 observer coordinates without a separate same-law parameter map.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request file required')
  p=Path(sys.argv[1]);
  if p.stat().st_size>4096:raise ValueError('oversize request')
  print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=clock.unique)),indent=2))
 except(ValueError,KeyError,TypeError)as e:print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
