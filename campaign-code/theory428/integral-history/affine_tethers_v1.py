from pathlib import Path
from fractions import Fraction as Q
import json,itertools,math
D=Path(__file__).resolve().parent;p=json.load(open(D/'affine-q8-full-output-v1.json'));zero=[Q(0)]*4;middle=list(map(Q,['1/10','1/11','1/13','1/17']))
def puncture(x):return all((6*v).denominator==1 and int(6*v)%2==1 for v in x)
def intersects(a,b):
 axis=next((i for i in range(4)if a[i]!=b[i]),None)
 if axis is None:return [Q(0)]if puncture(a)else[]
 lo,hi=sorted([6*a[axis],6*b[axis]]);ts=[]
 for odd in range(math.ceil(lo),math.floor(hi)+1):
  if odd%2!=1:continue
  t=(Q(odd,6)-a[axis])/(b[axis]-a[axis]);x=[a[j]+t*(b[j]-a[j])for j in range(4)]
  if 0<=t<=1 and puncture(x):ts.append(t)
 return ts
rows=[]
for g,r in enumerate(p['rows']):
 b=list(map(Q,r['lifted_basepoint_displacement']));path=[zero,b]if b==zero else[zero,middle,b]
 for a,c in zip(path,path[1:]):assert not intersects(a,c)
 rows.append(dict(group=g,lifted_polygon_vertices=[[str(v)for v in x]for x in path],all_segments_avoid_actual_puncture_lattice=True))
o=dict(schema='Theory428ExplicitAffineTethers-v1',status='PASS',puncture_lattice='((2Z+1)/6)^4',basepoint=[0]*4,tethers=rows,check='Everypotentialintersectionparameterisderivedfromone nonconstantcoordinateandcheckedinallfourcoordinates exactly. This iscompleteon eachboundedsegment, notsampling.',composition='The affine lifteddeckcocyclevanishesexactly. TheseexplicitpolygonaltetherscomposeintoloopsinthesimplyconnectedpuncturedR4, hence givethedeclaredbasedhomotopyclasses. NoexplicitoriginalVsingulartetherorfilledarithmetic4cellissupplied.',automatic_promotions=0)
(D/'affine-tethers-output-v1.json').write_text(json.dumps(o,indent=2)+'\n');print('PASS8explicitpolygonaltethers')
