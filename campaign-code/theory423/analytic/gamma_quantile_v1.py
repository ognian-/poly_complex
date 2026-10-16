"""Guarded noninteger positive Gamma CDF and inverse, exact rational endpoints."""
from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent;R=RealBallField(192)
def cdf(a,x,eps=QQ(1)/2**150):
 a,x=QQ(a),QQ(x)
 if not QQ(1)/8<=a<=8 or not 0<=x<=1024:raise ValueError('shape1/8..8 and x0..1024 required')
 if x==0:return R(0),0
 pref=R(x)**a*(-R(x)).exp()/R(a+1).gamma();s=R(1);term=R(1)
 for n in range(1,8193):
  term*=R(x)/(a+n);s+=term;ratio=R(x)/(a+n+1)
  if ratio.upper()<1:
   tail=term*ratio/(1-ratio)
   if (pref*tail).upper()<eps:
    val=pref*s;err=(pref*tail).upper();return val+R(err/2,err/2),n
 raise ValueError('positive series work cap refusal')
def quantile(a,p,width=QQ(1)/2**48):
 a,p=QQ(a),QQ(p)
 if not QQ(1)/8<=a<=8 or not 0<p<1 or not QQ(1)/2**80<=width<=QQ(1)/16:raise ValueError('strict interior probability, supported shape and width required')
 lo=QQ(0);hi=QQ(1);calls=0
 while True:
  f,n=cdf(a,hi);calls+=1
  if f.lower()>p:break
  hi*=2
  if hi>1024:raise ValueError('quantile bracket cap refusal')
 while hi-lo>width:
  mid=(lo+hi)/2;f,n=cdf(a,mid);calls+=1
  if f.upper()<p:lo=mid
  elif f.lower()>p:hi=mid
  else:raise ValueError('certified comparison precision refusal')
 return dict(shape=str(a),probability=str(p),bracket=[str(lo),str(hi)],width=str(hi-lo),cdf_lower_endpoint=str(cdf(a,lo)[0]),cdf_upper_endpoint=str(cdf(a,hi)[0]),comparisons=calls)
def evaluate(req):
 if type(req)is not dict or set(req)!={'schema','receiver','shape','probability','width'} or req['schema']!='Theory423GammaQuantileRequest-v1' or req['receiver']!='positive-Gamma-selection-external-iid':raise ValueError('exact schema and original external-iid receiver required')
 if any(type(req[k])is not str for k in ['shape','probability','width']):raise ValueError('exact rational strings required')
 return dict(schema='Theory423GammaQuantileOutput-v1',status='PASS',**quantile(req['shape'],req['probability'],QQ(req['width'])),guard='Monotone Gamma CDF inversion only; no physical iid source, initialized recorder or native AST producer.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 if len(sys.argv)>1:
  try:print(json.dumps(evaluate(json.load(open(sys.argv[1]))),indent=2))
  except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='REJECT-REQUEST',reason=str(e))));sys.exit(2)
 else:
  rows=[quantile(a,p)for a,p in [(QQ(1)/3,QQ(1)/8),(QQ(3)/2,QQ(7)/8),(QQ(7)/3,QQ(1)/2),(QQ(5)/2,QQ(1)/2**20)]]
  rec=[]
  for a,x in [(QQ(1)/3,QQ(5)/4),(QQ(3)/2,QQ(7)/2),(QQ(7)/3,QQ(1)/7)]:
   P,_=cdf(a,x);P1,_=cdf(a+1,x);term=R(x)**a*(-R(x)).exp()/R(a+1).gamma();assert(P-P1-term).contains_zero();rec.append(dict(a=str(a),x=str(x),residual=str(P-P1-term)))
  hostile=[]
  for a,p in [(0,QQ(1)/2),(QQ(1)/2,0),(QQ(1)/2,1),(9,QQ(1)/2)]:
   try:quantile(a,p)
   except ValueError as e:hostile.append(str(e))
  assert len(hostile)==4
  req=dict(schema='Theory423GammaQuantileRequest-v1',receiver='positive-Gamma-selection-external-iid',shape='3/2',probability='7/8',width='1/281474976710656');(D/'gamma-quantile-request-v1.json').write_text(json.dumps(req,indent=2)+'\n')
  (D/'gamma-quantile-output-v1.json').write_text(json.dumps(dict(schema='Theory423GammaQuantileChecks-v1',status='PASS',rows=rows,shape_recurrence=rec,hostiles=hostile,source='DLMF8.8.5 and receiver-local positive series from the defining integral',automatic_promotions=0),indent=2)+'\n');print('PASS nonintegerGamma quantiles and recurrence')
