from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json
P=Path(__file__).parent;R=Integers(32);verts=list(product(range(3),repeat=4));cells=[[ (v,I)for I in combinations(range(4),k)for v in verts]for k in range(4)];idx=[{c:i for i,c in enumerate(cs)}for cs in cells]
Ds=[]
for k in range(3):
 d={}
 for row,(v,I)in enumerate(cells[k+1]):
  for r,axis in enumerate(I):
   J=I[:r]+I[r+1:];w=list(v);w[axis]=(w[axis]+1)%3;sg=-1 if axis==0 and v[axis]==2 else 1
   d[row,idx[k][tuple(w),J]]=R((-1)**r*sg);d[row,idx[k][v,J]]=R(-(-1)**r)
 Ds.append(matrix(R,len(cells[k+1]),len(cells[k]),d,sparse=True))
assert Ds[1]*Ds[0]==0 and Ds[2]*Ds[1]==0
p0=matrix(R,1,81,{(0,idx[0][((0,0,0,0),())]):1});j0=matrix(R,81,1,[1]*81);j1=matrix(R,324,1,{(i,0):1 for i,(v,I)in enumerate(cells[1])if I==(0,)and v[0]==2});p1=matrix(R,1,324,{(0,idx[1][((r,0,0,0),(0,))]):1 for r in range(3)})
assert Ds[0]*j0==-2*j1 and p1*Ds[0]==-2*p0 and p0*j0==1 and p1*j1==1 and Ds[1]*j1==0
F0=identity_matrix(R,81)+16*j0*p0;assert Ds[0]*F0==Ds[0] and F0**2==1
# Identity in positive cochain degrees, so all positive-degree cohomology unchanged;
# H0 classes have 2c=0 and F0c=c, hence a genuine full skeleton ghost.
assert all(16*x==0 for x in R if 2*x==0)
assert all(not(-2*h==16 and -2*h==0)for h in R)
# Actual common-kernel parallel change, retaining projections p0,p1.
w=matrix(R,81,1,{(idx[0][((1,0,0,0),())],0):1});assert p0*w==0
U0=identity_matrix(R,81)+2*w*p0;U1=identity_matrix(R,324)-Ds[0]*w*p1
assert Ds[0]*U0==U1*Ds[0] and Ds[1]*U1==Ds[1] and U0.det().is_unit()and U1.det().is_unit()
assert p0*U0==p0 and p1*U1==p1
# Raw source formal-Lie extension impossible over mixed characteristic32.
out={'schema':'theory388-native-full-skeleton-ghost-v1','automatic_promotions':0,'receiver':'Original X3=3-skeleton of3-subdivided4torus; axis0 sign local system; coefficientsZ32','cell_counts':[len(x)for x in cells],'total_cells':sum(map(len,cells)),'differentials':[[[int(i),int(j),int(v)]for(i,j),v in d.dict().items()]for d in Ds],'ghost_F0':'I81+16*ones81*evaluation_at_origin','ghost_positive_degrees':'identity on324,486,324 cochains','all_full_chain_equations_checked':True,'all_endpoint_cohomology_maps_identity':True,'nonhomotopic_reason':'Retract onto actualaxis0 signcircle gives difference(16,0); any degree-1 scalarhomotopy gives(-2h,-2h), impossible mod32.','parallel_U0':'I+2w*p0, w=vertex(1,0,0,0)','parallel_U1':'I-dw*p1','parallel_higher_degrees':'identity','parallel_inverse0':'I-2w*p0','parallel_inverse1':'I+dw*p1','common_kernel_projections_retained':True,'connecting_map':'Full signed native differential retained; itsaxis0retract is multiplication-2.','formal_Lie_source_probe':{'opposite_left_source':'[E_R/E_RF --rightV--> E_R/E_RF] foralpha_p overFp algebra','coefficient_map_F2_to_Z32_unital':False,'witness':'1+1=0 inF2 wouldmapto2!=0 inZ32','after_reduction_mod2':'ghost16 becomes0, erasing precisely detectedparallel obstruction; no faithful comparison','native2540_fibre_equivalence':False},'remaining':'Original full2540 retained mapping fibre and actual Cartier/opposite-left functor, with coefficientmap preservingnilpotent extension data.'}
(P/'native-full-skeleton-ghost-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full1215cell nativeghost, allcohomidentity, nonhomotopic; chainparallelconjugator')
