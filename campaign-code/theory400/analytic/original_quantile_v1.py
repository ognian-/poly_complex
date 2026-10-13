"""Certified original Thorin quantiles via Bernstein moment bounds, not a fitted law."""
from sage.all import QQ, ZZ, RealBallField, RealIntervalField, ComplexBallField, binomial
from pathlib import Path
import json,argparse
D=Path(__file__).parent

def quantile(request):
 if not isinstance(request,dict) or set(request)-{'probability','degree','bisections','stream','other_streams'}:raise ValueError('typed quantile request only')
 if type(request.get('degree',128)) is not int or not 32<=request.get('degree',128)<=512:raise ValueError('degree integer32..512')
 if type(request.get('bisections',6)) is not int or not 0<=request.get('bisections',6)<=16:raise ValueError('bisections integer0..16')
 if type(request.get('probability')) is not str:raise ValueError('probability rational string')
 p=QQ(request['probability'])
 if not 0<p<1:raise ValueError('interior probability')
 stream=request.get('stream');other=request.get('other_streams',[])
 if not isinstance(stream,str) or not stream or not isinstance(other,list) or stream in other or len(set(other))!=len(other):raise ValueError('distinct retained stream labels required')
 n=request.get('degree',128);B=RealBallField(8*n+256);C=ComplexBallField(8*n+256);R=RealIntervalField(160)
 c0=B.euler_constant()+B(QQ(3)/4).log()/2;a=B(-1).exp();delta=B(QQ(1)/5)
 km=int(R(n*(a-delta)).lower().floor());kp=int(R(n*(a+delta)).upper().ceil());assert 0<km<kp<n
 # At all z>=a: Q_km(z)>=1-epsm; at z<=a: Q_kp(z)<=epsp.
 em=(-2*n*(a-B(km)/n)**2).exp();ep=(-2*n*(B(kp)/n-a)**2).exp()
 def laplace(c):
  z=C(0,1)*(B(QQ(3)/4)*c).sqrt();rr=(z.exp()*z.exp_integral_e(1)).real()
  return (-5*(c0+c.log()/2+rr)).exp()
 calls=[]
 def cdf(x):
  ls={j:laplace(B(j)/x)for j in range(km,n+1)}
  def QB(k):return sum((-1)**(r-k)*binomial(n,r)*binomial(r-1,k-1)*ls[r]for r in range(k,n+1))
  low=R(QB(kp)-ep).lower();high=R(QB(km)/(1-em)).upper()
  lo=max(QQ(0),low.exact_rational());hi=min(QQ(1),high.exact_rational());assert lo<=hi
  calls.append({'x':str(x),'F_interval':[str(lo),str(hi)]});return lo,hi
 lo=QQ(0);hi=QQ(1)
 for j in range(32):
  bounds=cdf(hi)
  if bounds[0]>=p:break
  if bounds[1]<=p:lo=hi
  hi*=2
 else:raise ValueError('upper quantile bound exceeds frozen power-of-two budget')
 # If ambiguity remains we retain the enclosure; no guessed CDF sign.
 for j in range(request.get('bisections',6)):
  mid=(lo+hi)/2;l,h=cdf(mid)
  if h<p:lo=mid
  elif l>p:hi=mid
  else:break
 return {'probability':str(p),'degree':n,'quantile_interval':[str(lo),str(hi)],'calls':calls,'Bernstein_cutoffs':[km,kp],'Hoeffding_errors':[str(em),str(ep)],'stream':stream,'other_streams':other,'whole_original_law_input':True,'finite_output_is_not_diffuse_law':True,'native_ports':0,'automatic_promotions':0}

def main():
 pa=argparse.ArgumentParser();pa.add_argument('--request');pa.add_argument('--output');args=pa.parse_args()
 if args.request:
  ans=quantile(json.loads(Path(args.request).read_text()));text=json.dumps(ans,indent=2)+'\n'
  if args.output:Path(args.output).write_text(text)
  else:print(text)
  return
 rows=[quantile({'probability':p,'degree':128,'bisections':8,'stream':'X'+str(j),'other_streams':['E','Eprime']})for j,p in enumerate(['1/4','1/2','3/4'])]
 host=[]
 for req in [{'probability':'0','stream':'X'}, {'probability':'1/2','stream':'E','other_streams':['E']},{'probability':'1/2','stream':'X','degree':True},{'probability':.5,'stream':'X'}]:
  try:quantile(req);raise AssertionError('hostile accepted')
  except ValueError as e:host.append({'request':req,'rejected':str(e)})
 out={'schema':'Theory400OriginalQuantile-v1','tests':[8,11,14,30,49,65],'changed_valid':rows,'hostile':host,'method':'Z=exp(-X/x). Bernstein binomial-tail moments use only original L(r/x), with outward high-precision E1. Hoeffding comparison encloses F_X(x) at threshold exp(-1). Bracketing uses certified signs only.','remaining':'Arbitrary-accuracy cost and full retained instruction lowering, original event/force/clock map; broad parentheses remain open.','automatic_promotions':0}
 (D/'original-quantile-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['probability'],r['quantile_interval'])for r in rows])
if __name__=='__main__':main()
