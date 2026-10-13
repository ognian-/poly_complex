from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent;old=[json.load(open('campaign-code/theory400/integral-history/history-route-fibre'+str(i)+'-v1.json'))for i in range(5)];ends=[vector(QQ,r[k])for r in old for k in['source_center','target_center']];assert len(set(map(tuple,ends)))==10
# Exact squared distance of two segments: interior stationary point or one of four edge minima.
def distance(a,b,c,d):
 u=b-a;v=d-c;w=a-c;vals=[]
 for t in[QQ(0),QQ(1)]:
  s=max(QQ(0),min(QQ(1),(v*(w+t*u))/(v*v)));vals.append((w+t*u-s*v).norm()**2)
 for s in[QQ(0),QQ(1)]:
  t=max(QQ(0),min(QQ(1),-(u*(w-s*v))/(u*u)));vals.append((w+t*u-s*v).norm()**2)
 A=matrix(QQ,[[u*u,-u*v],[-u*v,v*v]])
 if A.det():
  t,s=A.solve_right(vector(QQ,[-u*w,v*w]))
  if 0<=t<=1 and 0<=s<=1:vals.append((w+t*u-s*v).norm()**2)
 return min(vals)
def pointdist(a,b,c):
 v=b-a;t=max(QQ(0),min(QQ(1),(v*(c-a))/(v*v)));return (a+t*v-c).norm()**2
paths=[]
for i in range(5):
 a,b=ends[2*i:2*i+2]
 for k in range(1,501):
  m=vector(QQ,[QQ(k%19+1)/23,QQ(k%17+1)/29])
  if all(pointdist(x,y,z)>0 for x,y in[(a,m),(m,b)]for j,z in enumerate(ends)if j not in[2*i,2*i+1]):break
 else:raise AssertionError('midpointsearch')
 h=QQ(i+1)/20;paths.append([vector(QQ,[*a,0]),vector(QQ,[*a,h]),vector(QQ,[*m,h]),vector(QQ,[*b,h]),vector(QQ,[*b,0])])
checks=[]
for i,j in combinations(range(5),2):
 vals=[distance(a,b,c,d)for a,b in zip(paths[i],paths[i][1:])for c,d in zip(paths[j],paths[j][1:])];delta=min(vals);assert delta>0;checks.append({'tube_pair':[i,j],'minimum_squared_segment_distance':str(delta),'all16_segment_pairs':True})
sep=min(QQ(c['minimum_squared_segment_distance'])for c in checks);radius=min(QQ(1),sep)/1000;assert 16*radius**2<sep
out={'schema':'Theory401FiveSimultaneousInitializedTubes-v1','receiver':'The actual five Theory400 positive remainder cylinders, embedded in a declared three-dimensional routing box with added transverse z coordinate.','paths':[[list(map(str,p))for p in ps]for ps in paths],'pairwise_clearance_checks':checks,'common_tube_radius':str(radius),'all10_pairs_and160_segment_comparisons':True,'cylinder_refinement':'Refine each actual unread-digit cylinder until its endpoint displacement is below radius/4. The odd-digit tail bound decreases geometrically, so a finite refinement with strictly positive original event mass exists; the fixed bits4=5=1 and five fibre labels remain. The earlier explicit masses are not asserted for this narrower refinement.','smooth_realization':'Round each corner within a ball smaller than radius/4 and use disjoint compactly supported divergence-free translation/trace-zero linear germs to move the refined boxes along the five tubes. At every native endpoint the 2D branch Jacobian diag(B^-d,B^d), extended by1 in z, has determinant1. A Hamiltonian cutoff localizes the endpoint affine isotopy in its disjoint tube.','source_scope':'This constructs simultaneous geometric space for these five declared routes, with an added spatial coordinate and a constructed driving field. It does not solve the unchanged prescribed-force PDE.','guards':['The six older route tubes and the Theory399 route require their own simultaneous global inclusion; only old endpoints and the five actualnew endpoints are operands here.','Added transverse coordinate is a declared receiver extension; original2D/fullstate/physicalclock compatibility is not inferred.','All source initialized histories and branch addresses are retained; no collapse of components or conditional histories.','Smooth existence argument is written, while saved exact rational clearances validate the polygonal skeleton.'],'automatic_promotions':0}
(D/'simultaneous-five-tubes-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE five disjoint3Dtubes;160segmentcomparisons',flush=True)
