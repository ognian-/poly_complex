from sage.all import *
from itertools import permutations,product
import json
import theory348_integral as n
import theory359_periods as p
old=json.load(open('campaign-code/theory360/period-hodge/whole-family-saturation-probe.json'))
H=matrix(ZZ,old['whole_family_hnf']);base=[(0,t,(t-1)%3,(s-1)%3)for t,s in product(range(3),repeat=2)]; seen={}
for perm in permutations(range(5)):
 for sh in product(range(3),repeat=4):
  d={}
  for v in base:
   k=p.transform_origin(tuple((v[j]+sh[j])%3 for j in range(4)),perm);d[k]=d.get(k,0)+p.permutation_sign(perm)
  vv=tuple(d.get(n.VERTICES[a],0)-d.get(n.VERTICES[n.DEFAULT_ROOT],0)for a in range(81)if a!=n.DEFAULT_ROOT)+(0,0,0,0)
  seen.setdefault(vv,dict(permutation=list(perm),sheet=list(sh)))
M=matrix(ZZ,list(H.rows())+list(seen));B=M.row_module().basis_matrix();D,U,V=B.smith_form();assert U*B*V==D
out={'surface_unique_columns':len(seen),'surface_rank':int(matrix(ZZ,list(seen)).rank()),'combined_rank':int(B.rank()),'combined_smith':[int(D[i,i])for i in range(84)if D[i,i]],'combined_index':int(abs(B.det())),'surface_baseline':base,'advisory_predicted_native_marking':True,'full_integral_MHS_split':False,'automatic_promotions':0}
open('campaign-code/theory360/period-hodge/surface-rectangle-index-probe.json','w').write(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
