from sage.all import *
from itertools import product
import json
K=CyclotomicField(12);z=K.gen();checks=0;seams=0
for theta,sigma,rot in product(range(12),range(12),range(7)):
 q=z**sigma/10;e=z**(2*rot);d=z**theta/10;r=10*z**theta
 small=[K(1),-(1+q**3+d**3*(1-e)),-d**3*e,d**3,q**3]
 large=[K(1),-(1+q**3)*e,-(r**3+(1+q**3)*(1-e)),r**3,q**3]
 assert sum(small)==0 and sum(large)==0 and all(small)and all(large);checks+=2
 if rot in(0,6):
  assert small==[1,-(1+q**3),-d**3,d**3,q**3]
  assert large==[1,-(1+q**3),-r**3,r**3,q**3];seams+=2
out={'schema':'Theory360SurfaceRectangleExactSamples-v1','exact_cyclotomic_cube_samples':checks,'cube_seam_samples':seams,'sector_and_root_phase_seam_authority':'written analytic bracket bounds and retained zeta factors; cube equalities alone do not verify chosen root','whole_actual_maps':'surface-rectangle-proof.md','new_integral_directions':0,'index_after':729,'automatic_promotions':0}
open('campaign-code/theory360/period-hodge/surface-rectangle-exact-samples.json','w').write(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
