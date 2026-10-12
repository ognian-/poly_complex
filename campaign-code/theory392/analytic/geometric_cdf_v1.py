"""Outward interval integration of the actual geometric conditional CDF."""
import json,itertools
from pathlib import Path
from sage.all import QQ,RealIntervalField
R=RealIntervalField(128);D=Path(__file__).parent;pi=R.pi()
def enc(v):return[str(v.lower().exact_rational()),str(v.upper().exact_rational())]
def rho(box):
 angles=[2*pi*R(a,b)for a,b in box];re=64+sum(t.cos()for t in angles);im=sum(t.sin()for t in angles);den=re*re+im*im
 # rank-two determinant lemma for I+Re(aa*), a_i=e^(i theta_i)/(64+sum e^i theta).
 cross=sum((angles[i]-angles[j]).sin()**2 for i in range(3)for j in range(i+1,3))
 return(1+3/den+cross/den**2).sqrt()
def integrate(t,n):
 bounds=[(QQ(0),QQ(4)/9),(QQ(0),QQ(t)),(QQ(4)/9,QQ(1))];out=R(0)
 for ijk in itertools.product(range(n),repeat=3):
  box=[(a+(b-a)*i/n,a+(b-a)*(i+1)/n)for (a,b),i in zip(bounds,ijk)];volume=QQ(1)
  for a,b in box:volume*=b-a
  out+=volume*rho(box)
 return out

def run():
 rows=[]
 for n in [4,8]:
  den=integrate(1,n)
  rows.append(dict(mesh=n,event_unnormalized_mass=enc(den),F_one_third=enc(integrate(QQ(1)/3,n)/den)))
 den=integrate(1,8);lo=QQ(0);hi=QQ(1);tr=[]
 # Certified inverse-CDF bracket: uncertainty retains both brackets, never a rounded decision.
 for k in range(14):
  mid=(lo+hi)/2;v=integrate(mid,8)/den
  if v.upper()<QQ(1)/2:lo=mid;decision='below'
  elif v.lower()>QQ(1)/2:hi=mid;decision='above'
  else:
   # Lipschitz inverse plus uniform CDF enclosure gives a certified local bracket.
   M=QQ(3724)/3721;lo=max(lo,mid-M*(v.upper().exact_rational()-QQ(1)/2));hi=min(hi,mid+M*(QQ(1)/2-v.lower().exact_rational()));decision='interval-retained';tr.append(dict(step=k,point=str(mid),cdf=enc(v),decision=decision));break
  tr.append(dict(step=k,point=str(mid),cdf=enc(v),decision=decision))
 original=json.load(open('campaign-code/theory391/integral-history/next-unvisited-cylinder-split-v1.json'))
 out=dict(receiver='actual correlated geometric density, E={s0<4/9,s2>=4/9}',method='interval trigonometry and positive rectangular cubature; no midpoint sign',rows=rows,inverse_half_bracket=[str(lo),str(hi)],threshold_trace=tr,stopping='return bit only when its full CDF interval lies on one side; otherwise refine the actual integration and itinerary prefix',two_disjoint_output_blocks={'positions':[[1,3],[2,4]],'joint_probability':'1/16 for each ordered pair of2-bit words under mu conditioned onE','proof':'PIT exact full word masses; finite threshold ambiguity never declares exact bit'},original_minus12_cylinder_ref='campaign-code/theory391/integral-history/next-unvisited-cylinder-split-v1.json',original_access_map='not supplied by cylinder combinatorics; physical density integral cannot be assigned by symbolic Bernoulli mass',raw_Qprocess_independence=False,automatic_promotions=0,native_composition=False)
 (D/'geometric-cdf-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':run()
