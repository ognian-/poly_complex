"""Certified selected negative Mellin at q=a+b, b positive integer."""
from sage.all import *
from pathlib import Path
import importlib.util,json,sys,time
D=Path(__file__).parent
sp=importlib.util.spec_from_file_location('clock412','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(sp);sp.loader.exec_module(clock)
R=clock.R;C=clock.C;scale=QQ(3)/4

def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','u','shape','offset','absolute_error'} or z['schema']!='Theory417OffsetMellinRequest-v1' or z['receiver']!='original-k1-r2-Gamma-selected-law':raise ValueError('strict original selected law schema required')
 u,a,err=map(clock.rat,[z['u'],z['shape'],z['absolute_error']]);b=z['offset']
 if type(b)is not int or not 1<=b<=3:raise ValueError('integer offset1..3 required')
 if not QQ(1)/2<=a<=4 or not 2*b<u<=12 or not QQ(1)/10**5<=err<=QQ(1)/100:raise ValueError('a[1/2,4], 2offset<u<=12 and error[1e-5,1e-2]; moment diverges at u<=2offset')
 m=u/2;q=a+b;K=R(scale)**(-m)*(-u*R.euler_constant()).exp()
 # beta polynomial h(r)=integral_0^1 s^(a-1)(r-s)^(b-1)ds, r>=1.
 coeff=[(-1)**j*QQ(binomial(b-1,j))/(a+j) for j in range(b)]
 def tail_leading(T):return K*sum(R(v)*R(T)**(b-j-m)/(m-b+j)for j,v in enumerate(coeff))/(R(a).gamma()*factorial(b-1))
 # Bound error with positive h(r)<=r^(b-1)/a and 0<=K r^-m-L(r)<=K*u/scale*r^(-m-1).
 def tail_error(T):return K*u/scale*R(T)**(b-m-1)/(a*(m+1-b)*R(a).gamma()*factorial(b-1))
 T=QQ(8)
 while tail_error(T).upper()>err/50:
  T*=2
  if T>8192:raise ValueError('finite tail budget exhausted')
 eps=QQ(1)/2**40
 def low(t,analytic):
  s=t.exp();return (q*t-u*clock.psi(s,analytic)).exp()/R(q).gamma()
 def high(t,analytic):
  s=t.exp();h=sum(C(v)*s**(b-1-j)for j,v in enumerate(coeff))
  return s*h*(-u*clock.psi(s,analytic)).exp()/(R(a).gamma()*factorial(b-1))
 opts=dict(abs_tol=QQ(1)/10**25,rel_tol=QQ(1)/10**22,eval_limit=100000,depth_limit=60)
 lowI=C.integral(low,R(eps).log(),0,**opts).real()
 highI=sum((C.integral(high,R(2)**k if False else R(2).log()*k,R(2).log()*(k+1),**opts)for k in range(ZZ(T).valuation(2))),C(0)).real()
 missing=R(eps)**q/(q*R(q).gamma());tail=tail_leading(T);error=tail_error(T)
 N=lowI+highI+tail+R(missing/2-error/2,(missing+error).upper()/2)
 if a==1:A=1-(-u*clock.psi(C(1))).exp().real();normal_method='exact A1=1-Lu(1)'
 else:
  nr=clock.evaluate({'schema':'Theory412RegularizedNormalizerRequest-v1','receiver':'original-k1-r2-clock','u':str(u),'a':str(a),'absolute_error':str(err/100 if err/100>=QQ(1)/10**7 else QQ(1)/10**7)});A=R(nr['value_ball']);normal_method='original regularized contour'
 ans=N/A
 if not A.lower()>0 or not ans.is_finite() or not ans.rad()<err:raise ValueError('positive normalization or requested radius certificate failed')
 def enc(x):return [str(QQ(x.lower())),str(QQ(x.upper()))]
 return {'schema':'Theory417OffsetMellinOutput-v1','status':'PASS','request':z,'negative_moment_q':str(q),'normalizer_interval':enc(A),'normalizer_method':normal_method,'unnormalized_interval':enc(N),'value_interval':enc(ans),'value_display':str(ans),'beta_polynomial_coefficients':list(map(str,coeff)),'tail_cutoff':str(T),'tail_leading':str(tail),'tail_error_upper':str(error),'endpoint_error_upper':str(missing),'strip_guard':'q=a+b<a+u/2; boundary and beyond diverge by the actual positive Laplace asymptotic','source_mechanism':'2609.22952v1 positive Gamma integral/Tonelli, reconstructed on original Thorin receiver','automatic_promotions':0,'native_composable':False}
if __name__=='__main__':
 if len(sys.argv)>1:
  try:
   p=Path(sys.argv[1]);assert p.stat().st_size<=4096
   print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=clock.unique)),indent=2))
  except(ValueError,TypeError,KeyError,AssertionError)as e:print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
 else:
  rows=[]
  for u,a,b in [('4','1',1),('6','3/2',2),('8','5/2',3)]:
   r=evaluate({'schema':'Theory417OffsetMellinRequest-v1','receiver':'original-k1-r2-Gamma-selected-law','u':u,'shape':a,'offset':b,'absolute_error':'1/100'});rows.append(r);print('PASS',u,a,b,r['value_display'],flush=True)
  hostile=[]
  for u,b in [('2',1),('4',2),('5',3)]:
   try:evaluate({'schema':'Theory417OffsetMellinRequest-v1','receiver':'original-k1-r2-Gamma-selected-law','u':u,'shape':'1','offset':b,'absolute_error':'1/100'})
   except ValueError as e:hostile.append({'u':u,'offset':b,'reason':str(e)})
  assert len(hostile)==3
  (D/'selected-offset-mellin-output-v1.json').write_text(json.dumps({'schema':'Theory417OffsetMellinChecks-v1','status':'PASS','cases':rows,'hostiles':hostile,'automatic_promotions':0},indent=2)+'\n')

# adversarial changed verified source
