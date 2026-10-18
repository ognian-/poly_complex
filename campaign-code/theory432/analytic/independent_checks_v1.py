from pathlib import Path
import json, hashlib
from fractions import Fraction
import mpmath as mp
D=Path(__file__).parent;mp.mp.dps=100
rows=[]
# Independent finite group enumeration, without Smith algorithm or Sage.
for u,expected in [(0,[2,2]),(1,[0,4]),(3,[1,3]),(9,[2,2])]:
 ks=[]
 for k in range(1,5):
  mod=3**k;n=sum((9*x+u*y)%mod==0 and 36*y%mod==0 for x in range(mod) for y in range(mod));want=3**sum(min(k,v)for v in expected);assert n==want;ks.append([mod,n])
 rows.append(dict(family='pd',offdiagonal=u,independent_method='Enumerate kernels of specialized matrix over every Z/3^k, k1..4',kernel_sizes=ks,status='PASS',authority='exact finite independent reconstruction of stated Smith consequences'))
# Independent incomplete-gamma special function, not rational interpreter implementation.
for case in ['original','changed']:
 out=json.loads((D/('bits-public-'+case+'-output-v2.json')).read_text());r=out['request'];z=out['original_result']
 for a,p,iv in zip(r['shapes'],r['prefixes'],z['gamma_enclosures']):
  ul=mp.mpf(int(p,2))/2**len(p);ur=mp.mpf(int(p,2)+1)/2**len(p)
  lo,hi=[mp.mpf(Fraction(t).numerator)/Fraction(t).denominator for t in iv]
  assert mp.gammainc(a,0,lo)/mp.gamma(a)<ul and mp.gammainc(a,0,hi)/mp.gamma(a)>ur
 rows.append(dict(family='bits',case=case,status='PASS',authority='100-digit independent special-function diagnostic; exact rational proof stays in service'))
# Independent direct log quotient derivatives, no Taylor coefficient or interval recurrence reused.
q=mp.mpf(2)/5
def ratio(w):
 d=w*mp.log(w/q)+(1-w)*mp.log((1-w)/(1-q));p=(w-q)*mp.log(w*(1-q)/(q*(1-w)));return p/d
w=mp.findroot(lambda x:mp.diff(ratio,x),(.49,.51));val=ratio(w)
assert mp.mpf('0.4998624708')<w<mp.mpf('0.4998624709') and mp.mpf('1.98650314760')<val<mp.mpf('1.98650314761')
assert min(mp.diff(ratio,q+mp.mpf(i)/5000,2)for i in range(1,1000))>mp.mpf('2.6')
rows.append(dict(family='npt',status='PASS',stationary_weight=str(w),value=str(val),authority='Independent 100-digit direct-log derivative diagnostic only; exhaustive interval proof remains separate'))
# Independent high precision inverse check, no interval Rouché proof reused.
for case in ['original','changed']:
 o=json.loads((D/('period-public-'+case+'-output-v2.json')).read_text());r=o['request'];a=mp.mpf(1)/8;b=mp.mpf(r['sector'])/8;c=mp.mpf(r['sector']+5)/8
 def rat(s):f=Fraction(s);return mp.mpf(f.numerator)/f.denominator
 target=mp.hyp2f1(a,b,c,-rat(r['center']))+mp.mpc(*[rat(t)for t in r['observation_offset']]);z=mp.mpc(*[rat(t)for t in o['certified_inverse_center']]);err=abs(mp.hyp2f1(a,b,c,-z)-target);assert err<mp.mpf('1e-65')
 rows.append(dict(family='period',case=case,status='PASS',residual=str(err),authority='Independent 100-digit hypergeometric residual diagnostic; certification remains outward Arb'))
(D/'independent-checks-v1.json').write_text(json.dumps(dict(schema='Theory432IndependentChecks-v1',rows=rows,status='PASS',not_independent_mathematical_families=True,automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows))
