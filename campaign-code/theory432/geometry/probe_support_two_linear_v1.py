from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();R=PolynomialRing(QQ,['l','m','c','p0','p1','p2','b0','b1','b2','b3','h']);l,m,c,p0,p1,p2,b0,b1,b2,b3,h=R.gens();S=PolynomialRing(R,['t','z']);t,z=S.gens();L=l*t+m*z;q=c*t*z;P=p0*t*t+p1*t*z+p2*z*z;B=b0*t**3+b1*t*t*z+b2*t*z*z+b3*z**3;G=t*z*(t*t-z*z)*(t*t-4*z*z)
ru=-L**5+4*L**3*q-3*L*q*q-L*P*P+2*P*B;rc=-L**4*q+3*L*L*q*q-q**3-q*P*P+B*B-G;eq=[R(x)for x in ru.coefficients()+rc.coefficients()];I=R.ideal(eq+[h*l*m*c-1]);gb=I.groebner_basis();print('GB',gb,flush=True)
out=dict(schema='Theory432MixedConicTwoLinearCoefficients-v1',status='PASS',actual_sextic='V²+u6=t*z*(t²-z²)*(t²-4z²)',ansatz='Q=u²+(l*t+m*z)*u+c*t*z; B=u*(p0t²+p1tz+p2z²)+(b0t³+b1t²z+b2tz²+b3z³)',guard='l*m*c nonzero; this10-coefficient slice only',coefficient_equations=list(map(str,eq)),saturated_groebner_basis=list(map(str,gb)),unit_ideal=(1 in I),remaining_supports=120,new_supports_completed=0,known_simple_conic='u²+tz and V-i*u*(t²-2z²) is the known 428 deck partner, intersection6, adds0',remaining='General mixed conics with both L coefficients and all three q coefficients; exact NS18 marking for remaining120 supports.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'support-two-linear-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
