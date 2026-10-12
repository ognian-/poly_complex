"""Two-edge exact minimizer fibres and an actual cellular involution."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil,floor
import sys,json
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent
# Reflection r(v0,v1,v2,v3)=(1-v0,1-v1,v2,v3) mod3.
def reflection(k,c):
 out={}
 for a,z in c.items():
  v,I=C.decode_cell(k,a);w=list(v);sgn=1
  for j in(0,1):
   w[j]=(1-v[j]-int(j in I))%3
   if j in I:sgn=-sgn
  b=C.cell_address(tuple(w),I);out[b]=out.get(b,0)+sgn*z
 return{x:v for x,v in out.items()if v}
def enc(c):return[[a,str(z)]for a,z in sorted(c.items())if z]
def fibre(f,r):
 assert r<1
 choices=[(a,list(range(ceil(v-r),floor(v+r)+1)))for a,v in sorted(f.items())];variable=sum(len(x)>1 for _,x in choices);assert variable<=18
 df=C.delta(2,f);out=[]
 for vs in product(*(x for _,x in choices)):
  z={a:v for(a,_),v in zip(choices,vs)if v}
  if C.delta(2,z)==df:out.append(z)
 return out,variable
rows=[]
for inactive in[(0,0),(1,2)]:
 e0=C.cell_address((0,0,*inactive),(0,));e1=C.cell_address((0,1,*inactive),(0,));a,b=C.delta(1,{e0:1}),C.delta(1,{e1:1});assert reflection(2,a)==C.add((b,-1))
 z=C.add((a,1),(b,-1));f={x:Q(v,2)for x,v in z.items()};assert reflection(2,f)==f
 js,var=fibre(f,Q(1,2));assert js;assert all(reflection(2,j)in js for j in js)
 fixed=[j for j in js if reflection(2,j)==j];rows.append(dict(edges=[e0,e1],input=enc(f),radius='1/2',all_minimizers=[enc(j)for j in js],variable_coefficients=var,cellular_stabilizer_fixed_minimizers=[enc(j)for j in fixed],reflection='(v0,v1,v2,v3)->(1-v0,1-v1,v2,v3)mod3',exact_optimal_lower='At least one coefficient is half-integral; coordinate distance toZ is1/2. Bothdelta(edge0) and−delta(edge1) attain1/2.',actual_cellular_stabilizer=True))
 print('twoedge',e0,e1,len(js),'fixed',len(fixed),flush=True)
# Verify the geometric action commutes with every actual boundary in degrees1..3.
checks=0
for k in range(1,4):
 for a in range(C.CELL_COUNTS[k]):
  assert C.boundary(k,reflection(k,{a:1}))==reflection(k-1,C.boundary(k,{a:1}));checks+=1
out=dict(schema='Theory383ActualCellularMinimizer-v1',rows=rows,boundary_checks=checks,all_original486_coordinates_accounted_for=True,coefficient_ring='Z',full_arbitrary_minimizer_classification=False,automatic_promotions=0)
(D/'degree2-cellular-fibres-v1.json').write_text(json.dumps(out,indent=2))
