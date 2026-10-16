"""Bounded actual smooth-octic period checker; no writes, no atlas promotion."""
from sage.all import *
import json,sys,re
R=RealBallField(192);C=ComplexBallField(192);I=C.gen(0)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','rho','k','cells','orientation'}or z['schema']!='Theory424OcticPeriodRequest-v1'or z['receiver']!='actual-octic-positive-rho-tail-cycle':raise ValueError('exactschema andactualpositive-rhoreceiverrequired')
 if type(z['rho'])is not str or len(z['rho'])>40 or re.fullmatch(r'(0|[1-9][0-9]*)(/[1-9][0-9]*)?',z['rho'])is None:raise ValueError('canonicalrationalrho required')
 rho=QQ(z['rho']);k,N,o=z['k'],z['cells'],z['orientation']
 if str(rho)!=z['rho']or not 0<rho<=QQ(1)/2:raise ValueError('smoothfiber rho in(0,1/2] required')
 if type(k)is not int or k not in [0,1,2]or type(N)is not int or N not in [8,16,32]or type(o)is not int or o not in [-1,1]:raise ValueError('boundedk,cells,orientationrequired')
 def f(u,analytic=False):
  x=1-(1-u)**2;s=sum(x**j for j in range(8))
  if analytic and not s.real()>0:return C(NaN)
  return 2*x**k/(s.log(analytic=analytic)/2).exp()
 means=[C.integral(lambda u,analytic:f(u,analytic),C(QQ(j)/N),C(QQ(j+1)/N),rel_tol=R(2)**-120,abs_tol=R(2)**-120)*N for j in range(N)]
 if any(x.is_NaN()for x in means):raise ValueError('analytic branch integration refused')
 avg=sum(means)/N;phase=2*o*((I*R.pi()*QQ(3*(k+1))/8).exp()-(I*R.pi()*QQ(k+1)/8).exp());period=phase*avg
 energy=sum(((means[2*j]-means[2*j+1])/2).real()**2 for j in range(N//2))/(N//2);s=2*(1+R(rho)**8).sqrt();guard=s/2-R(rho)**4
 if not guard.lower()>0 or not energy.lower()>0:raise ValueError('branch or strictdetailbound unresolved')
 def box(z):return [[str(QQ(z.real().lower())),str(QQ(z.real().upper()))],[str(QQ(z.imag().lower())),str(QQ(z.imag().upper()))]]
 return dict(schema='Theory424OcticPeriodOutput-v1',status='PASS',request=z,scaled_form=f'rho^{3-k} x³ dx/z^{7-k}',period_box=box(period),period_display=str(period),unscaled_period_box=box(period/R(rho)**(3-k)),detail_energy_box=[str(QQ(energy.lower())),str(QQ(energy.upper()))],branch_lower=str(QQ(guard.lower())),full_x_and_H_cycle_closed=True,geometric_character='elliptic-invariant'if k==1 else'Prym-anti-invariant',equal_cost='N actualcellintegralsinbothviews; retainingfinestdetail improvesintegrandL2,butnotconstantperiodintegral',original24_marking=False,native_composable=False,automatic_promotions=0)
def load(p):
 def pairs(ps):
  d={}
  for k,v in ps:
   if k in d:raise ValueError('duplicatekey')
   d[k]=v
  return d
 return json.load(open(p),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfiniteJSON')))
if __name__=='__main__':
 try:print(json.dumps(evaluate(load(sys.argv[1])),indent=2))
 except(ValueError,TypeError,KeyError,IndexError)as e:print(json.dumps(dict(status='REFUSE',reason=str(e),mathematical_obstruction=False)));sys.exit(2)
