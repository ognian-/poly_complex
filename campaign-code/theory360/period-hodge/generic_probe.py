from sage.all import *
from itertools import product
import json
import theory348_integral as native
import theory359_periods as prev
import theory358_periods as tori
# Coordinates in units of one third turn. The auxiliary filling uses the
# first positive square disk times the other two positive square boundaries.
edges=[((0,0),(1,0)),((1,0),(0,1)),((1,1),(-1,0)),((0,1),(0,-1))]
L=matrix(QQ,[[1,0,0,0,0,0],[0,1,1,0,0,0],[0,1,0,1,1,0],[0,1,0,1,0,1]])
delta=vector(QQ,[QQ(1)/100,QQ(2)/100,QQ(4)/100,QQ(8)/100])
points=[]
for e2,e3 in product(range(4),repeat=2):
 o2,d2=edges[e2];o3,d3=edges[e3]
 origin=vector(QQ,[0,0,*o2,*o3])
 D=matrix(QQ,6,4)
 D[0,0]=1;D[1,1]=1
 D[2,2],D[3,2]=d2;D[4,3],D[5,3]=d3
 A=L*D
 assert A.det()
 for k in product(range(-1,6),repeat=4):
  coord=A.solve_right(vector(QQ,k)-vector(QQ,[QQ(1)/2]*4)-delta-L*origin)
  if all(0<x<1 for x in coord):
   points.append(dict(edges=[e2,e3],center=list(k),parameters=list(map(str,coord)),sign=int(A.det())))
coeff={}
for p in points:
 origin=tuple((x-1)%3 for x in p['center'])
 coeff[origin]=coeff.get(origin,0)+p['sign']
coeff={k:v for k,v in coeff.items() if v}
chain=native.add(*[(prev.formal_attachment(k),v) for k,v in coeff.items()])
assert not native.boundary(3,chain)
col=native.top_coordinates(chain)
labels=native.top_labels()
def vec(c):return vector(ZZ,[c.get(l,0) for l in labels])
base=matrix(ZZ, [vec(tori.top_coordinates(I,k)) for I in tori.TRIPLES for k in range(3)] + [vec(prev.elliptic_tube_coordinates(*x)) for x in prev.family()]).transpose()
newcols=[]
for shift in product(range(3),repeat=4):
 c=native.add(*[(prev.formal_attachment(tuple((k[j]+shift[j])%3 for j in range(4))),v) for k,v in coeff.items()])
 newcols.append(vec(native.top_coordinates(c)))
M=matrix(ZZ,newcols).transpose();joint=base.augment(M)
def smith(M):
 d,u,v=M.smith_form(); assert u*M*v==d
 return {'rank':int(M.rank()),'smith':[int(d[i,i]) for i in range(min(d.dimensions())) if d[i,i]]}
out={'centers':points,'attachment_coefficients':[{'origin':list(k),'coefficient':v} for k,v in coeff.items()], 'base_native_coordinates': [{'label':[k[0],list(k[1]) if isinstance(k[1],tuple) else k[1]],'coefficient':v} for k,v in col.items()], 'generic_all81_deck_translates':smith(M),'old_plus_generic':smith(joint),'old_rank':int(base.rank()),'base_cells':len(chain),'generic_nonzero_centers':len(coeff)}
open('campaign-code/theory360/period-hodge/generic-phase-probe.json','w').write(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('centers','attachment_coefficients','base_native_coordinates')},indent=2))
