from itertools import product
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time()
def matchings(xs):
 if not xs:yield [];return
 a=xs[0]
 for j in range(1,len(xs)):
  for rest in matchings(xs[1:j]+xs[j+1:]):yield [(a,xs[j])]+rest
matches=list(matchings(list(range(6))));plane=set();counts=[]
for pairs in matches:
 chars=set()
 for aa in product(range(1,8),repeat=3):
  c=[0]*6
  for (i,j),a in zip(pairs,aa):c[i]=a;c[j]=8-a
  chars.add(tuple(c))
 assert len(chars)==343;plane |= chars;counts.append(dict(pairing=pairs,primitive_character_count=len(chars)))
hodge={a for a in product(range(1,8),repeat=6)if all(sum((u*x)%8 for x in a)==24 for u in [1,3,5,7])};assert plane<=hodge;missing=hodge-plane
# Exact Q(zeta8)-split rational Hodge and plane-subspace dimensions, not an integral lattice result.
orbits=[];todo=set(missing)
while todo:
 a=min(todo);orb=sorted({tuple((u*x)%8 for x in a)for u in [1,3,5,7]});orbits.append(orb);todo-=set(orb)
out=dict(schema='Theory432All15PairingFermatHodgeCharacterCensus-v1',status='PASS',receiver='Central smooth Fermat octic fourfold after diagonal scaling; split primitivecharacter coordinates',pairings=counts,plane_primitive_character_union_dimension=len(plane),plane_with_ambient_rational_rank=len(plane)+1,rational_Hodge22_primitive_character_dimension=len(hodge),Hodge22_with_ambient_dimension=len(hodge)+1,nonplane_Hodge_character_count=len(missing),nonplane_Galois_orbits=orbits,proof='Every fixed pairing supplies every343 opposite-pair characters by finite Fourier inversion of its512planes; distinct character eigenspaces are1dimensional. The rational Hodge condition is age(ua)=3 for all u in Gal(Q(zeta8)/Q)={1,3,5,7}. Union counts therefore give exact rational dimensions. No integral all-pairing saturation assertion.',remaining='Individual actual S± coefficients/nonvanishing and integral comparison of all15pairings; rational census does not construct the missingnonplane classes or prove their chosen surface coefficients.',automatic_promotions=0,seconds=time.time()-start);(D/'all-pairing-hodge-census-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(plane),len(hodge),len(missing),len(orbits))
