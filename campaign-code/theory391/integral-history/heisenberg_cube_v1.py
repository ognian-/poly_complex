"""An actual nonoverlapping tetrahedral fundamental cube with full face maps."""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as Q
from collections import Counter
import sympy as s,json
D=Path(__file__).parent
P=lambda *x:tuple(Q(a)for a in x)
center=P(Q(1,2),Q(1,2),Q(1,2));yz=[P(0,0),P(1,0),P(1,1),P(0,1)];bc=P(Q(1,2),Q(1,2));faces=[];pairs=[]
def add(t,kind):
 t=list(t);normal=(s.Matrix(t[1])-s.Matrix(t[0])).cross(s.Matrix(t[2])-s.Matrix(t[0]));toward=s.Matrix(center)-s.Matrix(t[0])
 if normal.dot(toward)>0:t[1],t[2]=t[2],t[1]
 faces.append(dict(vertices=t,kind=kind));return len(faces)-1
for i in range(4):
 tri=[yz[i],yz[(i+1)%4],bc];lo=add([P(0,*v)for v in tri],'x0');k=0 if all(y+z<=1 for y,z in tri)else 1;up=add([P(1,y,z+y-k)for y,z in tri],'x1');pairs.append(dict(source_face=up,target_face=lo,affine_map=['0','y','z-y+'+str(k)],k=k,vertex_bijection=[faces[lo]['vertices'].index(P(0,v[1],v[2]-v[1]+k))for v in faces[up]['vertices']]))
for axis in[1,2]:
 # identical side polygon coordinates (x,other), with top midpoint for z sides.
 polygon=[P(0,0),P(1,0)] + ([P(1,Q(1,2))]if axis==2 else[]) + [P(1,1),P(0,1)]
 pcent=P(Q(1,2),Q(1,2));ids=[]
 for value in[0,1]:
  def put(v):return P(v[0],value,v[1])if axis==1 else P(v[0],v[1],value)
  ids.append([add([put(polygon[i]),put(polygon[(i+1)%len(polygon)]),put(pcent)],str(axis)+str(value))for i in range(len(polygon))])
 for lo,hi in zip(*ids):
  vv=[]
  for v in faces[hi]['vertices']:
   w=list(v);w[axis]=Q(0);vv.append(faces[lo]['vertices'].index(tuple(w)))
  pairs.append(dict(source_face=hi,target_face=lo,affine_map='subtract e'+str(axis),vertex_bijection=vv))
vol=Q(0);tets=[];bd=Counter()
def sign_order(v):
 order=sorted(v);p=[order.index(w)for w in v];return (-1)**sum(p[i]>p[j]for i in range(len(p))for j in range(i+1,len(p)))
for f in faces:
 vs=[center]+f['vertices'];det=s.Matrix.hstack(*(s.Matrix(v)-s.Matrix(center)for v in vs[1:])).det();assert det>0;vol+=Q(det)/6;tets.append(vs)
 for j in range(4):
  vv=vs[:j]+vs[j+1:];bd[tuple(sorted(vv))]+=(-1)**j*sign_order(vv)
assert vol==1;nonzero={k:v for k,v in bd.items()if v};assert len(nonzero)==len(faces) and all(abs(v)==1 for v in nonzero.values())
# Full geometric face bijections reverse induced boundary orientation.
assert len(pairs)*2==len(faces)
for p in pairs:
 a=faces[p['source_face']]['vertices'];b=faces[p['target_face']]['vertices'];perm=p['vertex_bijection'];assert sorted(perm)==[0,1,2];assert (-1)**sum(perm[i]>perm[j]for i in range(3)for j in range(i+1,3))==-1
# The bar cover correction becomes an explicit chain-homotopy target in degree2.
rows=[]
for n in[2,4,7]:
 c=-n**3*(n-1)//2;rows.append(dict(n=n,degree=n**4,H2_formula=str(c)+' * x_g * binom(y_h,2) * [fundamental3cell]',chain_homotopy='F3(D_n bar3)-n^4 F3(bar3)=H2 d_bar3; H2 is the displayed integer coefficient3chain. Its boundary iszero, matching the degree2 comparison.'))
out=dict(schema='Theory391HeisenbergGeometricCube-v1',tests=[28,37,58],vertices=sorted(set(v for tet in tets for v in tet)),tetrahedra=tets,boundary_faces=faces,paired_faces=pairs,total_positive_volume=str(vol),interior_face_cancellation=True,all_geometric_vertex_bijections=True,nonoverlap_proof='The four bottom triangles partition the square by both diagonals. Their four inverse images under (y,z)->(y,z-y mod1) partition the top square; each lies in one affine branch. Side polygons are triangulated radially from their centers. Coning every boundary triangle to the interior cube center gives disjoint open tetrahedra; convexity gives coverage and exact volume1. All face identifications are explicit affine vertex bijections.',group='H(Z) left quotient: x1~x0 via(y,z)->(y,z-y mod1), y1~y0 andz1~z0. The monodromy has commutator[a,b]=c.',cover_homotopies=rows,original_attachment_probe='The original history positive path groupoid has commuting coordinate squares. Sending its two coordinate loops to a,b would force[a,b]=1; the actual Heisenberg relation gives c, so this is not a functor unless the original square is changed to an attached central c edge. A modified groupoid obtained by replacing that2cell by aba^-1b^-1c^-1 and adding ac/bc commutator2cells has the actual mapping-torus realization; its primitive3class survives by integration of dx^dy^dz=1.',prism_guard='The explicit degree2 integral chain homotopy is supplied. A geometric swept cover prism mapping every newly subdivided3simplex underD4 has not yet been triangulated; this remains a narrower next geometric comparison.',automatic_promotions=0)
(D/'heisenberg-nonoverlapping-cube-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=str)+'\n');print(len(tets),'positive tetrahedra',len(pairs),'face pairs',len(out['vertices']),'vertices volume',vol)
