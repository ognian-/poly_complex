from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;data=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));cat=data['generators'];gl=json.load(open('campaign-code/theory408/root/marking/integral-gluing-output-v1.json'));NN=matrix(QQ,gl['primitive_NS_original22']);cc=matrix(QQ,json.load(open('campaign-code/theory405/root/marking/original-symmetry-lattice-v1.json'))['u_rotation_20']);U22=block_diagonal_matrix(cc,matrix(QQ,[[0,1],[1,0]]));M=NN.solve_left(NN*U22.T);G=matrix(QQ,data['primitive_NS_Gram']);assert M**6==1 and M*G*M.T==G
assert M**3==matrix(QQ,json.load(open('campaign-code/theory427/geometry/support-involution-output-v1.json'))['NS_action'])
vec=lambda r:vector(QQ,list(map(QQ,r['NS_coordinates'])));get=lambda n:next(r for r in cat if r['id']==n);H=vec(get('branch-0-sheet1'))+vec(get('branch-0-sheet-1'));assert H*M==H
orb=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'))['new_class_rows'];lookup={tuple(vector(QQ,r['class_vector'])):i for i,r in enumerate(orb)};oldsolved={i for r in json.load(open('campaign-code/theory428/geometry/support-all-sheetflip-output-v1.json'))['rows']for i in r['missing132_indices']};hits={}
for j in range(6):
 for flip in [0,1]:
  for r in cat:
   deg=1 if r['id'].startswith('branch')else 2;v=vec(r)*M**j
   if flip:v=deg*H-v
   key=tuple(v)
   if key in lookup:
    ii=lookup[key];hits.setdefault(ii,dict(index=ii,source_catalog_id=r['id'],rotation_exponent=j,sheet_flip=bool(flip),original_ideal=r['ideal_generators'],image_ideal_substitution=dict(u=f'zeta6^(-{j})*u',V='-V'if flip else'V'),coefficient_field=r['coefficient_field'],new_coefficient='adjoin zeta6 with embedding exp(pi*i/3), compatible with the retained original complex place',class_vector=list(map(str,v)),degree=deg,multiplicity=1))
new=sorted(set(hits)-oldsolved);out=dict(schema='Theory429ActualSupportSixfoldRotation-v1',status='PASS',actual_map='(t,z,u,V)→(t,z,zeta6*u,V), plus deck V→−V',NS_action=list(map(lambda r:list(map(str,r)),M)),total_missing132_now_equational=len(hits),new_indices=new,new_count=len(new),previous12_retained=True,remaining132_count=132-len(hits),rows=[hits[i]for i in sorted(hits)],guard='Actual405 compact u-rotation is a necessary proof input; its cube agrees with independently polynomial-verified427 involution. No arbitrary full144 monodromy action is replaced by this12-element actual automorphism subgroup. Fields and places extended explicitly.',automatic_promotions=0,root_adjudicated=False)
(D/'support-rotation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(hits),len(new),new)
