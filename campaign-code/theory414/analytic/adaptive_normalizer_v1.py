"""Adaptive third/fourth-order leading-power subtraction on the original Gamma clock."""
from sage.all import QQ,RealBallField,ComplexBallField,NaN,factorial,binomial
from pathlib import Path
import json,re,sys,importlib.util
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('old',D.parents[1]/'theory412/analytic/regularized_normalizer_v1.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
R=old.R;C=old.C;ii=C.gen(0);rat=old.rat;unique=old.unique;psi=old.psi
def moments(u,p):
 b=QQ(3)/4;mu=[QQ(1)];kap=[QQ(0)]+[u/2*factorial(j-1)*factorial(2*j)/b**j for j in range(1,p+1)]
 for n in range(1,p+1):mu.append(sum(binomial(n-1,j-1)*kap[j]*mu[n-j]for j in range(1,n+1)))
 return mu
def evaluate(req):
 if type(req)is not dict or set(req)!={'schema','receiver','u','a','absolute_error','order'}or req['schema']!='Theory414AdaptiveNormalizerRequest-v1'or req['receiver']!='original-k1-r2-clock'or type(req['order'])is not int or req['order']not in [3,4]:raise ValueError('strict original receiver schema with integer order3 or4 required')
 u,a,eps=map(rat,[req['u'],req['a'],req['absolute_error']])
 if not QQ(1)/512<=u<=12 or not 0<a<=8 or not QQ(1)/10**7<=eps<=QQ(1)/100:raise ValueError('bounded request: 1/512<=u<=12,0<a<=8,1e-7<=error<=1e-2')
 order=req['order'];m=u/2;b=QQ(3)/4;c=QQ(1)/8;K=R(b)**(-m)*(-u*R.euler_constant()).exp();mu=moments(u,order+1)
 def tail(T):return K*mu[order+1]/factorial(order+1)/R.pi()*(R(T)**(-m-order-1)/(m+order+1)+R(T)**(-m-a-order-1)/(m+a+order+1))
 T=QQ(8)
 while tail(T).upper()>eps/4:
  T*=2
  if T>4096:raise ValueError('finite tail work budget exhausted')
 calls=[0]
 def f(t,analytic):
  calls[0]+=1;s=-C(c)+ii*t;z=-s
  if analytic and(not z.real()>0 or not(1+s).real()>0 or s.contains_zero()):return C(NaN)
  qhat=1/(1+s) if a==1 else (s+2)/(1+s)**2 if a==2 else (1-(-a*(1+s).log(analytic=analytic)).exp())/s
  approx=K*sum((-1)**j*mu[j]/factorial(j)*(-(m+j)*z.log(analytic=analytic)).exp()for j in range(order+1))
  return qhat*((-u*psi(z,analytic)).exp()-approx)
 val=C(0)
 for tick in range(8*int(T)):
  lo=QQ(tick)/8
  piece=C.integral(f,lo,lo+QQ(1)/8,abs_tol=QQ(1)/10**20,rel_tol=QQ(1)/10**25,eval_limit=100000,depth_limit=60,use_heap=True)
  if not piece.real().is_finite() or not piece.imag().is_finite() or piece.real().rad()>eps/(100*T):
   piece=sum(C.integral(f,lo+QQ(j)/128,lo+QQ(j+1)/128,abs_tol=QQ(1)/10**20,rel_tol=QQ(1)/10**25,eval_limit=100000,depth_limit=60,use_heap=True)for j in range(16))
  val+=piece
 masses=[K*(-1)**j*mu[j]/factorial(j)*R(a+m+j).gamma()/(R(a).gamma()*R(m+j+1).gamma())for j in range(order+1)]
 center=1-sum(masses)-val.real()/R.pi();bound=tail(T);ans=center+R(0,bound.upper())
 if not ans.is_finite()or ans.rad()>eps or not ans.lower()>0 or not ans.upper()<1:raise ValueError('quadrature/positivity certificate not obtained: '+str(ans))
 return dict(schema='Theory414AdaptiveNormalizerOutput-v1',status='PASS',request=req,value_ball=str(ans),value_interval_rational=[str(QQ(ans.lower())),str(QQ(ans.upper()))],authoritative_enclosure='Exact rational interval endpoints; the short value_ball is displayonly and may widen on reparse.',central_integral_ball=str(center),signed_subtracted_masses=list(map(str,masses)),remainder_moment=str(mu[order+1]),tail_bound=str(bound),cutoff=str(T),quadrature_calls=calls[0],automatic_promotions=0,native_composable=False,scope='New separately callable third/fourth-order subtraction; bounded domain, possible work/positivity refusal. No registry mutation.')
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request file required')
  p=Path(sys.argv[1])
  if p.stat().st_size>4096:raise ValueError('request too large')
  print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=unique)),indent=2))
 except(ValueError,TypeError,KeyError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
