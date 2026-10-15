"""Noninteger-shape Gamma quantile and finite-GEM selected prefix checker."""
from sage.all import *
from pathlib import Path
import json,re,sys
D=Path(__file__).parent;R=RealBallField(200)
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError("duplicate key")
  d[k]=v
 return d
def rat(s):
 if type(s)is not str or len(s)>50 or re.fullmatch(r'(0|[1-9][0-9]*)(/[1-9][0-9]*)?',s)is None:raise ValueError('rational string required')
 q=QQ(s)
 if str(q)!=s:raise ValueError('canonical rational required')
 return q
def uniform(s):
 if type(s)is not str or not 12<=len(s)<=128 or set(s)-{'0','1'}:raise ValueError('each uniform prefix requires12..128literalbits')
 lo=QQ(int(s,2))/2**len(s);hi=lo+QQ(1)/2**len(s)
 if not 0<lo<hi<1:raise ValueError('boundaryprefix needs morebits')
 return R(lo).union(R(hi)),lo,hi
def cdf(a,x):return R(a).gamma_inc_lower(R(x))/R(a).gamma()
def quantile(a,u):
 lo=QQ(0);hi=QQ(1)
 while cdf(a,hi).lower()<=u:
  hi*=2
  if hi>1024:raise ValueError('quantilebracketbudget')
 for _ in range(64):
  mid=(lo+hi)/2;v=cdf(a,mid)
  if v.upper()<u:lo=mid
  elif v.lower()>u:hi=mid
  else:raise ValueError('quantile comparison requires moreprecision')
 return lo,hi
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','u','selection_shape','terms','prefixes'} or z['schema']!='Theory417GammaGEMPrefixRequest-v1' or z['receiver']!='original-continuous-Gamma-GEM-with-external-iid-premise':raise ValueError('strict original receiver')
 u,a=map(rat,[z['u'],z['selection_shape']]);n=z['terms']
 if not QQ(1)/2<=u<=8 or not QQ(1)/2<=a<=4 or type(n)is not int or not 1<=n<=8:raise ValueError('bounded u/shape/terms')
 names=['G']+[f'V{i}'for i in range(n)]+[f'X{i}'for i in range(n)]+['selection']
 if type(z['prefixes'])is not dict or set(z['prefixes'])!=set(names):raise ValueError('exact named independent uniform streams required')
 us={k:uniform(z['prefixes'][k])for k in names};alpha=u/2
 gl,_=quantile(alpha,us['G'][1]);_,gh=quantile(alpha,us['G'][2]);G=R(gl).union(R(gh));remaining=R(1);M=R(0);sticks=[]
 for i in range(n):
  V=1-us[f'V{i}'][0]**(1/alpha);X=-us[f'X{i}'][0].log();P=remaining*V;M+=P*R(QQ(3)/4)/(X*X);remaining*=1-V;sticks.append(str(P))
 Z=G*M;selection=cdf(a,Z);S=us['selection'][0]
 decision='ACCEPT' if S.upper()<selection.lower() else 'REJECT' if S.lower()>selection.upper() else 'NEEDS_MORE_BITS'
 def enc(v):return [str(QQ(v.lower())),str(QQ(v.upper()))]
 return {'schema':'Theory417GammaGEMPrefixOutput-v1','status':'PASS','request':z,'alpha':str(alpha),'gamma_quantile_interval':enc(G),'finite_Zn_interval':enc(Z),'finite_Zn_display':str(Z),'selection_probability_interval':enc(selection),'selection_decision':decision,'retained_stick_intervals':sticks,'residual_stick_interval':enc(remaining),'law_guard':'If the named streams are independent uniform infinite bitstreams, G isGamma(alpha,1),Vi areBeta(1,alpha),Xi areExp(1); actual finiteZn andGamma-selection lawfollow. A supplied deterministicprefix alone proves only containment, not that law.','infinite_tail_guard':'No bound on original Z-Zn is inferred from the residual stick alone because marksb/X²areunbounded. Use the actual completed fractional-moment/TVproducer separately.','automatic_promotions':0,'native_composable':False}
if __name__=='__main__':
 if len(sys.argv)>1:
  try:
   p=Path(sys.argv[1]);assert p.stat().st_size<10000
   print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=unique)),indent=2))
  except(ValueError,TypeError,KeyError,AssertionError)as e:print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
 else:
  def bits(q,N=24):return format(floor(QQ(q)*2**N),f'0{N}b')
  pref={k:bits(v)for k,v in [('G',QQ(7)/10),('V0',QQ(1)/2),('V1',QQ(2)/3),('X0',QQ(2)/5),('X1',QQ(3)/5),('selection',QQ(1)/100)]}
  base={'schema':'Theory417GammaGEMPrefixRequest-v1','receiver':'original-continuous-Gamma-GEM-with-external-iid-premise','u':'3','selection_shape':'3/2','terms':2,'prefixes':pref}
  rows=[evaluate(base),evaluate(dict(base,u='5/2',selection_shape='2/3',prefixes=dict(pref,selection=bits(QQ(999)/1000))))]
  fine=evaluate(dict(base,prefixes={k:v+'10101010'for k,v in pref.items()}));lo,hi=map(QQ,rows[0]['finite_Zn_interval']);fl,fh=map(QQ,fine['finite_Zn_interval']);assert lo<=fl<=fh<=hi
  assert rows[0]['selection_decision']=='ACCEPT' and rows[1]['selection_decision']=='REJECT'
  hostile=[]
  for change in [{'prefixes':dict(pref,G='0'*24)},{'receiver':'deterministic-prefix-proves-iid'},{'prefixes':dict(pref,X0='101')}]:
   try:evaluate(dict(base,**change))
   except ValueError as e:hostile.append(str(e))
  assert len(hostile)==3
  (D/'gamma-gem-prefix-output-v1.json').write_text(json.dumps({'schema':'Theory417GammaGEMPrefixChecks-v1','status':'PASS','cases':rows,'refined_same_prefix':fine,'nested_interval_verified':True,'hostiles':hostile,'automatic_promotions':0},indent=2)+'\n');print('PASS nonintegerGammaquantile finiteGEM andselection;nestedrefinement')

# adversarial changed verified source
