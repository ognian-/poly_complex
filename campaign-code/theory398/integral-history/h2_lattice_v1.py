from sage.all import *
from itertools import product
from pathlib import Path
import json
D=Path(__file__).parent;r=json.load(open(D/'sl2-full-augmented-cellular-action-v1.json'));rows=r['all120_actions'];key=lambda g:tuple(g);by={key(x['g']):x for x in rows};I=(1,0,0,1);mul=lambda a,b:((a[0]*b[0]+a[1]*b[2])%5,(a[0]*b[1]+a[1]*b[3])%5,(a[2]*b[0]+a[3]*b[2])%5,(a[2]*b[1]+a[3]*b[3])%5);inv=lambda a:(a[3],-a[1]%5,-a[2]%5,a[0]);G=list(by)
# Thefive quaternion Sylow2groups produce the natural degreefive permutation action ofPSL2(F5).
a=(0,1,4,0);b=(2,0,0,3);Q={I};todo=[I]
while todo:
 x=todo.pop()
 for s in[a,b]:
  y=mul(x,s)
  if y not in Q:Q.add(y);todo.append(y)
Qs=sorted({tuple(sorted(mul(mul(g,h),inv(g))for h in Q))for g in G});assert len(Qs)==5
tr=[]
for g in G:
 fix=sum(tuple(sorted(mul(mul(g,h),inv(g))for h in Q))==Q for Q in Qs);trace=by[g]['H2_trace'];assert trace==2*fix-1;tr.append({'g':g,'fivepoint_fixed':fix,'H2_trace':trace})
# Integral fixed/augmentation splitting index retains hidden fivegluing.
As=[matrix(ZZ,z['H2_integral'])for z in rows];Avg=sum(As,matrix.zero(ZZ,9))/120;assert Avg*Avg==Avg and Avg.rank()==1
F=(Avg-1).right_kernel_matrix().row_module().basis_matrix();K=Avg.right_kernel_matrix().row_module().basis_matrix();L=F.stack(K);index=abs(L.det());assert L.rank()==9
(D/'h2-full-lattice-decomposition-v1.json').write_text(json.dumps(dict(schema='Theory398ActualH2Lattice-v1',all_character_comparisons=tr,rational_decomposition='trivial1 directsum two copies ofthe4dimensional augmentation representation ofthefive quaternionSylow2subgroups',character_inner_product=5,fixed_rank=1,fixed_plus_augmentation_index=int(index),average_denominator=int(Avg.denominator()),fixed_basis=[[int(x)for x in z]for z in F.rows()],augmentation_basis=[[int(x)for x in z]for z in K.rows()],guard='ThecharacterdecompositionisoverQ(orC). Thedisplayedintegralsplittingindexispreserved; divisionby5cannotbe silentlyimported intoF5. The22/31actionisaugmented, not a fullgroup-ringFoxlifting.',automatic_promotions=0),indent=2)+'\n');print('H2=1+4+4 rational;integralsplittingindex',index,flush=True)
