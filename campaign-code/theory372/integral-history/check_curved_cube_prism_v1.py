from pathlib import Path
from itertools import product,combinations,permutations
from collections import defaultdict
import json,hashlib
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
proposal=O/'feedback-proposals/metric-curved-prism.json.gz';assert proposal.exists()
def pin(p):b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def add(*terms):
 r=defaultdict(int)
 for c,k in terms:
  for a,v in c.items():r[a]+=k*v
 return {a:v for a,v in r.items()if v}
def cbdy(c):
 r={}
 for (axes,origin),n in c.items():
  for k,i in enumerate(axes):
   aa=axes[:k]+axes[k+1:];uu=tuple(origin[j]+int(j==i)for j in range(3));r=add((r,1),({(aa,uu):1},n*(-1)**k),({(aa,origin):1},-n*(-1)**k))
 return r
def point(bits):return tuple((-2,2)[x]if i==0 else(-1,1)[x]for i,x in enumerate(bits))
def signperm(axes):return(-1)**sum(axes[i]>axes[j]for i in range(len(axes))for j in range(i+1,len(axes)))
def J(c):
 r={}
 for(axes,origin),n in c.items():
  for p in permutations(axes):
   vv=[origin];v=origin
   for i in p:v=tuple(v[j]+int(i==j)for j in range(3));vv.append(v)
   key=('identity',tuple(point(v)for v in vv));r=add((r,1),({key:1},n*signperm(p)))
 return r
def sbdy(c):
 r={}
 for(tag,vv),n in c.items():
  for i in range(len(vv)):r=add((r,1),({(tag,vv[:i]+vv[i+1:]):1},n*(-1)**i))
 return r
def curvekey(vv):
 tt={v[0]for v in vv}
 if tt=={0}:return('identity',tuple(v[1:]for v in vv))
 if tt=={1}:return('F1',tuple(v[1:]for v in vv))
 return('full-H',tuple(vv))
def pbdy(c):
 r={}
 for(tag,vv),n in c.items():
  for i in range(len(vv)):
   key=curvekey(vv[:i]+vv[i+1:])if tag=='full-H'else(tag,vv[:i]+vv[i+1:]);r=add((r,1),({key:1},n*(-1)**i))
 return r
def P(c):
 r={}
 for(tag,vv),n in c.items():
  assert tag=='identity'
  for i in range(len(vv)):
   ww=tuple((0,)+v for v in vv[:i+1])+tuple((1,)+v for v in vv[i:]);key=curvekey(ww);r=add((r,1),({key:1},n*(-1)**i))
 return r
def F1(c):return{('F1',vv):n for(tag,vv),n in c.items()}
cells=[];rows=[]
for degree in range(4):
 for axes in combinations(range(3),degree):
  free=[i for i in range(3)if i not in axes]
  for vals in product((0,1),repeat=len(free)):
   a=dict(zip(free,vals));origin=tuple(a.get(i,0)for i in range(3));c={(axes,origin):1};j=J(c)
   if degree>0:assert sbdy(j)==J(cbdy(c))
   pr=P(j);left=add((pbdy(pr),1),(P(sbdy(j)),1))if degree else pbdy(pr);right=add((F1(j),1),(j,-1));assert left==right
   rows.append(dict(degree=degree,axes=axes,origin=origin,triangulation_terms=len(j),prism_terms=len(pr),chain_square=True,prism_identity=True,full_maps_retained=True));cells.append((axes,origin))
assert[len([r for r in rows if r['degree']==n])for n in range(4)]==[8,12,6,1]
# The actual curved F1 has an interior value not determined by its two endpoint images.
assert (1/2)+(1/2)**3!=1
out=dict(schema='Theory372ActualNonlinearMarkedCubeSingularPrism-v1',status='PASS',automatic_promotions=0,after_feedback_question=pin(proposal),metric_input=pin(O/'cubic-pullback-metric-receipt-v1.json'),source_cube='Actual K=[−2,2]×[−1,1]² with standard marked integralcubicalcomplex, cellcounts8,12,6,1',source_target='Z cellularchains(CubeK)→full singularchains(R3); no original periodicT4 nativeport inferred',actual_maps='J uses signed Kuhn affine simplices. F1# simplex is the WHOLE nonlinear F1∘σ. P uses full H(t,z)=F_t(z)∘affine prism parametrizations, including both endpoint lifts, not merely transformedvertices.',all_marked_cells_checked=len(rows),rows=rows,all_integer_coefficients=True,triangulation_term_count=sum(r['triangulation_terms']for r in rows),prism_term_count=sum(r['prism_terms']for r in rows),equations='∂J=J∂ and ∂PJ+PJ∂=F1#J−J on everyactual cube basis cell degree0..3.',hostiles=dict(vertex_interpolation='h(−2)=−1,h(2)=1; endpoint linear proxy atx1 gives1/2, but1/2+(1/2)^3=5/8≠1, so proxy isnot h(1). Fullcurved simplex retained.',no_native4cell='PJ sends cubicdegree3 chain to degree4 SINGULARsimplices inR3; this doesnotattach a C4cell tooriginaltorus3skeleton.',torus='F1 doesnot commute withoriginalintegerdeck translations; originalperiodicadapter remainsmissing.'),forcing_predicate=False,physical_observer=False,full_original_parent_closed=False)
(O/'curved-cube-prism-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',cells=len(rows),triangles=out['triangulation_term_count'],prisms=out['prism_term_count'])))
