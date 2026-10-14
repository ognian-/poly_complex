"""Cache interval cell probes and compare identical primitive evaluation costs."""
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory404/analytic/geometric_connection_v1.py').read_text()
# Import only definitions through integrand, avoiding any historical run/output.
head=src[:src.index('rows=[]')];mid=src[src.index('def integrand('):src.index('def enclosure(')]
ns={'__file__':str(D/'equal_cost_period_v1.py')};exec(head+'\n'+mid,ns)
QQ,R,integrand,enc,periods=[ns[k]for k in ['QQ','R','integrand','enc','periods']]
def run(z,kind,budget,adaptive):
 calls=0;cache={};leaves=[]
 def get(a,b):
  nonlocal calls
  key=(a,b)
  if key not in cache:
   cache[key]=integrand(key,z,kind)*(b-a);calls+=1
  return cache[key]
 for i in range(4):
  a,b=QQ(i)/4,QQ(i+1)/4;leaves.append((a,b));get(a,b)
 while calls+2<=budget:
  k=max(range(len(leaves)),key=lambda j:(float(get(*leaves[j]).absolute_diameter()) if adaptive else float(leaves[j][1]-leaves[j][0]),-j))
  a,b=leaves.pop(k);m=(a+b)/2;leaves[k:k]=[(a,m),(m,b)];get(a,m);get(m,b)
 v=sum(get(a,b) for a,b in leaves)
 assert calls==budget and len(cache)==calls
 return dict(primitive_interval_evaluations=calls,leaves=len(leaves),arithmetic='same 180-bit real interval integrand; cached cell scores; selection comparisons not assigned arithmetic cost',enclosure=enc(v),width=str(v.absolute_diameter()),leaf_endpoints=[[str(a),str(b)]for a,b in leaves])
rows=[]
for z in [QQ(1)/5,QQ(2)/3]:
 for kind in [1,2]:
  for budget in [60,124]:
   u=run(z,kind,budget,False);a=run(z,kind,budget,True)
   target=periods(z)[0,0] if kind==1 else periods(1-z)[0,1]/R(z)**(QQ(1)/3)
   assert all(not R(*map(QQ,r['enclosure'])).intersection(target).is_NaN()for r in [u,a])
   rows.append(dict(z=str(z),kind=kind,budget=budget,uniform=u,adaptive=a,adaptive_narrower=R(a['width'])<R(u['width'])))
out=dict(schema='Theory405EqualPrimitiveCostPeriod-v1',automatic_promotions=0,checks=rows,
 receiver='Actual endpoint-regularized adjacent geometric periods of C_a:z^6=t(t²-1)(t²-a²), with the inherited branch and same deck-closing factor retained.',
 result='Caching each leaf enclosure removes repeated adaptive rescoring evaluations. Each method uses exactly the same number of primitive interval-integrand evaluations and the same arithmetic precision; changed z=1/5,2/3 and two budgets are tested.',
 guards=['Equal primitive integrand evaluations do not imply equal wall-clock or selection-comparison cost.','This rank-two symmetric family is distinct from the original rank-four moving-root path.','Interval overlap and a narrower enclosure do not identify an exact Betti class or prove algebraicity.'],native_ports=0)
(D/'equal-cost-period-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS equal primitive cost on 8 changed geometric period cases:',sum(x['adaptive_narrower']for x in rows),'adaptive wins')
