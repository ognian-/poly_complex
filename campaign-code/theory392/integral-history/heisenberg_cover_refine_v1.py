from pathlib import Path
from itertools import combinations
from collections import Counter
import json,gzip,time
from sage.all import Polyhedron,QQ,matrix,vector,floor,ceil
D=Path(__file__).parent;r=json.load(open('campaign-code/theory391/integral-history/heisenberg-nonoverlapping-cube-v1.json'));tets=[[tuple(QQ(x)for x in v)for v in t]for t in r['tetrahedra']];start=time.monotonic();pieces=[];vol=QQ(0)
# Intersect every actualD4image tetrahedron with the actual translated fundamental
# cube tiles. The translated26tetrahedra are an additional compatible refinement.
for si,st in enumerate(tets):
 im=[(4*x,4*y,16*z)for x,y,z in st];P=Polyhedron(vertices=im,base_ring=QQ)
 for i in range(4):
  PX=P.intersection(Polyhedron(ieqs=[[-i,1,0,0],[i+1,-1,0,0]],base_ring=QQ))
  if PX.dim()!=3:continue
  for j in range(4):
   PY=PX.intersection(Polyhedron(ieqs=[[-j,0,1,0],[j+1,0,-1,0]],base_ring=QQ))
   if PY.dim()!=3:continue
   zs=[v[2]-i*(v[1]-j)for v in PY.vertices_list()]
   for k in range(int(floor(min(zs))),int(ceil(max(zs)))):
    PZ=PY.intersection(Polyhedron(ieqs=[[i*j-k,0,-i,1],[k+1-i*j,0,i,-1]],base_ring=QQ))
    if PZ.dim()!=3:continue
    # Fulltarget26 refinement; all maps are exactaffine singularsimplexmaps.
    for ti,t in enumerate(tets):
     tv=[(i+x,j+y,k+z+i*y)for x,y,z in t];mins=[min(v[a]for v in tv)for a in range(3)];maxs=[max(v[a]for v in tv)for a in range(3)];vv=PZ.vertices_list()
     if any(max(v[a]for v in vv)<=mins[a]or min(v[a]for v in vv)>=maxs[a]for a in range(3)):continue
     C=PZ.intersection(Polyhedron(vertices=tv,base_ring=QQ))
     if C.dim()!=3:continue
     vertices=sorted(tuple(v)for v in C.vertices_list());vv=C.volume();assert vv>0;vol+=vv
     facets=sorted(tuple(sorted(vertices.index(tuple(v))for v in f.vertices()))for f in C.faces(2));edges=sorted(tuple(sorted(vertices.index(tuple(v))for v in f.vertices()))for f in C.faces(1))
     pieces.append(dict(source=si,target=ti,translate=[i,j,k],vertices=[list(map(str,v))for v in vertices],facets=facets,edges=edges,volume=str(vv)))
 print('source',si,'pieces',len(pieces),'vol',float(vol),'sec',round(time.monotonic()-start,1),flush=True)
assert vol==256
out=dict(schema='Theory392HeisenbergD4CommonRefinement-v1',tests=[28,37,58],pieces=pieces,positive_total_volume=str(vol),source_tetrahedra=26,target_fundamental_tetrahedra=26,degree=256,source_map='(x,y,z)->(4x,4y,16z)',target_tile='(i,j,k)*(x,y,z)=(i+x,j+y,k+z+i*y)',all_nonempty_intersections=True,triangulation='For eachstored3polytope usebarycentric flags vertex<edge<facet<polytope; thefourvertices aretheiraverages, orientedbypositivedeterminant. Thiscanonicalchoice restrictstoidenticalsubdivisionsoncommonfaces, includingpairedquotientfaces underleftlatticetranslations, sinceaffinebijectionspreservefacesandbarycentres.',prism='For eachoriginalsingularsimplex sigma, letT(sigma) betheoriented sumofits refinedaffineflags. DefineH recursively byH(sigma)=cone_bsigma(Tsigma-sigma-H(boundarysigma)), H(vertices)=0, wherecone appends the actualaffinebarycentre bsigma as firstvertex. Everyterm is anexplicitaffine singularsimplex map. The coneidentity yields dH+Hd=T-id; degenerateaffine4simplices areallowed in singularchains. Thisis a subdivisioncomparison, not a homotopy D4~id.',cover_degree_comparison='Projection ofthetarget-translatedsubdivision has coefficient256 on every targetfundamentalsimplex afterthecommonrefinement. Thisfollows from theexact256 preimagebranches i,j mod4,k mod16 andpositiveJacobian256; retaincommonrefinement beforecollecting.',no_D4_identity_homotopy='A genuine homotopy fromD4 toid would force256=1 onH3 andis impossible. The geometricprism comparesD4chain to its subdivisionand then the256-sheettransfer, not toid.',metric='D4pulls(dx,dy,dz-xdy) to(4dx,4dy,16(dz-xdy)); topvolume256, horizontalmetric16,centralmetric256. Itisnot anisometry.',automatic_promotions=0)
(D/'heisenberg-D4-common-refinement-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('DONE',len(pieces),vol,flush=True)
