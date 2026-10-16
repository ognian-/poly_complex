"""Positive Gamma-selection mixtures on the original k1,r2 clock, with branch guards."""
from sage.all import *
from pathlib import Path
import importlib.util,json,sys
D=Path(__file__).parent
s=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(s);s.loader.exec_module(clock)
R=clock.R;C=clock.C

def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','u','a','s_real','s_imag'} or z['schema']!='Theory421FractionalSelectedLaplaceRequest-v1' or z['receiver']!='original-k1-r2-Gamma-selected-law':raise ValueError('exact original receiver/schema required')
 u,a,sr,si=[clock.rat(z[k])for k in ['u','a','s_real','s_imag']]
 if a not in [QQ(1)/3,QQ(1)/2,QQ(2)/3] or not 1<=u<=4 or not 0<=sr<=2 or abs(si)>QQ(1)/2 or (sr==0 and si!=0):raise ValueError('a1/3,1/2,2/3;u1..4;Re s0..2;Im within1/2;pure imaginary excluded')
 d=a.denominator();eps=QQ(1)/10**10;T=QQ(12);end=R(T)**(QQ(1)/d);c=(R.pi()*a).sin()/R.pi()
 # Both omitted intervals bounded using |L(s)-L(s+r)| <= 2.
 K=R(QQ(3)/4)**(-u/2)*(-u*R.euler_constant()).exp()
 omitted=c*R(eps)**(d*(1-a))/(1-a)+K*c/a*(1-(-R(T)).exp())**(-a)*(-R((a+u/2)*T)).exp()
 def numerator(sv):
  L=C(1)if sv==0 else(-u*clock.psi(sv)).exp()
  def fun(y,analytic):
   v=y**d;den=v.exp()-1
   if analytic and (den.contains_zero()or not(sv+v.exp()).real()>0):return C(NaN)
   weight=c*d*y**(d-1)*(-a*den.log(analytic=analytic)).exp()
   return weight*(-u*clock.psi(sv+v.exp(),analytic)).exp()
  # Small bounded pieces avoid wide exponential boxes; certified analytic integration.
  ans=C(0);N=32
  for j in range(N):
   lo=C(eps)+(C(end)-eps)*QQ(j)/N;hi=C(eps)+(C(end)-eps)*QQ(j+1)/N
   ans+=C.integral(fun,lo,hi,abs_tol=QQ(1)/10**14,rel_tol=QQ(1)/10**14,eval_limit=10000,depth_limit=40)
  pad=R(0,omitted.upper());return L-ans+C(pad,pad)
 norm=numerator(C(0));num=norm if sr==0 and si==0 else numerator(C(sr,si))
 if not norm.real().lower()>0 or not norm.imag().contains_zero():raise ValueError('positive normalization not certified')
 value=C(1)if sr==0 and si==0 else num/norm.real()
 if not value.real().is_finite() or not value.imag().is_finite() or max(value.real().rad(),value.imag().rad())>QQ(1)/1000:raise ValueError('bounded precision refusal '+str(value)+' norm '+str(norm)+' omit '+str(omitted))
 return dict(schema='Theory421FractionalSelectedLaplaceOutput-v1',status='PASS',request=z,value=str(value),real_interval=[str(QQ(value.real().lower())),str(QQ(value.real().upper()))],imag_interval=[str(QQ(value.imag().lower())),str(QQ(value.imag().upper()))],normalizer=str(norm),omitted_bound=str(omitted),formula='N_a(s)=(sin(pi*a)/pi) integral_0^infinity t^(-a)/(1+t)*(L(s)-L(s+1+t)) dt, 0<a<1',proof='Differentiate in z using Gamma reflection and Laplace transform of t^(-a), integrate from z=0; absolute integrability for Re(s)>=0 gives Fubini. Transform log(1+t)=y^denominator(a).',scope='New noninteger selection on actual original k1,r2 law. Original unselected k2 four-observer map remains missing.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 if len(sys.argv)>1:
  try:print(json.dumps(evaluate(json.load(open(sys.argv[1]))),indent=2))
  except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='REJECT',reason=str(e))));sys.exit(2)
 else:
  base=dict(schema='Theory421FractionalSelectedLaplaceRequest-v1',receiver='original-k1-r2-Gamma-selected-law',u='3',a='1/2',s_real='1/2',s_imag='1/4')
  rows=[evaluate(base),evaluate(dict(base,a='1/3',s_imag='0')),evaluate(dict(base,a='2/3',s_real='1',s_imag='-1/4'))]
  hostile=[]
  for ch in [dict(a='1'),dict(s_real='0'),dict(receiver='original-k2-unselected-observer'),dict(a='-1/2')]:
   try:evaluate(dict(base,**ch))
   except ValueError as e:hostile.append(str(e))
  assert len(hostile)==4
  (D/'fractional-selected-laplace-output-v1.json').write_text(json.dumps(dict(schema='Theory421FractionalSelectedLaplaceChecks-v1',status='PASS',rows=rows,hostiles=hostile,automatic_promotions=0),indent=2)+'\n');print('PASS fractional selected Laplace',flush=True)
