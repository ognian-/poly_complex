"""Fresh seam/nontransverse audit of all 960 affine base cubes, no full products."""
from pathlib import Path
import os,json,datetime
os.chdir(Path(__file__).resolve().parents[4])
from sage.all import ZZ,QQ,matrix,vector,identity_matrix
from itertools import product,permutations,combinations
L=matrix(ZZ,[[1,0,0,0,0,0],[0,1,1,0,0,0],[0,1,0,1,1,0],[0,1,0,1,0,1]])
base=[vector(ZZ,[0]*4)]+list(identity_matrix(ZZ,4).rows());origin=vector(QQ,[QQ(1)/2+QQ(i)/100 for i in (1,2,4,8)])
transverse=0;degenerate=0;checked=0
for p in permutations(range(5)):
 inv=[p.index(i) for i in range(5)];T=matrix(ZZ,[base[inv[i]]-base[inv[0]] for i in range(1,5)])
 for pattern in product((0,1),repeat=3):
  c=T*origin;A=T*matrix(ZZ,4,3,lambda i,j:L[i,2*j+pattern[j]])
  for axes in combinations(range(4),3):
   B=matrix(QQ,[A.row(i) for i in axes]);ranges=[]
   for i in axes:
    vals=[c[i]+sum(A[i,j]*u[j] for j in range(3)) for u in product((0,1),repeat=3)]
    ranges.append(range(int(min(vals).ceil()),int(max(vals).floor())+1))
   if B.det():
    Bi=B.inverse()
    for k in product(*ranges):
     u=Bi*(vector(QQ,k)-vector(QQ,[c[i] for i in axes]))
     if all(0<=q<=1 for q in u):
      assert all(0<q<1 for q in u),(p,pattern,axes,k,list(u));transverse+=1
   else:
    degenerate+=1
    for k in product(*ranges):
     rhs=vector(QQ,k)-vector(QQ,[c[i] for i in axes])
     assert B.augment(matrix(QQ,3,1,list(rhs))).rank()>B.rank(),(p,pattern,axes,k)
  checked+=1
out={'schema':'Theory361IndependentGenericTranslationCheck-v1','finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'base_cubes':checked,'projective_placements':120,'all_dual_intersections_avoid_parameter_seams':True,'all_rank_deficient_projection_images_avoid_integer_centres':True,'transverse_retained_intersections':transverse,'rank_deficient_minor_systems':degenerate,'automatic_promotions':0}
Path('campaign-code/theory361/review/period/generic-translation-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
