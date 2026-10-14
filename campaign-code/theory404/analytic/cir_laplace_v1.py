from sage.all import QQ,SR,var,diff,sqrt,sinh,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(160);z,a,B,k=var('z a B k');h=a/z*sinh(k*(B-z))/sinh(k*(B-a));expr=(diff(h,z,2)+2/z*diff(h,z)-k*k*h).simplify_full();assert expr==0
rows=[]
for aa in [QQ(1)/3,QQ(1)/9,QQ(1)/81]:
 zz=QQ(1);bb=QQ(2);hh=R(aa*(bb-zz)/(zz*(bb-aa)))
 for lam in [QQ(1)/8,QQ(1)/2]:
  kk=R(lam).sqrt();physical=(bb-aa)/(bb-zz)*(kk*(bb-zz)).sinh()/(kk*(bb-aa)).sinh()
  rp=(-1+(1+16*R(lam)).sqrt())/2;rm=(-1-(1+16*R(lam)).sqrt())/2
  angular=(R(zz)**rp*R(bb)**rm-R(zz)**rm*R(bb)**rp)/(R(aa)**rp*R(bb)**rm-R(aa)**rm*R(bb)**rp)/hh
  assert 0<physical.lower()<physical.upper()<1 and 0<angular.lower()<angular.upper()<1
  rows.append(dict(a=str(aa),laplace_parameter=str(lam),conditional_physical_transform=[str(physical.lower()),str(physical.upper())],conditional_inverse_radius_transform=[str(angular.lower()),str(angular.upper())],same_clock_rejected=not physical.overlaps(angular)))
out=dict(schema='Theory404StoppedCIRLaplaceInterfaces-v1',automatic_promotions=0,receiver='Actualb0,A3/2 CIR in z=2sqrtX,0<a<z<B, conditioned on lowerexit',
 physical='E[e^-lambda tau | lowerexit]=(B-a)/(B-z) sinh(sqrtlambda(B-z))/sinh(sqrtlambda(B-a)). Atlambda0 use removablevalue1.',
 angular='E[e^-q integral(dt/X)|lowerexit]=h_q(z)/h_0(z), h_q=(z^r+ B^r- - z^r- B^r+)/(a^r+ B^r- - a^r- B^r+), r±=(-1±sqrt(1+16q))/2.',checks=rows,
 endpoint='For everyfixedq>0, theangulartransform tends0 as a→0, so the conditioned inverse-radiusclock diverges inprobability. Thephysicaltransform has apositivefinite limit. This strengthens the oldmean distinction without asserting an original initialization coupling.',
 guards=['Marginal transforms do not give their joint independence; bothfunctionals depend onthe samepath.','Original force, eventrecorder and initialization maps remain required.'],native_ports=0)
(D/'cir-laplace-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual conditioned CIR transforms and six changed clock controls')
