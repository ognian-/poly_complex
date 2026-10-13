"""Changed quadrature of the literal time-five observer, with outward remainder."""
from sage.all import QQ,RealBallField,ComplexBallField,RealIntervalField
from pathlib import Path
import json
O=Path(__file__).parent;D=O.parent/'analytic'
B=RealBallField(640);C=ComplexBallField(640);R=RealIntervalField(250)
p=QQ(1)/2;h=QQ(1)/320;left=-44;right=30
c0=B.euler_constant()+B(QQ(3)/4).log()/2
total=B(0)
for j in range(left*320,right*320):
    t=B((QQ(j)+QQ(1)/2)*h);u=C(0,1)*(QQ(3)/4*t.exp()).sqrt()
    total+=h*(p*t-5*(c0+t/2+(u.exp()*u.exp_integral_e(1)).real())).exp()
# For the log-coordinate integrand f, |f'|<=2 f, |f''|<=37/8 f.
midpoint=total*B(QQ(37)/8)*h*h/24*B(h).exp()
tails=B(p*left).exp()/p+(-5*c0+B((p-QQ(5)/2)*right)).exp()/(QQ(5)/2-p)
enclosure=R(total.add_error(midpoint+tails)/B.pi().sqrt())
old=R(*map(QQ,json.loads((D/'half-mellin-output-v1.json').read_text())['interval']))
assert enclosure.lower()>old.lower() and enclosure.upper()<old.upper()
out={'automatic_promotions':0,'cells':(right-left)*320,'step':str(h),'window':[left,right],'precision':640,'interval':[str(enclosure.lower().exact_rational()),str(enclosure.upper().exact_rational())],'strictly_inside_proposer_interval':True,'log_derivative_derivation':'L(c)=exp(-integral log(1+cs)nu(ds)), nu total 5/2. d_t log f lies in[-2,1/2]; its second derivative has magnitude <=(5/2)/4=5/8. Thus |fsecond|<=37f/8.','scope':'Original negative half moment at time five; no scaled law, physical observation map, or point mixture root asserted.'}
(O/'half-observer-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Independent half observer strictly inside saved interval',enclosure)
