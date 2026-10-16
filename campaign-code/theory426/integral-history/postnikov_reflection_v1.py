"""Actual semilinear reflection of retained cubical X and first obstruction."""
from pathlib import Path
from collections import defaultdict
import sys,json
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
Z=(0,0,0,0)
def clean(d):return {k:v for k,v in d.items()if v}
def dc(k,a):
 v,I=C.decode_cell(k,a,C.COMPLETED);o=defaultdict(int)
 for j,t in enumerate(I):
  J=I[:j]+I[j+1:];w=tuple((v[i]+int(i==t))%3 for i in range(4));e=tuple(int(i==t and v[t]==2)for i in range(4));o[(C.cell_address(w,J,C.COMPLETED),e)]+=(-1)**j;o[(C.cell_address(v,J,C.COMPLETED),Z)]-=(-1)**j
 return clean(o)
def differential(k,x):
 o=defaultdict(int)
 for (a,e),n in x.items():
  for(b,f),m in dc(k,a).items():o[b,tuple(e[i]+f[i]for i in range(4))]+=n*m
 return clean(o)
def refl(k,x):
 o=defaultdict(int)
 for(a,e),n in x.items():
  v,I=C.decode_cell(k,a,C.COMPLETED);raw=-v[0]-int(0 in I);w=(raw%3,)+v[1:];f=(-e[0]+raw//3,)+e[1:];o[C.cell_address(w,I,C.COMPLETED),f]+=n*(-1 if 0 in I else 1)
 return clean(o)
checks=0
for k in range(5):
 for a in range(C.CELL_COUNTS[k]):
  x={(a,Z):1};assert refl(k,refl(k,x))==x
  if k:assert differential(k,refl(k,x))==refl(k-1,differential(k,x));checks+=1
q={(a,Z):1 for a in range(81)};rq=refl(4,q);assert rq=={(a,(-1,0,0,0)):-1 for a in range(81)}
# Hostile: retaining the old deck-linear convention fails one literal wrap edge.
a=C.cell_address((2,0,0,0),(0,),C.COMPLETED);wrong={}
for(b,e),n in refl(1,{(a,Z):1}).items():wrong[b,Z]=n
assert differential(1,wrong)!=refl(0,dc(1,a))
out=dict(schema='Theory426ActualLaurentReflectionAndPostnikov-v1',status='PASS',receiver='Original retained3-skeletonX of the three-subdividedT4; fullC4 used only for resolution comparison',chain_squares=checks,involution_cells=sum(C.CELL_COUNTS),semilinearity='t0 maps to t0^-1; otherdeckgeneratorsfixed',comparison_cocycle_image=[[[a,list(e)],n]for(a,e),n in sorted(rq.items())],coinvariant_k_image=[-1]*81,first_k_convention='Obstruction of lifting the identityBG throughP3X on an oriented4-cell, identified by equivariantHurewiczwithkerd3 and then the injectived4basis. This matches the374Yoneda convention.',hostile_discarded_Laurent_wrap_rejected=True,original_receiver_maps='This reflection is an actual mapofX and gives its semilinearnaturalitytest. It doesnotidentifyX withV, signed22, C49 ororiginalarithmeticN.',automatic_promotions=0)
(D/'postnikov-reflection-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',checks,'chain squares and',sum(C.CELL_COUNTS),'involutions')
