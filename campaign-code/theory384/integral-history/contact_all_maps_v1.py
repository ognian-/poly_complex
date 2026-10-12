"""Exact Heisenberg commutator/centralizer controls for all-homomorphism proof."""
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent
def mul(x,y):a,b,c=x;u,v,w=y;return a+u,b+v,c+w+a*v
def inv(x):a,b,c=x;return-a,-b,-c+a*b
def comm(x,y):return mul(mul(mul(x,y),inv(x)),inv(y))
V=list(product(range(-2,3),repeat=3));count=0
for x in V:
 for y in V:
  assert comm(x,y)==(0,0,x[0]*y[1]-x[1]*y[0]);count+=1
nonabelian=[(2,1,0),(1,2,3)];centralizer=[z for z in V if all(comm(z,x)==(0,0,0)for x in nonabelian)];assert all(z[:2]==(0,0)for z in centralizer)
abelian=[(2,4,1),(3,6,-1)];cent=[z for z in V if all(comm(z,x)==(0,0,0)for x in abelian)];assert all(comm(x,y)==(0,0,0)for x in cent for y in cent)
# Nontrivial free reduced word [[x,y],x] is killed by every map to a class2 group.
def red(w):
 s=[]
 for x in w:
  if s and s[-1]==-x:s.pop()
  else:s.append(x)
 return s
def cinv(w):return[-x for x in w[::-1]]
c=[1,2,-1,-2];w=red(c+[1]+cinv(c)+[-1]);assert w
(D/'contact-all-maps-v1.json').write_text(json.dumps(dict(schema='Theory384AllGraphTorusHeisenberg-v1',commutator_checks=count,nonabelian_control=nonabelian,centralizer=centralizer,abelian_control=abelian,abelian_centralizer=cent,universal_theorem='Every homomorphism F570 times Z3 -> H_Z kills H3 target orientation pullback.',cases={'free_image_nonabelian':'Two nonparallel horizontal vectors force the commuting torus image into centerZ; map factors through BF570 times BZ, dimension2.','free_image_noncentral_abelian':'All free and commuting torus images lie in same rational horizontal line preimage, a rank<=2 abelian group.','free_image_central':'Free image central plus abelian torus image is abelian ofrank<=2.'},faithful_obstruction_free_word=w,changed_carrier=dict(start='rose2 times circle with2commutator cells[x,z],[y,z]',extra_2cell='[x,y] z^-1',extra_3cell='nilmanifold identity among relators, giving closed orientation cell',target_chain_ranks=[1,3,3,1],d2_z=-1,H3_rank=1,original_X3_puncture_identification=False,missing='Marked cellular attachment and its map from originalX3; no existing80 puncture generators are silently used as this3cell.'),all_homomorphisms_proof_is_written=True,finite_controls_not_universal_proof=True,automatic_promotions=0),indent=2));print(count,'commutator controls')
