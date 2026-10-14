"""All spin sectors on actual pulled-back Heisenberg finite-cover metrics."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(180)
def enc(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def trace(d,s1,s2,t,N=24,K=100,M=12):
 t=R(t);c=2*R.pi()/(d*d);v=R(0)
 for n in range(1,N+1):
  z=c*n;v+=2*n*(-t*(z+R(1)/4)**2).exp()
  for k in range(1,K+1):
   a=(z*z+2*z*k).sqrt()
   v+=2*n*((-t*(a-R(1)/4)**2).exp()+(-t*(a+R(1)/4)**2).exp())
 for p in range(-M,M+1):
  for q in range(-M,M+1):
   a=2*R.pi()/d*(R(QQ(p)+QQ(s1)/2)**2+R(QQ(q)+QQ(s2)/2)**2).sqrt()
   v+=(-t*(a-R(1)/4)**2).exp()+(-t*(a+R(1)/4)**2).exp()
 # (a+-1/4)^2 >= a²/2-1/16 controls every omitted branch.
 elltail=sum(4*n*(t/16-t*(c*n)**2/2-t*c*n*(K+1)).exp()/(1-(-t*c*n).exp())for n in range(1,N+1))
 q=(-t*c*c*(N+1)/2).exp()
 sn=q**(N+1)*(N+1-N*q)/(1-q)**2
 ntail=(2+4*(t/16).exp()/(1-(-t*c*(N+1)).exp()))*sn
 # For |p|>M and spin shifts0 or1/2, |p+s/2|>=|p|/2.
 aa=t*(2*R.pi()/d)**2/2;qq=(-aa*(M+1)/4).exp()
 one_tail=2*qq**(M+1)/(1-qq)
 full_one=2*M+1+one_tail
 torustail=4*(t/16).exp()*one_tail*full_one
 tail=elltail+ntail+torustail
 return R(v.lower(),(v+tail).upper()),tail
rows=[]
for d in [1,2,3]:
 for s1,s2 in [(0,0),(1,0),(0,1),(1,1)]:
  actual=(d*s1%2,d*s2%2);v,tail=trace(d,*actual,QQ(1))
  rows.append(dict(cover_d=d,degree=d**4,base_spin=[s1,s2],pulled_back_spin=list(actual),time='1',full_heat_trace=enc(v),normalized_by_cover_volume=enc(v/d**4),omitted_all_sector_tail_upper=str(tail.upper()),nonzero_charge_cutoff=24,oscillator_cutoff=100,torus_cutoff=12))
assert not R(*map(QQ,rows[0]['normalized_by_cover_volume'])).overlaps(R(*map(QQ,rows[4]['normalized_by_cover_volume'])))
out=dict(schema='Theory405FullSpinCoverHeat-v1',automatic_promotions=0,checks=rows,
 actual_receiver='Standard Heisenberg lattice Gamma, cover delta_d:Gamma\\H->Gamma\\H, domain metric delta_d^*g, pulled-back spin(s,t)->(ds,dt) mod2.',
 spectrum='On the domain fixed coordinate lattice, orthonormal frame X/d,Y/d,Z/d² still has bracket[X/d,Y/d]=Z/d². Connection shift remains-1/4. Charge n has z=2pi*n/d²; unpaired eigenvalue-|z|-1/4 and pairs-1/4+-sqrt(z²+2|z|k), k>=1, each multiplicity|n| per sign of charge. Zero charge has-1/4+-2pi/d sqrt((p+s/2)²+(q+t/2)²).',
 proof='Apply Ammann-Bar Theorem3.1 with r=1, metric parameters source d=1/cover_d and T=cover_d². This gives shift-(1/d²)*d²/4=-1/4, central frequency2pi*n/d² and horizontal frequency2pi/d. Both signs of charge give2n multiplicity. The interval sum includes all four spin structures and bounds every omitted charge, oscillator and torus mode by explicit geometric tails.',
 result='Full cover heat, not only an invariant pulled-back subspace, is now certified at time1. Even covers identify pulled-back spin characters; odd covers retain them. Heat normalized by volume d4 differs from the base at this finite time, so volume normalization is not isospectrality.',
 guards=['This uses the full pulled-back metric. The same unscaled metric has different horizontal and central clocks.','No nonnormal deck averaging, scalar/Dirac equality, original strip-force solution or E81/common-core identification follows.','Dirac-square heat is a Hilbert trace, not a normalized algebra trace or geometric period.'],source=dict(url='https://arxiv.org/html/math/9801091v1',anchor='Theorem3.1',version='v1'),native_ports=0)
(D/'spin-cover-heat-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 12 certified full-spin cover heat traces including all tail sectors')
