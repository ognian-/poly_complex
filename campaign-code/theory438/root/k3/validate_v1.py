from pathlib import Path
from hashlib import sha256
import json,copy
import sympy as s
from kummer_quotient_checker_v1 import run,Rejected
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
base=dict(schema='Theory438KummerQuotientRequest-v1',a='2',mode='nonisogenous-kummer',automatic_promotions=0)
checks=[]
for a in ['2','5/2','11/6']:
 req={**base,'a':a};out=run(req)
 (HERE/f'positive-{a.replace("/","_")}-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 checks.append(dict(test='changed parameter '+a,status='PASS'))
out=run({**base,'a':'3','mode':'equation-fibres'})
assert out['written_theorem_application'] is None
checks.append(dict(test='smooth fibres without rank4 certificate',status='PASS'))
cases=[dict(a='0'),dict(a='1'),dict(a='-1'),dict(a='3'),dict(a=True),dict(a='1/0'),dict(mode='general-Hodge'),dict(quotient_degree=True),dict(quotient_degree=4),dict(expected_fibres=['IV','IV','I0*','IV*']),dict(automatic_promotions=False),dict(automatic_promotions=0.0),dict(expected_target_gram=[[0,1,0,0],[1,0,0,0],[0,0,0,3],[0,0,3,0]]),dict(root_adjudicated=True)]
for delta in cases:
 try:run({**base,**delta})
 except (ValueError,TypeError) as e:checks.append(dict(test=delta,status='REJECT-AS-REQUIRED',reason=str(e)))
 else:raise AssertionError(delta)
# Generic equation and infinity checks over Q(a), independent of numeric a.
a,u,t,X,v,x,y=s.symbols('a u t X v x y')
d=u*u-4*a*a;b=1+a*a;B=-d**3*(u-b)**2
assert s.expand(t**12*B.subs(u,1/t)+t**4*(1-4*a*a*t*t)**3*(1-b*t)**2)==0
assert s.factor(s.discriminant((u-2*a)*(u+2*a)*(u-b),u))==16*a*a*(a-1)**4*(a+1)**4
assert s.expand((y*y-x**3-B).subs({x:d*X,y:d*v})-d*d*(v*v-d*(X**3-(u-b)**2)))==0
checks.append(dict(test='generic equation, infinity and branch discriminant',status='PASS'))
def pin(p):
 p=Path(p);raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
(HERE/'example-request-v1.json').write_text(json.dumps(base,indent=2)+'\n')
packet=dict(schema='Theory438KummerFiniteValidation-v1',status='PASS',checks=checks,
 input_pins=[pin(HERE/'kummer_quotient_checker_v1.py'),pin(HERE/'actual-kummer-proof-v1.md')],automatic_promotions=0)
(HERE/'validation-output-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
print('PASS',len(checks),'bounded exact checks; geometric proof requires independent review')
