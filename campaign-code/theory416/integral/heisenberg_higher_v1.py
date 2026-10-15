from pathlib import Path
from itertools import product
import random,json
D=Path(__file__).parent
s=Path('campaign-code/theory415/integral-history/heisenberg_diagonal_v1.py').read_text();ns={'__file__':__file__};exec(s[s.index('def mul('):s.index('Gs=')],ns);mul,theta,C,delta=[ns[k]for k in ['mul','theta','primitive','delta']]
def obstruction(*g):return C(*g[:5])*theta(*g[5:])+theta(*g[:3])*C(*g[3:])
def power_primitive(n,g):
 z=C(*g[:5])
 for k in range(n-2):z*=theta(*g[5+3*k:8+3*k])
 return z
rng=random.Random(416);Gs=[(0,0,0),(1,2,1),(2,-1,3),(-1,2,-2),(1,1,1),(-2,-2,1)];checks=[]
for n in [2,3,4,5]:
 hit=None
 for _ in range(350):
  g=tuple(rng.choice(Gs)for _ in range(3*n));lhs=delta(lambda *a:power_primitive(n,a),g);rhs=1
  for k in range(n):rhs*=theta(*g[3*k:3*k+3])
  assert lhs==rhs
  if rhs:hit=hit or{'arguments':g,'value':rhs}
 assert hit;checks.append({'cup_power':n,'checks':350,'nonzero_control':hit})
nonzero=None
for _ in range(1000):
 g=tuple(rng.choice(Gs)for _ in range(9));assert delta(obstruction,g)==0
 if obstruction(*g[:8]):nonzero=nonzero or{'arguments':g[:8],'value':obstruction(*g[:8])}
assert nonzero
out={'schema':'Theory416ActualHeisenbergCupPowerAndTripleObstruction-v1','status':'PASS','automatic_promotions':0,'receiver':'OriginalH(Z) integralbarcochains and inherited alpha,y,theta,C','all_arity_cup_power_primitive':'For every n>=2, P_n=C cup theta^(n-2), degree3n-1, satisfiesdelta P_n=theta^n bytheintegral Leibnizrule.','checks':checks,'first_higher_coherence_cocycle':'O8=C cup theta+theta cup C; deltaO8=theta³-theta³=0','nonzero_O8_control':nonzero,'hostile':'The firsttheta² correction doesnotmake thetriplecoherenceidenticallyzero; savedactualinteger8tuplegivesnonzeroO8. Setting nextcorrectionzero fails.','existence_boundary':'H^8(H(Z);Z)=0 from3-dimensionalK(H(Z),1) implies some integralprimitive exists, but doesnot supplytheprescribedbar/cellularprimitiveorboundingoperator. Source2610.02987 quantitativefillingrequires actualintegralcoboundaryandnorm control; no uniformL supplied.','remaining':'Construct explicit7cochainD withdeltaD=O8, transportC,D through actualcellularbarcomparisonandoriginalF3/F3d; retainK/H2,84marks,175inverselinks andall16signcharacters.'}
(D/'heisenberg-higher-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS allaritycupprimitive formula; firsthighercoherenceactualnonzerococycle')
