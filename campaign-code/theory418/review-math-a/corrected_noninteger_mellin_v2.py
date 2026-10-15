"""Review correction proposal; original file sha256 c01e2e14e266df736970430c391b0db4803a80319fcf5a90c027e32f45694dd6."""
"""Positive Gamma/Tonelli execution for noninteger offset on original selected law."""
from sage.all import *
from pathlib import Path
import importlib.util,json,time
D=Path(__file__).parent;start=time.monotonic()
sp=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(sp);sp.loader.exec_module(clock)
R,C=clock.R,clock.C

def evaluate(u,a,b,err):
 u,a,b,err=map(QQ,[u,a,b,err])
 if a.denominator()!=1 or not 1<=a<=3 or not QQ(1)/4<=b<=4 or not 2*b<u<=12:raise ValueError('a integer1..3, offset1/4..4, and sharp2b<u<=12 required')
 if not QQ(1)/10**10<=err<=QQ(1)/100:raise ValueError('supported absolute error1e-10..1e-2')
 m=u/2;q=a+b;K=R(QQ(3)/4)**(-m)*(-u*R.euler_constant()).exp();normal=1-(-u*clock.psi(C(1))).exp().real() if a==1 else R(clock.evaluate({'schema':'Theory412RegularizedNormalizerRequest-v1','receiver':'original-k1-r2-clock','u':str(u),'a':str(a),'absolute_error':'1/10000000'})['value_ball'])
 assert normal.lower()>0
 T=QQ(2)
 def tail(T):
  factor=R(1)if b>=1 else R(1-1/T)**(b-1)
  return factor*K*R(T)**(b-m)/(a*R(a).gamma()*R(b).gamma()*(m-b))
 while tail(T).upper()>err*normal.lower()/8:
  T*=2
  if T>2**30:raise ValueError('tail budget; no false precision claim')
 eps=QQ(1)/10**20;delta=eps
 def low(t,analytic):
  r=t.exp();return (q*t-u*clock.psi(r,analytic)).exp()/R(q).gamma()
 def high(t,analytic):
  r=t.exp()
  # C.integral asks for a holomorphic extension on each complex disk.
  # Principal fractional powers alone do not enforce this contract.
  if analytic and not (r-1).real()>0:return C(NaN)
  log_r=r.log(analytic=analytic);log_rm1=(r-1).log(analytic=analytic)
  h=sum(C((-1)**j*binomial(a-1,j))*r**(a-1-j)*(((b+j)*log_r).exp()-((b+j)*log_rm1).exp())/(b+j)for j in range(a))
  return r*h*(-u*clock.psi(r,analytic)).exp()/(R(a).gamma()*R(b).gamma())
 opt=dict(abs_tol=QQ(1)/10**23,rel_tol=QQ(1)/10**21,eval_limit=100000,depth_limit=70)
 lowI=C.integral(low,R(eps).log(),0,**opt).real();highI=C.integral(high,R(1+delta).log(),R(T).log(),**opt).real()
 missing=R(eps)**q/(q*R(q).gamma())+delta*R(2)**(q-1)/R(q).gamma()+tail(T)
 N=lowI+highI+R(missing/2,missing.upper()/2);value=N/normal
 if not value.is_finite()or value.rad()>=err:raise ValueError('quadrature or normalizer width budget')
 return {'u':str(u),'shape':str(a),'offset':str(b),'q':str(q),'absolute_error':str(err),'value':str(value),'tail_cutoff':str(T),'tail_upper':str(tail(T)),'value_interval':[str(QQ(value.lower())),str(QQ(value.upper()))],'normalizer':str(normal),'formula':'h_ab(r)=sum_j=0^(a-1) (-1)^j binomial(a-1,j) r^(a-1-j) (r^(b+j)-(r-1)^(b+j))/(b+j), r>=1','sharp_guard':'q<a+u/2','actual_original_law':True}
rows=[]
for u,a,b,e in [('6','1','1/2','1/1000000'),('6','1','3/2','1/1000000'),('6','1','1/2','1/100000000'),('8','2','3/2','1/10000')]:
 r=evaluate(u,a,b,e);rows.append(r);print('PASS Mellin',a,b,e,r['value'],flush=True)
lo,hi=map(QQ,rows[0]['value_interval']);fl,fh=map(QQ,rows[2]['value_interval']);assert max(lo,fl)<=min(hi,fh)
hostile=[]
for args in [('3','1','3/2','1/1000'),('2','1','3/2','1/1000'),('6','3/2','1/2','1/1000')]:
 try:evaluate(*args)
 except ValueError as e:hostile.append({'request':args,'reason':str(e)})
assert len(hostile)==3
out={'schema':'Theory418NonintegerSelectedMellin-v2','status':'PASS','cases':rows,'hostiles':hostile,'source':'2609.22952v1 Proposition stablePower and Gamma/Tonelli identity, adapted to original Laplace exponent','tail_derivation':'0<L_u(r)<=K r^(-u/2); for r>=T>=2, h<=r^(b-1)/a when b>=1 and <=(1-1/T)^(b-1)r^(b-1)/a otherwise. Integrate this positive bound.','remaining':['general noninteger selection shape','complex Mellin','whole density/score','native analytic primitives','uniform arbitrary precision acrossstrip boundary'],'automatic_promotions':0,'native_composable':False,'runtime_seconds':time.monotonic()-start}
(D/'corrected-noninteger-mellin-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
