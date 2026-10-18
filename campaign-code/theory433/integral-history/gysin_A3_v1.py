"""Full integral arity-three extension using the checked closed-basis obstruction."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];O=R/'campaign-code/theory432/integral-history';src=(O/'gysin_integral_v1.py').read_text();ns={'__file__':str(O/'gysin_integral_v1.py')};exec(src[:src.index('checks=[]')],ns)
base,ms,ff,K,cup,dt,ht,pt,ds,ps,hs,zs=[ns[k]for k in['base','ms','ff','K','cup','dt','ht','pt','ds','ps','hs','zs']]
checked=json.load(open(D/'gysin-coherence-output-v1.json'));assert checked['A3']['all_positive_closed_basis_triples_checked']==352 and not checked['A3']['obstructions']
def assoc(p,a,q,b,r,c):
 return K(p+q,ms(p,a,q,b),r,c)-K(p,a,q+r,ms(q,b,r,c))+cup(p+q-1,K(p,a,q,b),r,ff(r,c))-(-1)**p*cup(p,ff(p,a),q+r-1,K(q,b,r,c))
def F3(p,a,q,b,r,c):
 term=assoc(p-1,hs(p,a),q,b,r,c)+(-1)**p*assoc(p,ps(p,a),q-1,hs(q,b),r,c)+(-1)**(p+q)*assoc(p,ps(p,a),q,ps(q,b),r-1,hs(r,c))
 return ht(p+q+r-1,assoc(p,a,q,b,r,c))-pt(p+q+r-2,term)
rows=[]
for seed,degs in[(7,(1,1,1)),(11,(1,1,2)),(13,(1,2,1)),(17,(2,1,1)),(19,(1,2,2)),(23,(2,2,1)),(29,(0,1,2))]:
 xs=[]
 for k in degs:
  a=zs(k)
  if k==0:a=base(0,('t',0))
  elif k==1:a=base(1,('u',seed%81))+2*base(1,('t',1))+3*base(1,('t',2))
  elif k==2:a=base(2,('e',seed%81))+2*base(2,('t',3))-base(2,('t',5))
  xs.append(a)
 p,q,r=degs;a,b,c=xs;R0=assoc(p,a,q,b,r,c);v=F3(p,a,q,b,r,c)
 lhs=dt(p+q+r-2,v)-F3(p+1,ds(p,a),q,b,r,c)-(-1)**p*F3(p,a,q+1,ds(q,b),r,c)-(-1)**(p+q)*F3(p,a,q,b,r+1,ds(r,c))
 assert lhs==R0 and v.denominator()==1,(seed,degs)
 rows.append(dict(seed=seed,degrees=degs,nonclosed_source_inputs=any(ds(k,x)for k,x in zip(degs,xs)),associator_nonzero=bool(R0),F3_nonzero=bool(v),integral_full_Hom_identity=True))
 print('A3full',seed,degs,bool(R0),bool(v),flush=True)
out=dict(schema='Theory433FullIntegralGysinA3-v1',status='PASS',actual_receiver='The separate integral seam/top-dual Gysin-to-original cochain comparison F with its existing integral A2 correction K.',formula='R=K(mu tensorid)-K(id tensormu)+mu(K tensorF)-mu(F tensorK), with Koszul signs. H3=hs tensorid tensorid+ps tensorhs tensorid+ps tensorps tensorhs. F3=ht R-pt R H3.',universal_proof='Hom differential of R is zero by the A2 identity and associativity. dH3+H3d=id-ps^tensor3. Therefore deltaHom(htR-ptRH3)=R-ptR ps^tensor3. The last term vanishes: strict units givezero, degrees>=5 are outside the target, and all352 positive closed cohomology basis triples of totaldegree3or4 have explicit zero projection. All contractions and operations are integral, so F3 is integral on every integral source input. This is a full arity3 extension, not a sample extrapolation.',basis_obstruction_input='gysin-coherence-output-v1.json /A3',changed_nonclosed_checks=rows,remaining='Full A-infinity beyondarity3 and filtered/logarithmic/geometric E-infinity comparison remain; this map changes the fixed Hodge section, whose index81 obstruction persists.',automatic_promotions=0)
(D/'gysin-A3-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS full integral GysinA3',len(rows),flush=True)
