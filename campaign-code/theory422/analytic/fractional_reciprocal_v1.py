"""Polynomial positive mixture, including imaginary axis; bounded certified evaluator."""
from sage.all import *
from pathlib import Path
import importlib.util,json,sys
D=Path(__file__).parent
s=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(s);s.loader.exec_module(clock);R=clock.R;C=clock.C

def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','u','a','s_real','s_imag','absolute_error'}or z['schema']!='Theory422FractionalReciprocalRequest-v1'or z['receiver']!='original-k1-r2-Gamma-selected-law':raise ValueError('exact schema and receiver required')
 u,a,sr,si,eps=[clock.rat(z[k])for k in ['u','a','s_real','s_imag','absolute_error']]
 if not(0<a<1 and a.denominator()<=8 and 1<=u<=4 and 0<=sr<=2 and abs(si)<=1 and QQ(1)/10**7<=eps<=QQ(1)/100):raise ValueError('bounded rational a denominator<=8,u1..4,Re0..2,Im[-1,1],error[1e-7,1e-2] required')
 d=a.denominator();n=a.numerator();c=(R.pi()*a).sin()/R.pi();K=R(QQ(3)/4)**(-u/2)*(-u*R.euler_constant()).exp();T=QQ(1)
 def tail(T):return c*K/(a+u/2)*R(T)**(-d*(a+u/2))
 while tail(T).upper()>eps/100:
  T*=2
  if T>4096:raise ValueError('cutoff work budget exhausted')
 calls=[0]
 def numerator(sv):
  L=C(1)if sv==0 else(-u*clock.psi(sv)).exp()
  def f(x,analytic):
   calls[0]+=1;rate=1+x**d
   if analytic and(rate.contains_zero()or not(sv+rate).real()>0):return C(NaN)
   return c*d*x**(d-n-1)/rate*(-u*clock.psi(sv+rate,analytic)).exp()
  ans=C(0);left=QQ(0);right=QQ(1)
  while left<T:
   for j in range(8):
    lo=left+(right-left)*QQ(j)/8;hi=left+(right-left)*QQ(j+1)/8
    ans+=C.integral(f,lo,hi,abs_tol=eps/10**5,rel_tol=eps/10**5,eval_limit=20000,depth_limit=50)
   left=right;right=min(2*right,T)
  b=R(0,tail(T).upper());return L-ans+C(b,b)
 norm=numerator(C(0));num=norm if sr==0 and si==0 else numerator(C(sr,si))
 if not norm.real().lower()>0 or not norm.imag().contains_zero():raise ValueError('positive normalizer not certified')
 val=C(1)if sr==0 and si==0 else num/norm.real()
 if not val.real().is_finite()or not val.imag().is_finite()or max(val.real().rad(),val.imag().rad())>eps:raise ValueError('bounded quadrature precision refusal '+str(val))
 return dict(schema='Theory422FractionalReciprocalOutput-v1',status='PASS',request=z,value=str(val),real_interval=[str(QQ(val.real().lower())),str(QQ(val.real().upper()))],imag_interval=[str(QQ(val.imag().lower())),str(QQ(val.imag().upper()))],normalizer=str(norm.real()),cutoff=str(T),tail_bound=str(tail(T)),quadrature_calls=calls[0],formula='N_a(s)=L(s)-c*d integral_0^infinity x^(d-n-1)/(1+x^d) L(s+1+x^d)dx, a=n/d in(0,1)',domain='Principal branch, Re(s)>=0; pure imaginary allowed. This is the original k1,r2 selected law, not the unselected k2 observer.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 if len(sys.argv)>1:
  try:print(json.dumps(evaluate(json.load(open(sys.argv[1]))),indent=2))
  except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='REJECT',reason=str(e))));sys.exit(2)
 else:
  b=dict(schema='Theory422FractionalReciprocalRequest-v1',receiver='original-k1-r2-Gamma-selected-law',u='1',a='1/3',s_real='1/2',s_imag='1/4',absolute_error='1/100000')
  rows=[];failed=[]
  for q in [b,dict(b,u='3',a='3/5',s_real='0',s_imag='1/2'),dict(b,u='2',a='2/3',s_real='1',s_imag='-1/3')]:
   try:rows.append(evaluate(q));print('PASS',q,flush=True)
   except ValueError as e:failed.append(dict(request=q,reason=str(e)));print('FAILED',e,flush=True)
  hostile=[]
  for ch in [dict(a='1'),dict(s_real='-1'),dict(receiver='original-k2-unselected-observer'),dict(a='1/9')]:
   try:evaluate(dict(b,**ch))
   except ValueError as e:hostile.append(str(e))
  assert len(hostile)==4
  (D/'fractional-reciprocal-output-v1.json').write_text(json.dumps(dict(schema='Theory422FractionalReciprocalChecks-v1',status='PASS'if len(rows)==3 else'PARTIAL',rows=rows,failed_attempts=failed,hostiles=hostile,automatic_promotions=0),indent=2)+'\n')
