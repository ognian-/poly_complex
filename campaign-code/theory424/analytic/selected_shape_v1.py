from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent;R=RealBallField(240)
def evaluate(alpha,shape):
 alpha=QQ(alpha)
 if not QQ(1)/8<=alpha<=4 or type(shape)is not int or not 1<=shape<=6:raise ValueError('positive boundedrationalalpha andintegershape1..6 required')
 P=PowerSeriesRing(QQ,'z',default_prec=shape+9);z=P.gen();b=QQ(3)/4
 F=sum(alpha*(-1)**n*factorial(2*n)/(n*b**n)*z**n for n in range(1,shape+9));A=F.exp();B=(1+z)**(-alpha)*F(z/(1+z)).exp();T=B;part=B
 for j in range(1,shape):T=z*(alpha*T+z*T.derivative());part+=T/factorial(j)
 diff=A-part;lead=prod(alpha+j for j in range(shape))/factorial(shape)
 assert all(diff[j]==0 for j in range(shape)) and diff[shape]==lead
 H=diff.shift(-shape)/lead;log=-H.log();mom=[alpha+shape]+[(-1)**(n+1)*n*log[n]for n in range(1,5)]
 t2=mom[2]*mom[0]/mom[1]**2;t3=mom[3]*mom[0]**2/mom[1]**3
 def rat2(k):return R(5*k).gamma()*R(k).gamma()/R(3*k).gamma()**2
 def rat3(k):return R(7*k).gamma()*R(k).gamma()**2/R(3*k).gamma()**3
 if t2<=QQ(9)/5:return dict(alpha=str(alpha),shape=shape,moments=list(map(str,mom)),obstruction='R2target<=9/5',target2=str(t2))
 lo=QQ(1)/4096;hi=QQ(1)
 while rat2(hi).upper()<t2:hi*=2
 assert rat2(lo).upper()<t2 and rat2(hi).lower()>t2
 for _ in range(96):
  mid=(lo+hi)/2;v=rat2(mid)
  if v.upper()<t2:lo=mid
  elif v.lower()>t2:hi=mid
  else:raise ValueError('refine precision')
 k=R((lo+hi)/2,(hi-lo)/2);gap=rat3(k)-R(t3);assert not gap.contains_zero()
 return dict(alpha=str(alpha),shape=shape,moments=list(map(str,mom)),forced_alpha_prime=str(alpha+shape),forced_k_interval=[str(lo),str(hi)],forced_r='2k',third_ratio_gap=str(gap),global_positive_four_parameter_nonrepresentation=True)
if __name__=='__main__':
 if len(sys.argv)>1:
  z=json.load(open(sys.argv[1]));assert set(z)=={'schema','alpha','shape'}and z['schema']=='Theory424SelectedShapeRequest-v1';print(json.dumps(evaluate(z['alpha'],z['shape']),indent=2))
 else:
  rows=[evaluate(a,m)for a in [1,QQ(3)/2,2]for m in [2,3]];host=[]
  for a,m in [(0,2),(1,QQ(3)/2),(1,7)]:
   try:evaluate(a,m)
   except ValueError as e:host.append(str(e))
  assert len(host)==3
  out=dict(schema='Theory424SelectedIntegerShape-v1',status='PASS-EXACT-OPERATOR-AND-CERTIFIED-SEPARATORS',rows=rows,operator='N_m(s)=L(s)-sum_(j=0)^(m-1)(-1)^j L^(j)(s+1)/j!;selectedLaplace=N_m(s)/N_m(0)',source='DLMF8.8.5 integerGammaCDFrecurrence; receiverlocalpositiveexpectationjustifiesderivativesfors+1>0.',proof='Large-s powerforcesalphaprime=alpha+m. Theactualnonzerosqrt(s)cuspforcesrprime=2kprime. StrictincreasingGammaR2setsunique kprime; certifiednonzeroR3gaps rejectit. Prior423monotonicityproofisaninput.',hostiles=host,remaining='Arbitrarynonintegerselectionshape andglobal81observerimage/injectivity,densityscore/Fisher/RKHS and fullFoxHoperatorremain. Sixspecifiedlawobstructionsarenotuniversalnonrepresentation.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
  (D/'selected-shape-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS selectednewshapes',[(r['alpha'],r['shape'],r.get('third_ratio_gap',r.get('obstruction')))for r in rows])
