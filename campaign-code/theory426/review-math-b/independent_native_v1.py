from pathlib import Path
from collections import defaultdict
from fractions import Fraction as Q
import json,sys,math
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
H=D.parent/'integral-history';axes=list(C.AXIS_SETS[3]);cycles=[C.boundary(4,{a:1},C.COMPLETED)for a in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in axes]
rows=[]
for row in json.loads((H/'mixed-selector-output-v1.json').read_text())['changed_profiles']:
 atom=dict(row['atom']);m=row['profile'];orbit=set()
 for h in C.VERTICES:
  image={}
  for a,n in atom.items():
   v,I=C.decode_cell(3,a,C.COMPLETED);vv=tuple((v[i]+h[i])%3 for i in range(4));image[C.cell_address(vv,I,C.COMPLETED)]=n
  orbit.add(tuple(sorted(image.items())))
 for point in orbit:
  p=dict(point);assert [sum(n*p.get(a,0)for a,n in z.items())for z in cycles]==[0]*81+m
 g=math.gcd(27,*m);assert len(orbit)==27//g
 for a in range(324):assert sum(dict(p).get(a,0)for p in orbit)*27==len(orbit)*m[axes.index(C.decode_cell(3,a,C.COMPLETED)[1])]
 rows.append(dict(profile=m,actual_orbit_size=len(orbit),all85_periods_each_orbit_checked=True,mean_exact=True))
# Independent semilinear reflection in the second axis is a changed naturality
# input for the same cubical formulas; it is not another atlas theorem.
zero=(0,0,0,0);ax=1
def d(k,a):
 v,I=C.decode_cell(k,a,C.COMPLETED);out=defaultdict(int)
 for j,t in enumerate(I):
  J=I[:j]+I[j+1:];w=tuple((v[i]+int(i==t))%3 for i in range(4));e=tuple(int(i==t and v[t]==2)for i in range(4));out[C.cell_address(w,J,C.COMPLETED),e]+=(-1)**j;out[C.cell_address(v,J,C.COMPLETED),zero]-=(-1)**j
 return {k:v for k,v in out.items()if v}
def diff(k,x):
 out=defaultdict(int)
 for(a,e),v in x.items():
  for(b,f),w in d(k,a).items():out[b,tuple(e[i]+f[i]for i in range(4))]+=v*w
 return {k:v for k,v in out.items()if v}
def reflection(k,x):
 out=defaultdict(int)
 for(a,e),v in x.items():
  w,I=C.decode_cell(k,a,C.COMPLETED);z=-w[ax]-int(ax in I);ww=list(w);ww[ax]=z%3;ee=list(e);ee[ax]=-ee[ax]+z//3;out[C.cell_address(tuple(ww),I,C.COMPLETED),tuple(ee)]+=v*(-1 if ax in I else 1)
 return {k:v for k,v in out.items()if v}
count=0
for k in range(1,5):
 for a in range(C.CELL_COUNTS[k]):
  x={(a,zero):1};assert diff(k,reflection(k,x))==reflection(k-1,diff(k,x));assert reflection(k,reflection(k,x))==x;count+=1
q={(a,zero):1 for a in range(81)};e=tuple(-int(i==ax)for i in range(4));assert reflection(4,q)=={(a,e):-1 for a in range(81)}
(D/'independent-native-output-v1.json').write_text(json.dumps(dict(status='PASS',compact_profiles=rows,changed_axis_reflection=1,chain_squares=count,all_minus_one_coinvariant=True,automatic_promotions=0),indent=2)+'\n')
