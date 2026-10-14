"""Original clock density/derivative by certified Bromwich inversion."""
from sage.all import QQ,RealBallField,ComplexBallField,NaN
from pathlib import Path
import json,sys,re
R=RealBallField(200);C=ComplexBallField(200);ii=C.gen(0)
def rat(x):
 if type(x)!=str or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x):raise ValueError('canonical rational string required')
 q=QQ(x)
 if str(q)!=x or abs(q.numerator())>10**8 or q.denominator()>10**8:raise ValueError('rational size or canonical guard')
 return q
def evaluate(req):
 if set(req)!={'schema','receiver','u','x','derivative','absolute_error'}or req['schema']!='Theory410OriginalDensityRequest-v1' or req['receiver']!='original-k1-r2-clock':raise ValueError('exact original density schema required')
 u,x,eps=map(rat,[req['u'],req['x'],req['absolute_error']]);j=req['derivative']
 if type(j)!=int or j not in[0,1]or not 2*(j+1)<u<=12 or not 0<x<=8 or not QQ(1)/10**7<=eps<=QQ(1)/100:raise ValueError('bounded density strip/work guard')
 a=QQ(1)/8;m=u/2;const=R(QQ(4)/3)**m*(-u*R.euler_constant()).exp();T=QQ(8)
 # |a-it|^j<=2^(j/2)t^j for t>=a; totaltail includes e^(a*x).
 def tail(t):return (a*R(x)).exp()*2**(R(j)/2)*const*R(t)**(j+1-m)/(R.pi()*(m-j-1))
 while tail(T).upper()>eps/4:
  T*=2
  if T>2048:raise ValueError('tail work budget exhausted')
 calls=[0]
 def f(t,analytic):
  calls[0]+=1;s=C(a)-ii*t
  if analytic and not s.real()>0:return C(NaN)
  z=(C(QQ(3)/4)*s).sqrt();psi=z.log(analytic=analytic)+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)
  return s**j*(s*x-u*psi).exp()
 # Finite analytic segment remains in right halfplane. Split to boundoscillation.
 val=C(0)
 for tick in range(8*int(T)):
  start=QQ(tick)/8
  val+=C.integral(f,start,start+QQ(1)/8,abs_tol=QQ(1)/10**20,rel_tol=QQ(1)/10**25,eval_limit=100000,depth_limit=60,use_heap=True)
 center=val.real()/R.pi();bound=tail(T);ans=center+R(0,bound.upper())
 if not ans.is_finite()or ans.rad()>eps:raise ValueError('quadrature error target notmet: '+str(ans)+' cutoff='+str(T)+' center='+str(center)+' tail='+str(bound)+' calls='+str(calls[0]))
 return {'schema':'Theory410OriginalDensityOutput-v1','status':'PASS','request':req,'value_ball':str(ans),'central_integral_ball':str(center),'tail_bound':str(bound),'cutoff':str(T),'abscissa':str(a),'quadrature_calls':calls[0],'automatic_promotions':0,'native_composable':False,'guards':['Original clock only; selected incomplete-Gamma weighting needs its own normalization.','u>2(derivative+1) is sufficient Fourier integrability, not a necessity theorem.','Local density/derivative evaluation is not a globalTV estimate or native sampler.']}
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request file required')
  p=Path(sys.argv[1])
  if p.stat().st_size>4096:raise ValueError('request too large')
  def unique(pairs):
   d={}
   for k,v in pairs:
    if k in d:raise ValueError('duplicate key')
    d[k]=v
   return d
  print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=unique)),indent=2))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
