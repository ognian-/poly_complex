"""Independent slab deck action and Smith-saturated weight-sector reconstruction."""
from sage.all import matrix,vector,ZZ,QQ,CyclotomicField,identity_matrix,diagonal_matrix
from itertools import product,combinations
from collections import Counter
from math import prod,lcm
from pathlib import Path
import json
OUT=Path('campaign-code/theory360/review/periods/weight-deck')
K=CyclotomicField(3);z=K.gen();vertices=list(product(range(3),repeat=4));index={v:i for i,v in enumerate(vertices)};root=79;labels=[i for i in range(81)if i!=root]
claim=json.load(open(OUT/'snapshot-v1/integral-weight-deck-comparison.json'))
actual=json.load(open(OUT.parent/'second-snapshot/full84-actual-period-matrix.json'))
old=json.load(open(OUT.parent/'first-snapshot/actual-full-period-matrix.json'))
P=matrix(K,[[sum(K(c)*z**i for i,c in enumerate(e))for e in row]for row in actual['matrix']]);C=matrix(ZZ,actual['native_columns']).transpose()
Ds=[];coupling=[]
for axis in range(4):
 D=matrix(ZZ,84)
 for j,v in enumerate(labels):
  origin=vertices[v];target=index[tuple((origin[i]+int(i==axis))%3 for i in range(4))]
  if target==root:
   for i in range(80):D[i,j]=-1
  else:D[labels.index(target),j]=1
 for j,I in enumerate(combinations(range(4),3)):
  D[80+j,80+j]=1
  missing=next(i for i in range(4)if i not in I)
  if missing==axis:
   cs={v:(-1)**axis for v in range(81)if vertices[v][axis]==0};rootcoef=cs.get(root,0)
   for i,v in enumerate(labels):D[i,80+j]=cs.get(v,0)-rootcoef
   coupling.append({'deck_axis':axis,'torus_axes':list(I),'attachment_entries':sum(D[i,80+j]!=0 for i in range(80)),'slab_orientation':(-1)**axis})
 assert D==matrix(ZZ,claim['full_deck_matrices'][axis]);assert D**3==identity_matrix(ZZ,84);Ds.append(D)
assert all(a*b==b*a for a,b in combinations(Ds,2))
# Solve on a newly chosen independent84-column minor, not the primary solve_right path.
pivots=C.pivots();assert len(pivots)==84
Q=P.matrix_from_columns(pivots)*C.matrix_from_columns(pivots).change_ring(K).inverse()
assert Q*C==P
Qclaim=matrix(K,[[sum(K(c)*z**i for i,c in enumerate(e))for e in row]for row in claim['native_cohomology_functionals']])
assert Q==Qclaim
chars=[]
for I,h in old['old_forms']:
 a=[0]*5
 if h:
  j,k=[i for i in range(5)if i not in I];a[j]=-h;a[k]=h
 chars.append(tuple(x%3 for x in a))
for pair,f in old['new_forms']:chars.append(tuple(f*int(i not in pair)%3 for i in range(5)))
for r in actual['missing40_residue_rows']:chars.append(tuple(x%3 for x in r['homogeneous_exponents']))
weights=[6 if all(c==0 for c in a) else 8-sum(c!=0 for c in a) for a in chars]
for axis,D in enumerate(Ds):
 eig=diagonal_matrix(K,[z**a[axis+1]for a in chars]);assert Q*D==eig*Q;assert Q*D*C==eig*P

def saturation(rows):
 # Expand the Galois-stable K-space into its rational real coefficient span.
 R=matrix(QQ,[[x[j][i]for j in range(84)]for x in rows for i in range(2)]).row_space().basis_matrix()
 N=R.right_kernel_matrix()
 clear=lcm(*(int(x.denominator())for x in N.list())) if N.nrows() else 1
 N=(N*clear).change_ring(ZZ)
 if N.nrows():
  D,U,V=N.smith_form();assert U*N*V==D
  rank=N.rank();B=V.matrix_from_columns(range(rank,84)).transpose()
 else:B=identity_matrix(ZZ,84)
 assert B.rank()==R.rank() and B.change_ring(QQ).row_space()==R.row_space()
 # Unimodular Smith null columns guarantee the full primitive integer intersection.
 d,u,v=B.smith_form();assert u*B*v==d and all(d[i,i]==1 for i in range(B.nrows()))
 return B.row_module().basis_matrix()
steps=[];grades=[]
for w in (3,4,5,6):
 B=saturation([Q.row(i)for i,k in enumerate(weights)if k<=w]);G=saturation([Q.row(i)for i,k in enumerate(weights)if k==w]);grades.extend(G.rows())
 recorded=matrix(ZZ,next(s['basis']for s in claim['rational_weight_steps']if s['cohomological_weight']==w))
 assert B.row_module()==recorded.row_module()
 for D in Ds:assert (B*D).row_module()==B.row_module()
 steps.append({'weight':w,'rank':int(B.rank()),'primitive':True,'deck_stable':True,'basis':[[int(c)for c in row]for row in B.rows()]})
for a,b in zip(steps,steps[1:]):assert matrix(ZZ,a['basis']).row_module().is_submodule(matrix(ZZ,b['basis']).row_module())
G=matrix(ZZ,grades);D,U,V=G.smith_form();assert U*G*V==D
smith=[int(D[i,i])for i in range(84)];count=Counter(smith)
assert count==Counter({1:35,3:30,9:14,27:5}) and abs(G.det())==3**73
assert smith==claim['separate_pure_weight_integral_lattice_smith']
out={'schema':'Theory360IndependentIntegralWeightDeckReview-v1','automatic_promotions':0,'primary_native_basis_constructor_replays':0,'actual_deck_columns_compared':336,'actual_deck_integer_entries_compared':28224,'deck_order3':True,'deck_commuting_pairs':6,'perpendicular_torus_couplings':coupling,'full_actual_cohomology_functionals_equal':True,'period_character_entries_checked':53760,'cohomological_steps':steps,'pure_grade_ranks':[sum(w==i for w in weights)for i in (3,4,5,6)],'separate_pure_grade_integral_image_smith_counts':dict(count),'separate_pure_grade_index':int(abs(G.det())),'index_is_3_power':73,'ordinary_Z_filtration_steps_are_primitive':True,'particular_deck_weight_sector_integral_split':False,'actual_cycle_producer_index_distinct':729,'weight_identification_premise':'Explicit rational Fermat primitive-character and SNC argument required separately; this exact linear algebra does not infer weight from Gamma powers'}
(OUT/'independent-matrix-lattice-receipt.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in ('cohomological_steps',)},indent=2))
