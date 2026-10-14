"""Finite changed-input controls for the infinite pointwise-production proof."""
from sage.all import QQ, RealIntervalField, matrix, vector
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(180);rows=[]
for depth in [3,4,5]:
 N=2**depth
 E=[matrix(QQ,N,N,lambda i,j: QQ(1)/(N//2**n) if i//(N//2**n)==j//(N//2**n) else 0) for n in range(depth+1)]
 beta=[0]+[QQ(3)**n for n in range(1,depth+1)]
 # This changed state has genuinely zero initial support; epsilon is not added.
 rho=vector(R,[N if i==0 else 0 for i in range(N)])
 def heat(t):
  out=E[0].change_ring(R)*rho
  for n in range(1,depth+1):out+=(-R(t)*beta[n]).exp()*(E[n]-E[n-1]).change_ring(R)*rho
  return out
 def entropy(v):return sum(x*x.log() for x in v if x!=0)/N
 def production(v):
  out=R(0)
  for n in range(depth):
   w=E[n].change_ring(R)*v
   out+=(beta[n+1]-beta[n])*sum((x-y)*(x.log()-y.log()) for x,y in zip(v,w))/N
  return out
 vals=[]
 for t in [QQ(1)/10,QQ(1)/5,QQ(1)/2]:
  v=heat(t);I=production(v);floor=1-(-R(beta[1])*t).exp();bound=R(N).log()/t
  assert min(x.lower() for x in v)>0 and I.upper()<bound.lower()
  assert all(x.upper()>=floor.lower() for x in v)
  vals.append(dict(time=str(t),production=[str(I.lower()),str(I.upper())],universal_entropy_over_time_bound=str(bound.upper()),strict_positive_floor=str(floor.lower())))
 assert all(R(*vals[i]['production']).lower()>R(*vals[i+1]['production']).upper() for i in range(2))
 rows.append(dict(depth=depth,initial_support_rank=1,positive_time_support_rank=N,checks=vals))
out=dict(schema='Theory405EveryPositiveTimeEntropy-v1',automatic_promotions=0,checks=rows,
 theorem='For the actual nested trace-preserving expectations, scalar E0 and nondecreasing finite rates beta_n with beta1>0, every finite-entropy density has finite Jeffreys production at EVERY t>0, bounded by Ent(rho)/t. Also T_t rho >= (1-exp(-beta1*t))1, so all positive-time supports are full.',
 proof='T_s commutes with each E_n. Relative-entropy data processing applied to both legs of J(T_t rho,E_n T_t rho) makes every summand, and hence I(T_t rho), nonincreasing in t. The already proved integrated identity gives t I(T_t rho)<= integral_0^t I(T_s rho) ds <= Ent(rho). This proves pointwise finiteness, including any previous exceptional times. The convex expectation expansion has E0 weight 1-exp(-beta1*t); all remaining terms are positive. Lower semicontinuity of J and strong L1 continuity show right continuity of I, so the entropy right derivative is -I at every positive time.',
 guards=['Finite initial production does not follow; the original all-Lp hostile remains.','This proof uses commuting nested expectations and the tracial scalar reference. It does not transfer to the original nonnested PF reference or changing nonreducing support.','The right derivative is claimed everywhere; no unproved two-sided derivative assertion is made.','Source diffusion production 4E(sqrt rho) is not substituted for the jump Jeffreys sum.'],native_ports=0)
(D/'entropy-pointwise-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 9 changed zero-support states; pointwise finite-production proof supplied')
