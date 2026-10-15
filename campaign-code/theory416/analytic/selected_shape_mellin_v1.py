"""Arbitrary rational shape diagonal negative Mellin by positive compact transform."""
from sage.all import *
from pathlib import Path
import importlib.util,json,sys
D=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('normalizer412','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(sp);sp.loader.exec_module(clock)
R=clock.R;C=clock.C
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','u','shape','absolute_error'}or z['schema']!='Theory416ShapeMellinRequest-v1'or z['receiver']!='original-k1-r2-Gamma-selected-law':raise ValueError('strict actual selected receiver')
 u,a,err=map(clock.rat,[z['u'],z['shape'],z['absolute_error']])
 if not QQ(1)/4<=u<=12 or not QQ(1)/2<=a<=4 or not QQ(1)/10**7<=err<=QQ(1)/100:raise ValueError('u[1/4,12], a[1/2,4], error[1e-7,1e-2]')
 normal=clock.evaluate({'schema':'Theory412RegularizedNormalizerRequest-v1','receiver':'original-k1-r2-clock','u':str(u),'a':str(a),'absolute_error':str(err/2 if err>=QQ(2)/10**7 else err)})
 A=R(normal['value_ball']);eps=QQ(1)/2**32
 # s=x² smooths a>=1/2; missing endpoint contribution <=eps^(2a)/a.
 def f(x,analytic):
  s=x*x
  if analytic and not s.real()>0:return C(NaN)
  return 2*x**(2*a-1)*(-u*clock.psi(s,analytic)).exp()
 edges=[eps]+[QQ(2)**k for k in range(-31,1)]
 integ=sum((C.integral(f,l,h,abs_tol=QQ(1)/10**28,rel_tol=QQ(1)/10**25,eval_limit=100000,depth_limit=60)for l,h in zip(edges,edges[1:])),C(0)).real()
 omit=R(eps)**(2*a)/a;num=(integ+R(omit/2,omit.upper()/2))/R(a).gamma();ans=num/A
 assert ans.is_finite() and ans.lower()>0 and A.lower()>0
 def enc(x):return [str(QQ(x.lower())),str(QQ(x.upper()))]
 return {'schema':'Theory416ShapeMellinOutput-v1','status':'PASS','request':z,'negative_moment_q':str(a),'normalizer':enc(A),'unnormalized_negative_moment':enc(num),'value_interval':enc(ans),'value_display':str(ans),'positive_identity':'E[Z^(-a) P(a,Z)]=Gamma(a)^(-1) integral_0^1 s^(a-1)L_u(s)ds','normalizer_cutoff':normal['cutoff'],'endpoint_omission_bound':str(omit),'automatic_promotions':0,'native_composable':False}
if __name__=='__main__':
 if len(sys.argv)>1:
  try:print(json.dumps(evaluate(__import__('strict_request_v1').read(sys.argv[1])),indent=2))
  except(ValueError,TypeError,KeyError)as e:print(json.dumps({'status':'REJECT','reason':str(e)}));sys.exit(2)
 else:
  rows=[evaluate({'schema':'Theory416ShapeMellinRequest-v1','receiver':'original-k1-r2-Gamma-selected-law','u':str(u),'shape':str(a),'absolute_error':'1/100'})for u,a in [(QQ(1)/4,QQ(3)/2),(QQ(1)/2,QQ(5)/2),(QQ(1),QQ(3)/4)]]
  # Mixture selection w=sum lambda_i P(a_i,z) is normalized using lambda_i A_i, not lambda_i.
  weights=[QQ(1)/3,QQ(2)/3]
  mixture_interval=[sum(weights[i]*QQ(rows[i]['normalizer'][j])for i in range(2))for j in range(2)]
  out={'schema':'Theory416ShapeMellinChecks-v1','status':'PASS','checks':rows,'mixture_guard':'Components at different u above are not combined into a same-Z selection. For same law and general w=sum lambda_i P(a_i,Z), component posterior weights lambda_i A_i/sum lambda_j A_j must be retained; raw lambda are hostile.','general_strip_recipe':'For real q>a, positive double integral of s^(a-1)t^(q-a-1)L(s+t)/(Gamma(a)Gamma(q-a)),s∈[0,1],t>0. Converges exactly q<a+u/2; only q=a compact service executed here.','remaining':'General q and complex Mellin certified evaluation, arbitrary precision and native analytic/random primitives.','automatic_promotions':0}
  (D/'selected-shape-mellin-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS three changed real-shape selected negative moments')
