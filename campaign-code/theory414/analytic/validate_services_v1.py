from pathlib import Path
import importlib.util,json
from sage.all import *
D=Path(__file__).resolve().parent
def mod(name):
 s=importlib.util.spec_from_file_location(name,D/(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
E=mod('elliptic_reduction_v1');G=mod('gem_entropy_modulus_v1');N=mod('adaptive_normalizer_v1');R=RealBallField(220)
checks=[]
# Independent polynomial identity clients; generated exact derivatives keep a,b.
for degree in [0,1,4,9,20]:
 U=E.U;rp=sum(QQ((-1)**j*(j+1))/(j+2)*U**j for j in range(degree+1));a=QQ(7)/11;b=QQ(-5)/13;p=a+b*U+rp.derivative()*E.Q+rp*E.Q.derivative()/2
 req={'schema':'Theory414EplusPolynomialDifferential-v1','receiver':'fixed-Eplus-V2=4/3U3+9U2-6U+1','coefficients':[str(p[j])for j in range(p.degree()+1)]};ans=E.evaluate(req);assert QQ(ans['omega_coefficient'])==a and QQ(ans['eta_coefficient'])==b
 checks.append(dict(service='elliptic',primitive_degree=degree,exact_recovery=True))
# Actual integer-selected law independently equals1-L_u(1).
z=json.load(open(D/'normalizer-positive-output-v2.json'));u=QQ(z['request']['u']);target=1-(-u*N.psi(N.C(1),False)).exp().real();lo,hi=map(QQ,z['value_interval_rational']);ball=R((lo+hi)/2,(hi-lo)/2);assert ball.overlaps(target) and(hi-lo)/2<QQ(1)/10000
checks.append(dict(service='normalizer',independent_a1_target=str(target),reported_ball=str(ball),overlap=True))
for name in ['positive','changed','small-shape']:
 z=json.load(open(D/f'entropy-{name}-output-v1.json'));eps=R(z['L1_bound_ball']);ans=R(z['entropy_absolute_error_ball']);assert ans>0 and eps<R(QQ(1)/2)
 a=QQ(z['alpha']);d=QQ(z['delta']);assert a*(1+d)-d==a*(1+3*a)/(2*(1+a))>0
 checks.append(dict(service='entropy',receiver=name,valid_density_exponent=True,error_ball=str(ans)))
host=[]
for module,request_file in [(E,'elliptic-positive-request-v1.json'),(G,'entropy-positive-request-v1.json'),(N,'normalizer-positive-request-v1.json')]:
 req=json.load(open(D/request_file));bad=[]
 x=dict(req);x['unexpected']=1;bad.append(('extra-key',x));x=dict(req);x['receiver']='wrong';bad.append(('wrong-receiver',x))
 if module is E:
  for label,cs in [('boolean',[True]),('unreduced',['2/4']),('scientific',['1e9']),('degree65',['1']*66),('zero-trailer',['1','0'])]:x=dict(req);x['coefficients']=cs;bad.append((label,x))
 elif module is G:
  for label,val in [('bool',True),('negative',-1),('oversize',100001)]:x=dict(req);x['n']=val;bad.append((label,x))
  x=dict(req);x['u']='1e100000';bad.append(('scientific',x))
 else:
  for label,val in [('bool',True),('wrong-order',2)]:x=dict(req);x['order']=val;bad.append((label,x))
  x=dict(req);x['u']='1/1024';bad.append(('outside-domain',x))
 for label,x in bad:
  try:module.evaluate(x);raise AssertionError('hostile accepted '+label)
  except ValueError:host.append(dict(service=module.__name__,test=label,status='REJECT'))
(D/'service-validation-v1.json').write_text(json.dumps(dict(schema='Theory414AnalyticServiceValidation-v1',status='PASS',positive_checks=checks,hostiles=host,public_CLI_receipts='Saved positive,changed,exact,small-shape,hostile andrefusalrequest/output pairs inthisdirectory.',automatic_promotions=0,native_composable=False),indent=2)+'\n');print('PASS servicevalidation',len(checks),len(host))
