"""Certified gamma-survival contour with the leading power removed exactly.

Public invocation: ./campaign-code/theory361/run-python.sh <this.py> request.json
No old integral or service output is replayed as new evidence.
"""
from sage.all import QQ,RealBallField,ComplexBallField,NaN
from pathlib import Path
import json,re,sys
R=RealBallField(200);C=ComplexBallField(200);ii=C.gen(0)
def rat(s):
 if type(s)is not str or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',s):raise ValueError('canonical rational string required')
 q=QQ(s)
 if str(q)!=s or abs(q.numerator())>10**8 or q.denominator()>10**8:raise ValueError('canonical bounded rational required')
 return q
def unique(p):
 d={}
 for k,v in p:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def psi(s,analytic=False):
 if analytic and not s.real()>0:return C(NaN)
 z=(C(QQ(3)/4)*s).sqrt()
 return z.log(analytic=analytic)+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)
def evaluate(req):
 if type(req)is not dict or set(req)!={'schema','receiver','u','a','absolute_error'} or req['schema']!='Theory412RegularizedNormalizerRequest-v1' or req['receiver']!='original-k1-r2-clock':raise ValueError('exact schema/original receiver required')
 u,a,eps=map(rat,[req['u'],req['a'],req['absolute_error']])
 if not QQ(1)/4<=u<=12 or not 0<a<=8 or not QQ(1)/10**7<=eps<=QQ(1)/100:raise ValueError('bounded request: 1/4<=u<=12, 0<a<=8, 1e-7<=error<=1e-2')
 m=u/2;b=QQ(3)/4;c=QQ(1)/8;K=R(b)**(-m)*(-u*R.euler_constant()).exp()
 def tail(T):return K*u/b/R.pi()*(R(T)**(-m-1)/(m+1)+R(T)**(-m-a-1)/(m+a+1))
 T=QQ(8)
 while tail(T).upper()>eps/4:
  T*=2
  if T>4096:raise ValueError('finite tail work budget exhausted')
 calls=[0]
 def f(t,analytic):
  calls[0]+=1;s=-C(c)+ii*t;z=-s
  if analytic and(not z.real()>0 or not(1+s).real()>0 or s.contains_zero()):return C(NaN)
  qhat=(1-(-a*(1+s).log(analytic=analytic)).exp())/s
  return qhat*((-u*psi(z,analytic)).exp()-K*(-m*z.log(analytic=analytic)).exp())
 val=C(0)
 for tick in range(8*int(T)):
  lo=QQ(tick)/8
  val+=C.integral(f,lo,lo+QQ(1)/8,abs_tol=QQ(1)/10**20,rel_tol=QQ(1)/10**25,eval_limit=100000,depth_limit=60,use_heap=True)
 q0=K*R(a+m).gamma()/(R(a).gamma()*R(m+1).gamma());center=1-q0-val.real()/R.pi();bound=tail(T);ans=center+R(0,bound.upper())
 if not ans.is_finite() or ans.rad()>eps or not ans.lower()>0 or not ans.upper()<1:raise ValueError('quadrature/positivity certificate not obtained')
 return dict(schema='Theory412RegularizedNormalizerOutput-v1',status='PASS',request=req,value_ball=str(ans),central_integral_ball=str(center),subtracted_survival_mass=str(q0),tail_bound=str(bound),cutoff=str(T),quadrature_calls=calls[0],automatic_promotions=0,native_composable=False,scope='Leading K z^(-u/2) is integrated exactly against gamma survival. Contour theorem allu,a>0; finite original-clock evaluator may refuse within stated work/tolerance/positivity bounds.')
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request file required')
  p=Path(sys.argv[1])
  if p.stat().st_size>4096:raise ValueError('request too large')
  print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=unique)),indent=2))
 except(ValueError,TypeError,KeyError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
