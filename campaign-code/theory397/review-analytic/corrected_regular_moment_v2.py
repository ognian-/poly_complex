"""Independent reviewer correction: assign nonmutating Sage add_error returns. Original sealed source preserved."""
from sage.all import QQ,RealBallField,ComplexBallField,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;B=RealBallField(768);C=ComplexBallField(768);R=RealIntervalField(170);c0=B.euler_constant()+B(QQ(3)/4).log()/2
h=QQ(1)/100;values={1:B(0),2:B(0)}
for k in range(-1600,3600):
 t=B(QQ(2*k+1)/200);c=t.exp();a=(QQ(3)/4*c).sqrt();z=C(0,1)*a;rr=(z.exp()*z.exp_integral_e(1)).real();LL=(-5*(c0+t/2+rr)).exp()
 for p in [1,2]:values[p]+=h*(p*t).exp()*LL
rows=[]
for p in [1,2]:
 # Forf=e^(pt)L(e^t), f''/f=(p-c*kappa)^2-integral cs/(1+cs)^2 dnu.
 # 0<=c*kappa<=5/2 and 0<=lastintegral<=5/8; |f'|<=max(p,5/2-p)f.
 M=max(QQ(p)**2,(QQ(p)-QQ(5)/2)**2)+QQ(5)/8;Lip=max(QQ(p),QQ(5)/2-p)
 error=values[p]*M*h*h/24*(B(Lip*h/2)).exp();small=B(-16*p).exp()/p;large=(-5*c0).exp()*B(-(QQ(5)/2-p)*36).exp()/(QQ(5)/2-p)
 val=values[p].add_error(error+small+large);ir=R(val);rows.append({'p':p,'interval':[str(ir.lower().exact_rational()),str(ir.upper().exact_rational())],'midpoint_error_bound':str(error),'lower_tail_bound':str(small),'upper_tail_bound':str(large)})
old=json.load(open(D.parent/'analytic/five-residue-output-v1.json'));candidate=R(*map(QQ,old['candidate_independent_regular_p2']));actual=R(*map(QQ,rows[1]['interval']));print('bounds',candidate,actual,rows);assert candidate.upper()<actual.lower()
out={'schema':'Theory397IndependentRegularMellin-v1','tests':[13],'representation':'R(c)=Re[e^(i sqrt(3c/4)) E1(i sqrt(3c/4))]=integral_0^infinity e^-x x/(x²+3c/4)dx; L(c)=exp[-5(c0+log(c)/2+R(c))].','quadrature':'5200 outward-ball midpoint cells ofwidth1/100 inlogc on[-16,36]; exact Thorinmass derivative bounds control midpoint error and positive tails control both ends.','midpoint_proof':'f=e^(p t)L(e^t), |fprime|<=max(p,5/2-p)f and |fsecond|<=M f, M=max(p²,(p-5/2)²)+5/8. Cellerror<=h³M exp(Lip*h/2)fmid/24.','rows':rows,'four_scale_p2_disjoint':True,'guard':'Original positive Mellinintegral0<p<5/2; no meromorphiccontinuation or sampling/nativeclaim.','unsuccessful_attempt':'Adaptive complex-ball quadrature encountered nonfinite enclosures atlarge imaginary E1arguments; no certificate used. Replaced by realmidpoint bounds with explicit derivative theorem.','automatic_promotions':0,'native_composition':False}
(D/'corrected-regular-moment-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('independent p1,p2',rows)
