from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;data=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));cat=data['generators'];G=matrix(ZZ,data['primitive_NS_Gram']);vecs=[vector(ZZ,list(map(ZZ,r['NS_coordinates'])))for r in cat];rows=[]
for pair in [(49,65),(54,72),(69,80)]:
 f=vecs[pair[0]]+vecs[pair[1]];inds=[i for i,v in enumerate(vecs)if f*G*v==0];graph=Graph();graph.add_vertices(inds)
 for i in inds:
  for j in inds:
   if i<j and vecs[i]*G*vecs[j]>0:graph.add_edge(i,j)
 fibers=[];partial=[]
 for comp in graph.connected_components(sort=True):
  mat=matrix(ZZ,[[vecs[i]*G*vecs[j]for j in comp]for i in comp]);ker=mat.right_kernel_matrix()
  if ker.nrows()!=1:partial.append(dict(indices=comp,corank=ker.nrows()));continue
  v=ker.row(0);v=v if all(x>0 for x in v)else -v
  if not all(x>0 for x in v):partial.append(dict(indices=comp,reason='no positive corank1 vector'));continue
  w=sum((v[j]*vecs[i]for j,i in enumerate(comp)),zero_vector(ZZ,18));ratios=[QQ(w[j])/f[j]for j in range(18)if f[j]];assert len(set(ratios))==1;mult=ratios[0];assert w==mult*f
  fibers.append(dict(indices=comp,ids=[cat[i]['id']for i in comp],multiplicities=list(map(int,v)),gram=[list(map(int,x))for x in mat],fiber_class_multiple=str(mult),equals_actual_fiber=mult==1,root_rank=int(mat.rank())))
 rows.append(dict(fiber_pair=pair,vertical_catalog_curves=len(inds),complete_fibers=fibers,partial_components=partial,certified_reducible_root_rank=sum(x['root_rank']for x in fibers if x['equals_actual_fiber']),index=2,period=2))
out=dict(schema='Theory431ActualConicReducibleFibers-v1',status='PASS',rows=rows,proof='Each catalog curve is an actual irreducible effective curve. F nef implies F.C=0 is vertical. A positive primitive component sum equal to F is the whole fiber, with its displayed multiplicities; a residual effective class0 is impossible against an ample class.',source_mechanism='Intersection-multiplicity and component-cycle reconstruction on actual catalog divisors; no source genus-one group law transferred without a rational point.',remaining='Full14-coefficient relative pencil and Jacobian, singular fibers absent from the finite catalog, arithmetic descent and original period marking.',hostile='Index2 torsor has no section; applying a marked elliptic group law to the generic torsor is rejected. Finite catalog incompleteness does not exclude further fibers.',automatic_promotions=0,root_adjudicated=False)
(D/'conic-fiber-components-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS conicfiberdata',[(r['vertical_catalog_curves'],len(r['complete_fibers']),r['certified_reducible_root_rank'])for r in rows])
