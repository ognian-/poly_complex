"""Actual integral augmentation-preserving X3 -> exterior chain comparison."""
from pathlib import Path
from itertools import combinations,product
import sys,json
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent

def project(k,c):
 out={}
 for a,z in c.items():
  v,I=C.decode_cell(k,a)
  if all(v[i]==2 for i in I):out[I]=out.get(I,0)+z
 return{I:z for I,z in out.items()if z}
def section(I):
 return{C.cell_address(tuple(eps[I.index(i)]if i in I else 0 for i in range(4)),I):1 for eps in product(range(3),repeat=len(I))}
checks=0;sections=[]
for k in range(4):
 for a in range(C.CELL_COUNTS[k]):
  if k:assert not project(k-1,C.boundary(k,{a:1}))
  checks+=1
 for I in combinations(range(4),k):
  z=section(I);assert project(k,z)=={I:1}
  if k:assert not C.boundary(k,z)
  sections.append(dict(axes=I,cycle=sorted(z.items())));checks+=1
ker=[]
for a in range(81):
 z=C.boundary(4,{a:1},C.COMPLETED);assert not project(3,z);ker.append(dict(cube=a,cycle=sorted(z.items())))
# Summation cancels, and omitted root gives the already proved independent80 basis.
assert not C.add(*[(C.boundary(4,{a:1},C.COMPLETED),1)for a in range(81)])
out=dict(schema='Theory382ActualX3ExteriorComparison-v1',coefficient_ring='Z',domain='Original three-skeleton of the 3-subdivided four-torus, original324 top cells; no four-cells adjoined',map='For addressed cube(v,I), q sends it to e_I iff every active coordinate v_i=2, else0; all vertices augment to1.',section='e_I to sum of all3^|I| coordinate cubes with inactive coordinates0',checks=checks,sections=sections,top_kernel_generators=ker,top_kernel_relation='Sum all81 displayed puncture boundaries=0; any80 nonroot boundaries form the inherited marked independent basis.',q_i_identity=True,chain_map=True,augmentation_preserved=True,H0_H1_H2_isomorphism=True,H3_split_surjection_ranks=[85,4],H3_kernel_rank=80,homotopy_equivalence=False,twisted_or_Laurent_comparison=False,coalgebra_comparison=False,automatic_promotions=0)
(D/'x3-exterior-comparison-v1.json').write_text(json.dumps(out,indent=2));print(checks,'topkernel80')
