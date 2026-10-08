"""Independent exact cubical model only; no affine/native chain adapter claimed."""
from sage.all import QQ, matrix
from itertools import product, combinations
from pathlib import Path
import json
OUT=Path('/tmp/theory356-geometry-skeptic')
vertices=list(product(range(3), repeat=4))
cells={k:[(v,I) for v in vertices for I in combinations(range(4),k)] for k in range(5)}
idx={k:{c:i for i,c in enumerate(cells[k])} for k in range(5)}
boundary={}
for k in range(1,5):
 entries={}
 for c,(v,I) in enumerate(cells[k]):
  for j,i in enumerate(I):
   J=I[:j]+I[j+1:]
   vp=list(v); vp[i]=(vp[i]+1)%3; vp=tuple(vp)
   for vv,coef in [(vp,(-1)**j),(v,-(-1)**j)]:
    row=idx[k-1][vv,J]; entries[row,c]=entries.get((row,c),0)+coef
 boundary[k]=matrix(QQ,len(cells[k-1]),len(cells[k]),entries,sparse=True)
for k in range(2,5): assert boundary[k-1]*boundary[k]==0
ranks={k:int(boundary[k].rank()) for k in range(1,5)}
assert ranks=={1:80,2:240,3:240,4:80}
betti3=[len(cells[k])-(ranks.get(k,0))-(ranks.get(k+1,0) if k<3 else 0) for k in range(4)]
assert betti3==[1,4,6,84]
# The cover projection sends every oriented lift to the same oriented base cell.
projs={}
for k in range(5):
 dirs=list(combinations(range(4),k)); dd={I:i for i,I in enumerate(dirs)}
 projs[k]=matrix(QQ,len(dirs),len(cells[k]),{(dd[I],j):1 for j,(v,I) in enumerate(cells[k])},sparse=True)
for k in range(1,5): assert projs[k-1]*boundary[k]==0
# Full torus 4-cells are used only as an external ambient-boundary witness.
assert boundary[4].rank()==80
norm=matrix(QQ,len(cells[4]),1,[1]*len(cells[4]))
assert boundary[4]*norm==0
out={'schema':'Theory356IndependentAbstractCoverAdvisory-v1','automatic_promotions':0,
'cell_counts_3skeleton':[len(cells[k]) for k in range(4)],
'ambient_C4_count':81,'ambient_C4_is_NOT_adjoined_to_affine_model':True,
'boundary_ranks_full_torus':ranks,'betti_3skeleton':betti3,
'integral_torsionfree_authority':'Written LES for (T4 cover, its 3-skeleton), not rational ranks alone.',
'projection_is_chain_map':True,'extra_ambient_boundary_H3_rank':80,
'projection_homology_images':{'H1':'3Z^4','H2':'9Z^6','H3':'27Z^4;80-rank extra summand maps to 0'},
'projection_image_authority':'Written coordinate subtorus/covering argument, not matrix ranks alone.',
'actual_affine_native_chain_adapter_constructed':False,
'actual_affine_metric_adapter_constructed':False,
'general_period_adapter_constructed':False,
'normalized_coordinate_log_period_relation':'p^*dlog(w_i)=3dlog(z_i)',
'authority':'Exact abstract cubical model plus source-scoped Hattori homotopy import and written covering proof.'}
(OUT/'abstract-cover-exact-receipt.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
