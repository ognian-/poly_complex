"""Tighter four regular observers for new ill-conditioned seven-scale chart."""
from sage.all import QQ,RealBallField,ComplexBallField,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;B=RealBallField(768);C=ComplexBallField(768);R=RealIntervalField(190)
ps=[QQ(1)/2,QQ(1),QQ(3)/2,QQ(2)];h=QQ(1)/400;lo=-64;hi=64;c0=B.euler_constant()+B(QQ(3)/4).log()/2;vs=[B(0)for p in ps]
for k in range(int(lo/h),int(hi/h)):
 t=B((QQ(k)+QQ(1)/2)*h);z=C(0,1)*(QQ(3)/4*t.exp()).sqrt();rr=(z.exp()*z.exp_integral_e(1)).real();logL=-5*(c0+t/2+rr)
 for j,p in enumerate(ps):vs[j]+=h*(p*t+logL).exp()
rows=[]
for p,v in zip(ps,vs):
 lip=max(p,QQ(5)/2-p);m=max(p*p,(p-QQ(5)/2)**2)+QQ(5)/8;err=v*m*h*h/24*B(lip*h/2).exp();lower=B(p*lo).exp()/p;upper=(-5*c0+(p-QQ(5)/2)*hi).exp()/(QQ(5)/2-p);answer=R(v.add_error(err+lower+upper)/B(p).gamma())
 rows.append({'p':str(p),'interval':[str(answer.lower().exact_rational()),str(answer.upper().exact_rational())],'midpoint_error_before_gamma':str(err),'lower_tail':str(lower),'upper_tail':str(upper)})
out={'schema':'Theory400RefinedRegularObservers-v1','rows':rows,'step':str(h),'log_interval':[lo,hi],'cells':int((hi-lo)/h),'reason':'Newfour-observerseven-nodechartcertification requires narrower independentrectangle; completedoldlawsarenotreplayed fornewcredit.','automatic_promotions':0}
(D/'refined-observers-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['p'],r['interval'])for r in rows])
