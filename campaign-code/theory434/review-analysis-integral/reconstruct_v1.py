from sage.all import *
from pathlib import Path
from itertools import product
import json, hashlib
ROOT=Path('/home/ogi-agent/github/poly_complex')
D=ROOT/'campaign-code/theory434/review-analysis-integral'
def load(p):return json.loads((ROOT/p).read_text())
src=(ROOT/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text()
ns={'__file__':str(ROOT/'campaign-code/theory386/integral-history/work2_metric_v1.py')}
exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k] for k in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)])
B=Ar*diagonal_matrix(w)
z=load('campaign-code/theory434/integral-history/work2-successor-output-v1.json')
g=load('campaign-code/theory434/integral-history/work2-global-successor-output-v3.json')
P=PolynomialRing(QQ,'s');s=P.gen()
u=vector(P,z['scaled324']);n=vector(ZZ,z['integer_periods']);r=QQ(z['radius'])
period=vector(P,load('campaign-code/theory432/integral-history/work2-wall-output-v2.json')['full85_periods'])
assert A*diagonal_matrix(w)*u==period-n
active=dict(z['active_bounds'])
for ep,lm in zip(map(QQ,z['interval']),z['endpoint_multipliers']):
 uv=vector(QQ,[f(ep) for f in u]);grad=2*uv+B.T*vector(QQ,lm)
 assert max(abs(x)for x in uv)<=r
 assert all(uv[i]==sg*r and sg*grad[i]<=0 for i,sg in active.items())
 assert all(grad[i]==0 for i in range(324)if i not in active)
lo,hi=map(QQ,g['interval'])
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-r*norms[i])(lo),(period[i]-r*norms[i])(hi))),floor(max((period[i]+r*norms[i])(lo),(period[i]+r*norms[i])(hi)))+1)for i in range(85)]
sectors={tuple(x)for x in product(*boxes)if sum(x[:81])==0}
certs=g['complete_primary_and_secondary_certificates']
assert {tuple(c['integer_periods'])for c in certs}|{tuple(n)}==sectors
G=(B*B.T).inverse();E=u*u
for c in certs:
 cn=vector(ZZ,c['integer_periods']);y=vector(QQ,c.get('dual',c.get('primary_dual')))
 assert sum(abs(t)for t in y*A*diagonal_matrix(w))<=1
 gap=y*(period-cn)-r
 assert min(gap(lo),gap(hi))>=0
 if c['kind']=='primary':assert min(gap(lo),gap(hi))>0
 else:
  rhs=vector(P,[period[i]-cn[i]for i in rows]);q=rhs*G*rhs-E
  pts=[lo,hi]
  if q.degree()==2 and q[2]>0 and lo<-q[1]/(2*q[2])<hi:pts.append(-q[1]/(2*q[2]))
  assert min(q(t)for t in pts)>0
out={'schema':'Theory434IndependentAnalyticIntegralChecks-v1','status':'PASS','Work2':{'all85_affine_equations':True,'independent_endpoint_KKT':True,'entire_interval_by_affine_convexity':True,'complete_reenumerated_sectors':len(sectors),'dual_normalizations_rechecked':len(certs),'independent_secondary_lower_bounds':sum(c['kind']=='secondary'for c in certs),'global_interval':g['interval'],'own_sector_interval':z['interval']},'automatic_promotions':0}
(D/'independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
