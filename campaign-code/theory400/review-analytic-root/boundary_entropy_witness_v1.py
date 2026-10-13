"""Exact RN action defect and entropy under the actual new boundary heat."""
from sage.all import QQ,AA,RealIntervalField
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;R=RealIntervalField(220)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
prob=[QQ(1)/4,QQ(3)/4];rn=[QQ(3),QQ(1)/3]
assert sum(p*r for p,r in zip(prob,rn))==1
mean=sum(AA(p)*AA(r).sqrt() for p,r in zip(prob,rn));variance=1-mean**2
assert variance==QQ(1)/4
rows=[]
for b in [5,9,16]:
 for q in [QQ(1),QQ(1)/2,QQ(1)/3,QQ(1)/16]:
  density=[1+q*(r-1) for r in rn]
  entropy=sum(R(p*r)*R(r).log() for p,r in zip(prob,density))
  production=R(b*q)/2*(R(density[0])/density[1]).log()
  assert entropy.lower()>0 and production.lower()>0
  rows.append({'base':b,'q_exp_minus_bt':str(q),'density':list(map(str,density)),'entropy':enc(entropy),'negative_time_derivative':enc(production),'commutator_on_one_squared':str(b*b*variance)})
inputs=[]
for p in [D.parent/'root/boundary-heat-output-v1.json',D.parent.parent/'theory399/af-source/constructions-and-bounds-v1.md']:
 raw=p.read_bytes();inputs.append({'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
out={'schema':'Theory400BoundaryRNEntropyClockWitness-v1','id':'t400-boundary-rn-entropy-clock-witness','receiver':'uniform F2 nonbacktracking boundary; L_X=sum b^n D_n with b>1','inputs':inputs,'consumer_ordinals':[62,71,74,70],'rows':rows,'exact_identities':{'sqrt_RN_mean':'sqrt(3)/2','sqrt_RN_variance':'1/4','commutator_norm_squared':'||[L_X,U_s]1||^2=b^2/4','initial_RN_entropy':'D(r_s nu || nu)=log(3)/2','heat_density':'r_t=1+exp(-bt)(r_s-1)','entropy_derivative':'Dprime(t)=-(b*q/2)log((1+2q)/(1-2q/3)), q=exp(-bt)','late_entropy':'D(t)=(2/3)exp(-2bt)+O(exp(-3bt))'},'hostile':'Every positive scalar clock c multiplies the commutator norm squared by c^2; no c>0 restores F2 commutation. Dropping the RN density would replace U_s1 by 1 and erase this genuine defect.','scope':'Exact actual level-one boundary calculation; the positive AF kernel tensor preserves the witness. This does not exclude other changed generators or enlarged kernel representations.','remaining':'Determine which source/native comparisons can retain this RN state defect, or supply a declared different boundary action/state/kernel; original physical time remains missing.','authority':'independently reconstructed exact algebra plus outward entropy intervals and written all-time derivation; no Lean proof','native_ports':0,'automatic_promotions':0}
(D/'boundary-entropy-witness-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS 12 positive entropy/production cases; exact b^2/4 action defect')
