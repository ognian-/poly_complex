from pathlib import Path
import json,sys,hashlib
from fractions import Fraction
from sage.all import QQ,RealBallField,var,diff,simplify
D=Path(__file__).parent;sys.path.insert(0,str(D))
import witt_detector_v1 as w
import elementary_bits_v2 as b
R=RealBallField(180)
checks=[]
for N in range(27,31):
 for n in range(1,7):
  for c in [1,2]:
   z=w.evaluate(dict(schema='Theory429WittDetectorRequest-v1',receiver='F3[t,e]/e10-to-F3[t,d]/dN-e-to-d3',target_thickness=N,witt_length=n,root_power=3,coefficient_at_one=c))
   assert z['nonzero']==(N>=28 and n>=4)
   checks.append(dict(family='pd',N=N,n=n,c=c,coefficient=z['detector_coefficient'],nonzero=z['nonzero'],PASS=True))
for p,m,j,theta in [(1,8,12,'1/4'),(63,6,20,'4'),(7,12,24,'3/2'),(255,8,12,'1')]:
 z=b.evaluate(dict(schema='Theory429ElementaryBitsRequest-v1',receiver='actual-GEM-positive-real-log-and-power-port',dyadic_numerator=p,dyadic_bits=m,power=theta,precision=j))
 u=R(QQ(p)/2**m);log=u.log();pow=(R(QQ(theta))*log).exp()
 for field,value in [('log_enclosure',log),('power_enclosure',pow)]:
  lo,hi=[R(QQ(s)) for s in z[field]];assert lo<value and value<hi
 checks.append(dict(family='bits',p=p,m=m,j=j,theta=theta,independent_ball_enclosures=True,PASS=True))
u,t=var('u t');a=QQ(1)/8;f=(1+t*u)**(-a);g=-a*u/(1+t*u)
assert (diff(g,u,2)-2*a*t/(1+t*u)**3).simplify_full()==0
assert (diff(f,u,2)-a*(a+1)*t*t/(1+t*u)**(a+2)).simplify_full()==0
assert a*a*(a+1)/32==QQ(9)/16384
checks.append(dict(family='period',exact_second_derivatives=True,coefficient='9/16384',PASS=True))
for N,n,coef in [(10,3,9),(28,3,0),(28,4,27)]:
 exponent=9 if N==10 else 27;v=next(i for i in range(6)if 3**i>=N);assert exponent%(3**min(v,n))==coef
checks.append(dict(family='pd',source_length3_target_length4=True,PASS=True))
pinchecks=[]
for name in ['runtime-inputs-v1.json','runtime-inputs-v2.json']:
 z=json.loads((D/name).read_text())
 def walk(v):
  if isinstance(v,dict):
   if 'path'in v and 'sha256'in v:
    p=Path(v['path']);assert hashlib.sha256(p.read_bytes()).hexdigest()==v['sha256'];pinchecks.append(str(p))
   for q in v.values():walk(q)
  elif isinstance(v,list):
   for q in v:walk(q)
 walk(z)
out=dict(schema='Theory429AnalyticIndependentMathControls-v1',status='PASS',checks=checks,count=len(checks),runtime_dependency_checks=len(pinchecks),automatic_promotions=0,native_composable=False,independent_researcher=False,scope='Independent formulas and arithmetic implementations within this agent; not fresh independent review. No parent compound predicate closed.')
(D/'math-controls-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),len(pinchecks))
