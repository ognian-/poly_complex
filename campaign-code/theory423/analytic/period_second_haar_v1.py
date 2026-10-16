"""Independent genuine second-loop Haar period against root423 monodromy."""
from sage.all import *
from pathlib import Path
import json,hashlib
from fractions import Fraction
D=Path(__file__).parent;R=RealBallField(200);C=ComplexBallField(200);I=C.gen(0);pi=R.pi();rows=[]
for radius in [QQ(5)/4,QQ(4)/3]:
 def f(theta,analytic):
  z=C(radius)*(I*theta).exp();a,b,c=1+1/z**2,1+z/(3*I),1+z/(5*I)
  if analytic and not all(x.real()>0 for x in [a,b,c]):return C(NaN)
  return 1/(R(15).sqrt()*((a.log(analytic=analytic)+b.log(analytic=analytic)+c.log(analytic=analytic))/2).exp())
 vals=[]
 for j in range(8):
  z=C.integral(f,C(2*pi)*QQ(j)/8,C(2*pi)*QQ(j+1)/8,abs_tol=R(2)**-140,rel_tol=R(2)**-140)
  assert z.real().is_finite() and z.imag().is_finite();vals.append(z/(C(2*pi)/8))
 levels=[];cur=vals[:]
 while len(cur)>1:
  levels.append([(cur[2*j]-cur[2*j+1])/2 for j in range(len(cur)//2)]);cur=[(cur[2*j]+cur[2*j+1])/2 for j in range(len(cur)//2)]
 period=12*pi*cur[0];assert period.real().rad()<QQ(1)/10**40 and period.imag().rad()<QQ(1)/10**40;assert period.imag().contains_zero() and period.real().lower()>0
 rows.append(dict(radius=str(radius),cell_means=list(map(str,vals)),haar_details=[list(map(str,lev))for lev in levels],six_turn_period=str(period)))
 if len(rows)==1:first=period
 else:assert(period-first).contains_zero()
source=Path('campaign-code/theory423/root/ns-second-loop-output-v1.json');root=json.loads(source.read_text());lo,hi=[QQ(Fraction(x).numerator)/Fraction(x).denominator for x in root['periods'][-1]['six_turn_real_period']];assert(first.real()-R((lo+hi)/2,(hi-lo)/2)).contains_zero()
(D/'period-second-haar-output-v1.json').write_text(json.dumps(dict(schema='Theory423SecondGeometricHaarPeriod-v1',status='PASS-CERTIFIED-CHANGED-RADII',rows=rows,root_monodromy_pin=dict(path=str(source),sha256=hashlib.sha256(source.read_bytes()).hexdigest()),remaining='Two genuine quotient-differential periodfunctionals do notidentify original98cycles orall49forms; rootintegralintersection/tether packet remains authoritativeinput.',automatic_promotions=0,root_adjudicated=False,native_composable=False),indent=2)+'\n');print('PASS second actual Haarperiod',first)
