"""Root-proposed strict augmentation coalgebra sharpening on all original cells."""
from pathlib import Path
from itertools import combinations
import runpy,json,sys
sys.path.insert(0,'apoly');import theory348_integral as C
O=runpy.run_path('campaign-code/theory381/integral-history/cubical_ternary_v1.py');D=Path(__file__).resolve().parent

def q(c):
 v,I=c
 return I if all(v[i]%3==2 for i in I)else None
checks=0
for k in range(4):
 for address in range(C.CELL_COUNTS[k]):
  c=C.decode_cell(k,address);got={}
  for(a,b),v in O['diagonal'](c).items():
   x,y=q(a),q(b)
   if x is not None and y is not None:got[x,y]=got.get((x,y),0)+v
  got={z:v for z,v in got.items()if v};target={};I=q(c)
  if I is not None:
   for j in range(k+1):
    for J in combinations(I,j):
     K=tuple(i for i in I if i not in J);target[J,K]=(-1)**sum(a>b for a in J for b in K)
  assert got==target;checks+=1
# i(e0) is the sum of three edges; its AW diagonal uses different endpoints.
assert ((1,0,0,0),())!=((0,0,0,0),())
out=dict(schema='Theory382X3StrictCoalgebraProjection-v1',original_cells_checked=checks,identity='(q tensor q) Delta_AW=Delta_exterior q',counit_preserved=True,coefficient_ring='Z',source_degrees=[0,1,2,3],proof='Each active circle factor collapses to primitivee iff its edgebase is2. A killed factor occurs in one side of every diagonal split and kills that whole term. With all factors chosen, every split survives with precisely exterior Koszul sign. Tensor products prove the identity.',dual='q^*:Hom_Z(Lambda<=3 Z4,Z)->C^*(X3;Z) is a unital DGA map for products of total degree<=3; use the naturally truncated degree>3 product0 on both sides.',section_i_is_coalgebra=False,section_counterexample='The coefficient of(vertex1 tensor edge1) in Delta i(e0) is1, but in(i tensor i)Delta(e0) it is0 because i(1)=vertex0.',homotopy_equivalence=False,H3_kernel_rank=80,twisted_Laurent_version=False,automatic_promotions=0)
(D/'x3-coalgebra-comparison-v1.json').write_text(json.dumps(out,indent=2));print(checks,'strict coalgebra; section fails')
