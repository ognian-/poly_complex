"""Original continuous GEM entropy modulus; all arithmetic uses outward Arb balls."""
from sage.all import QQ,RealBallField
from pathlib import Path
import json,sys,re
R=RealBallField(220)
def rat(x):
 if type(x)is not str or len(x)>80 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x)is None:raise ValueError('canonical rational string required')
 y=QQ(x)
 if str(y)!=x:raise ValueError('canonical reduced fraction required')
 return y
def unique(xs):
 d={}
 for k,v in xs:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def constants(alpha,delta,p):
 if not alpha>0 or not 0<delta<1 or not alpha*(1+delta)-delta>0 or not 0<p<QQ(1)/2:raise ValueError('density and fractional moment guard')
 a,d,z=map(R,[alpha,delta,p]);q=1+d;b=R(QQ(3)/4)
 B=(q*(a-1)+1).gamma()/(a.gamma()**q*q**(q*(a-1)+1))*(1-d).gamma()*(a+1).gamma()/(a+1-d).gamma()*b**(-d)*(1+2*d).gamma()
 M=a*z.gamma()*b**z*(1-2*z).gamma()
 c=a**a*(-a).exp()/a.gamma();tv=c*a/z*z.gamma()*(1-z).gamma()*(1-2*z).gamma()*(1+2*z).gamma()
 return B,M,tv

def modulus(eps,B,M,delta,p=QQ(1)/4):
 # epsilon is a certified L1 bound <=1/2, not probability-TV.
 if not eps>0 or not eps<=R(QQ(1)/2):raise ValueError('current finite bound must be in (0,1/2]')
 e=R(QQ(1)/10);p=R(p);d=R(delta);beta=p*(1-e)-e
 if not beta>0:raise ValueError('weighted Holder exponent positive')
 C=M**(1-e)/(R(1).exp()*e)*(p*(1-e)/e-1)**(-e)
 logr=-eps.log()/beta;logk=-2*eps.log()/d;logh=eps.log()-logr
 # R=epsilon^(-1/beta), h=epsilon/R, K=epsilon^(-2/d).
 L=max(abs(1+logh),1+logk)
 terms=[eps*L,-2*eps*logh,4*B/(R(1).exp()*d)*eps,2*C*eps,2*logk*M*(-p*logr).exp()]
 return dict(value=sum(terms),terms=terms,cutoff_logs=[logr,logk,logh],negative_tail_exponent=beta)
def evaluate(req):
 if type(req)is not dict or set(req)!={'schema','receiver','u','n'} or req['schema']!='Theory414GEMEntropyRequest-v1' or req['receiver']!='original-continuous-k1-r2-GEM':raise ValueError('strict original continuous GEM request required')
 u=rat(req['u']);n=req['n']
 if not QQ(1)/64<=u<=16 or type(n)is not int or not 1<=n<=100000:raise ValueError('bounded u in[1/64,16], integer n in[1,100000]')
 alpha=u/2;delta=alpha/(2*(1+alpha));p=QQ(1)/4;B,M,tv=constants(alpha,delta,p)
 eps=2*tv*(R(alpha)/(alpha+p))**(n-1)
 ans=modulus(eps,B,M,delta,p)
 return dict(schema='Theory414GEMEntropyOutput-v1',status='PASS',request=req,alpha=str(alpha),delta=str(delta),fractional_moment_p=str(p),L1_bound_ball=str(eps),density_Lq_bound_ball=str(B),fractional_moment_bound_ball=str(M),entropy_absolute_error_ball=str(ans['value']),entropy_absolute_error_upper=str(ans['value'].upper()),terms=list(map(str,ans['terms'])),log_cutoffs=list(map(str,ans['cutoff_logs'])),formula='epsilon L+2 R h log(1/h)+4B/(e delta) K^(-delta/2)+2 C R^(-beta)+2 M log(K) R^(-p), with R=epsilon^(-1/beta),K=epsilon^(-2/delta),h=epsilon/R,beta=1/8.',scope='Differential entropy of the actual continuous Gamma-GEM truncation vs original law; no Shannon, finite digital sampler, arbitrary channel entropy, native execution or physical-clock claim.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request file required')
  path=Path(sys.argv[1])
  if path.stat().st_size>4096:raise ValueError('oversized request')
  print(json.dumps(evaluate(json.loads(path.read_text(),object_pairs_hook=unique)),indent=2))
 except(ValueError,TypeError,KeyError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
