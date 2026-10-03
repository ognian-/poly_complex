"""Exact finite tracker/nuisance fixtures; no stochastic theorem certified."""
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path

eta,alpha=F(1,10),F(3,10)
alphabet=[F(-2,5),F(1,5),F(4,5)]
words=list(itertools.product(alphabet,repeat=5))
gap_checks=0
hits=0
for delta in [F(0),F(1,10),F(3,20),F(3,10),F(53,100)]:
 for word in words:
  u,v=F(0),delta
  congruence=delta/eta
  entered=abs(v-u)<eta
  for score in word:
   old=v-u
   eu,ev=int(score>u),int(score>v)
   u+=eta*(eu-alpha)
   v+=eta*(ev-alpha)
   gap=v-u
   assert ((gap/eta-congruence).denominator==1)
   if old>=eta:
    assert gap in [old,old-eta]
   if entered:
    assert abs(gap)<eta
   if abs(gap)<eta:
    entered=True
   if delta/eta==(delta/eta).numerator and entered:
    assert gap==0
   gap_checks+=1
  hits+=entered

paired=0
for delta in [F(1,5),F(1,4),F(53,100)]:
 for word in words:
  q=qf=F(0)
  mass=F(0)
  for score in word:
   e=int(score>q)
   ef=int(score+delta>qf)
   q+=eta*(e-alpha)
   qf+=eta*(ef-alpha)
   mass+=ef-e
   assert mass==(qf-q)/eta
   if abs(qf-q-delta)<eta:
    assert abs(mass-delta/eta)<1
    if (delta/eta).denominator==1:
     assert mass==delta/eta
   paired+=1

# Exact stationary period-two receiver. Its even-window rate variance is0.
# q alternates0,1; eta2,alpha1/2,e alternates1,0.
variances={}
for length in range(1,7):
 rates=[sum((1 if (phase+j)%2==0 else 0) for j in range(length))/F(length)
        for phase in range(2)]
 mean=sum(rates)/2
 var=sum((x-mean)**2 for x in rates)/2
 statevar=F(1,4)
 assert var<=4*statevar/(4*length*length)
 if length%2==0:
  assert var==0
 variances[str(length)]=str(var)

v=F(1,3)
decompositions=0
for incs in itertools.product([-2*v,-v,F(0),v,2*v],repeat=3):
 theta=[F(0)]
 for inc in incs:
  theta.append(theta[-1]+inc)
 plus=[t/2 for t in theta]
 minus=[-t/2 for t in theta]
 assert plus[0]==minus[0]==0
 assert all(abs(plus[j+1]-plus[j])<=v for j in range(3))
 assert all(abs(minus[j+1]-minus[j])<=v for j in range(3))
 assert [plus[j]-minus[j] for j in range(4)]==theta
 decompositions+=1

alpha_cap,tv=F(1,5),F(9,10)
assert alpha_cap+tv>1 and min(F(1),alpha_cap+tv)==1
assert alpha+F(7,100)/eta==1
receipt={
 "schema":"SeptemberFiniteGuardControls-v1","phase":"PhaseGC",
 "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "common_noise_update_checks":gap_checks,"finite_entered_strip_words":hits,
 "paired_world_telescope_checks":paired,
 "stationary_period_two_variances":variances,
 "anchored_speed_decompositions":decompositions,
 "power_cap_hostile_passed":True,"ramp_cap_arithmetic_passed":True,
 "automatic_promotions":0,"native_checker_calls":0,
 "scope":"Finite rational recursions, stationary periodic countercontrol, signed nuisance decompositions and cap arithmetic only. No iid hitting, recurrence, nonlinear AR accuracy, detector power or sequential certification proved."
}
print(json.dumps(receipt,indent=2))
