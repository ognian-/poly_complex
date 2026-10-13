"""New regular observer of the pinned literal time-five law, outward arithmetic."""
from sage.all import QQ,RealBallField,ComplexBallField,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;B=RealBallField(768);C=ComplexBallField(768);R=RealIntervalField(190)
p=QQ(3)/2;h=QQ(1)/200;lo=-40;hi=32
c0=B.euler_constant()+B(QQ(3)/4).log()/2;v=B(0)
for k in range(int(lo/h),int(hi/h)):
 t=B((QQ(k)+QQ(1)/2)*h);z=C(0,1)*(QQ(3)/4*t.exp()).sqrt()
 rr=(z.exp()*z.exp_integral_e(1)).real();v+=h*(p*t-5*(c0+t/2+rr)).exp()
lip=max(p,QQ(5)/2-p);m=max(p*p,(p-QQ(5)/2)**2)+QQ(5)/8
err=v*m*h*h/24*B(lip*h/2).exp();lower=B(p*lo).exp()/p;upper=(-5*c0+(p-QQ(5)/2)*hi).exp()/(QQ(5)/2-p)
answer=R(v.add_error(err+lower+upper)/B(p).gamma())
out={'schema':'Theory400NewThreeHalfMellin-v1','p':'3/2','cells':int((hi-lo)/h),'step':str(h),'interval':[str(answer.lower().exact_rational()),str(answer.upper().exact_rational())],'midpoint_error_before_gamma':str(err),'lower_tail_before_gamma':str(lower),'upper_tail_before_gamma':str(upper),'proof':'Integral c^(p-1)L(c)dc/Gamma(p). In log c, |fprime|<=max(p,5/2-p)f and |fsecond|<=max(p²,(p-5/2)²)+5/8 times f. Positive tails use L<=1 and L<=exp(-5c0)c^-5/2. add_error return assigned.','authority':'outward-certified original regular observer; neither density nor inverse-law algorithm','automatic_promotions':0}
(D/'three-half-mellin-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(answer)
