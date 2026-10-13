"""Tighter four regular observers for new ill-conditioned seven-scale chart."""
from sage.all import QQ,RealBallField,ComplexBallField,RealIntervalField
from pathlib import Path
import json,math
D=Path(__file__).parent;B=RealBallField(768);C=ComplexBallField(768);R=RealIntervalField(190)
ps=[QQ(1)/2,QQ(1),QQ(3)/2,QQ(2)];h=QQ(1)/400;lo=-64;hi=64;c0=B.euler_constant()+B(QQ(3)/4).log()/2;vs=[B(0)for p in ps];second=[B(0)for p in ps]
for k in range(int(lo/h),int(hi/h)):
 t=B((QQ(k)+QQ(1)/2)*h);z=C(0,1)*(QQ(3)/4*t.exp()).sqrt();
 if t>12:
  W=sum((-1)**j*math.factorial(j)/z**(j+1) for j in range(24));errW=B(math.factorial(24))/abs(z)**25;W=C(W.real().add_error(errW),W.imag().add_error(errW))
 else:W=z.exp()*z.exp_integral_e(1)
 rr=W.real();logL=-5*(c0+t/2+rr);phi1=(QQ(5)/2*z*W).real();phi2=(QQ(5)/4*z*(1+z)*W).real()
 for j,p in enumerate(ps):
  f=(p*t+logL).exp();vs[j]+=h*f;second[j]+=h**3/24*f*((p-phi1)**2-phi2)
rows=[]
for p,v,correction in zip(ps,vs,second):
 lip=max(p,QQ(5)/2-p);m=lip**4+6*lip**2*QQ(5)/8+3*(QQ(5)/8)**2+4*lip*QQ(5)/8+QQ(5)/8;err=v*m*h**4/1920*B(lip*h/2).exp();lower=B(p*lo).exp()/p;upper=(-5*c0+(p-QQ(5)/2)*hi).exp()/(QQ(5)/2-p);answer=R((v+correction).add_error(err+lower+upper)/B(p).gamma())
 rows.append({'p':str(p),'interval':[str(answer.lower().exact_rational()),str(answer.upper().exact_rational())],'midpoint_error_before_gamma':str(err),'lower_tail':str(lower),'upper_tail':str(upper)})
out={'schema':'Theory400FourthOrderTailRegularObservers-v1','rows':rows,'step':str(h),'log_interval':[lo,hi],'cells':int((hi-lo)/h),'reason':'Newfour-observerseven-nodechartcertification requires narrower independentrectangle; completedoldlawsarenotreplayed fornewcredit.','automatic_promotions':0}
(D/'fourth-order-tail-observers-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['p'],r['interval'])for r in rows])
