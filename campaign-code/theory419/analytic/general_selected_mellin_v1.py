"""Guarded noninteger selection and complex Mellin offset on the actual clock.
Standalone candidate; it does not alter any atlas or service registry.
"""
from sage.all import QQ,RealBallField,ComplexBallField,NaN
from pathlib import Path
import json,importlib.util,sys,re
D=Path(__file__).parent
sp=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(sp);sp.loader.exec_module(clock)
R,C=clock.R,clock.C

def kernel_high(t,a,b,analytic=False):
 r=t.exp()
 if analytic and not (r-1).real()>0:return C(NaN)
 # Re(r)>1 puts z=1/r strictly in the unit disk, so the actual
 # hypergeometric power series is holomorphic on every accepted ball.
 z=1/r
 if analytic and not z.abs().upper()<1:return C(NaN)
 return (b*r.log(analytic=analytic)).exp()*z.hypergeometric([a,1-b],[a+1])/a

def evaluate(req):
 required={'schema','receiver','u','a','offset_real','offset_imag','absolute_error'}
 if not isinstance(req,dict) or set(req)!=required or req['schema']!='Theory419GeneralSelectedMellinRequest-v1' or req['receiver']!='original-k1-r2-clock':raise ValueError('exact schema and original receiver required')
 u,a,br,bi,err=[clock.rat(req[k]) for k in ['u','a','offset_real','offset_imag','absolute_error']]
 if not QQ(1)/4<=a<=4 or not QQ(1)/4<=br<=3 or not 2*br<u<=12 or abs(bi)>2:raise ValueError('shape1/4..4, real offset1/4..3, |imag offset|<=2 and sharp 2 Re(offset)<u<=12 required')
 if not QQ(1)/10**5<=err<=QQ(1)/100:raise ValueError('finite absolute error budget1e-5..1e-2')
 b=C(br,bi);q=C(a)+b;m=u/2;qr=a+br
 normal=R(clock.evaluate({'schema':'Theory412RegularizedNormalizerRequest-v1','receiver':'original-k1-r2-clock','u':str(u),'a':str(a),'absolute_error':'1/10000000'})['value_ball'])
 K=R(QQ(3)/4)**(-m)*(-u*R.euler_constant()).exp();den=R(a).gamma()*b.gamma()
 def tail(T):
  factor=R(1)if br>=1 else R(1-1/T)**(br-1)
  return factor*K*R(T)**(br-m)/(a*R(a).gamma()*b.gamma().abs()*(m-br))
 T=QQ(2)
 while tail(T).upper()>err*normal.lower()/16:
  T*=2
  if T>2**28:raise ValueError('finite tail cutoff budget exhausted')
 eps=QQ(1)/10**16;delta=eps
 def low(t,analytic):return(q*t-u*clock.psi(t.exp(),analytic)).exp()/q.gamma()
 def high(t,analytic):return kernel_high(t,C(a),b,analytic)*(-u*clock.psi(t.exp(),analytic)).exp()/den
 opt=dict(abs_tol=QQ(1)/10**18,rel_tol=QQ(1)/10**18,eval_limit=200000,depth_limit=80)
 lowI=C.integral(low,R(eps).log(),0,**opt)
 highI=C.integral(high,R(1+delta).log(),R(T).log(),**opt)
 small=R(eps)**qr/(qr*q.gamma().abs())
 near=delta*R(2)**max(QQ(0),qr-1)*R(br).gamma()/(R(qr).gamma()*b.gamma().abs())
 missing=small+near+tail(T)
 # A modulus bound gives a containing rectangle. Real cases retain a
 # positive one-sided omitted tail; complex cases require both signs.
 if bi==0:
  val=C(lowI.real()+highI.real()+R(missing/2,missing.upper()/2))/normal
 else:
  pad=R(0,missing.upper());val=(lowI+highI+C(pad,pad))/normal
 if not(val.real().is_finite() and val.imag().is_finite())or max(val.real().rad(),val.imag().rad())>=err:raise ValueError('quadrature/normalizer width budget')
 return {'schema':'Theory419GeneralSelectedMellinOutput-v1','status':'PASS','request':req,'value':str(val),'real_interval':[str(QQ(val.real().lower())),str(QQ(val.real().upper()))],'imag_interval':[str(QQ(val.imag().lower())),str(QQ(val.imag().upper()))],'normalizer':str(normal),'cutoff':str(T),'omitted_modulus_upper':str(missing),'kernel':'r^(b-1)/a * 2F1(a,1-b;a+1;1/r), r>1; low r kernel r^(a+b-1)/Gamma(a+b)','holomorphic_guard':'Re(r)>1 and |1/r|<1 on the full requested complex ball; clock Re(r)>0; all logarithms use analytic=True when requested','absolute_convergence':'a>0, Re(b)>0, Re(b)<u/2','source':'2609.22952v1 Gamma integral/Fubini mechanism, with local incomplete-beta reduction','automatic_promotions':0,'native_composable':False,'registered_service':False}
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one JSON request file required')
  p=Path(sys.argv[1])
  if p.stat().st_size>4096:raise ValueError('oversize request')
  print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=clock.unique)),indent=2))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
