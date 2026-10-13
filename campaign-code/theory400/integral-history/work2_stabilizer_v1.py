from sage.all import PolynomialRing,QQ,vector
from itertools import product,combinations
from pathlib import Path
import json,sys
sys.path.insert(0,'apoly');import theory345_overlap as C
D=Path(__file__).parent;old=json.load(open('campaign-code/theory399/integral-history/work2-next-wall-v1.json'));new=json.load(open(D/'work2-next-wall-v1.json'));R=PolynomialRing(QQ,'t');x=[R(a)for a in new['full324']];y=[R(a)for a in old['full324']];wall=QQ(new['global_interval'][0]);end=QQ(new['global_interval'][1]);w=[1+QQ(i%3)/5 for i in range(324)];acts=set(map(tuple,new['active_bounds']));axes=list(combinations(range(4),3));orig=list(product(range(3),repeat=4));rows=[]
for a in orig:
 perm=[0]*324
 for v in orig:
  vv=tuple((v[i]+a[i])%3 for i in range(4))
  for I in axes:perm[C._address(v,I)]=C._address(vv,I)
 weighted=all(w[perm[i]]==w[i]for i in range(324));face={(perm[i],sg)for i,sg in acts}==acts
 rows.append({'translation':a,'preserves_actual_weights':weighted,'fixes_new_active_face':face,'fixes_left_affine_branch':all(y[perm[i]]==y[i]for i in range(324)),'fixes_wall_point':all(x[perm[i]](wall)==x[i](wall)for i in range(324)),'fixes_new_affine_branch':all(x[perm[i]]==x[i]for i in range(324)),'fixes_new_interior_point':all(x[perm[i]]((wall+end)/2)==x[i]((wall+end)/2)for i in range(324))})
assert all(x[i](wall)==y[i](wall)for i in range(324));jump=[x[i][1]-y[i][1]for i in range(324)]
out={'schema':'Theory400OriginalWork2AdjacentStabilizers-v1','declared_action':'All81 deck translations of the original3-periodic4torus, acting on literal324oriented3cells; actualweightpreservingsubgroup retained separately.','rows':rows,'weight_preserving_group_order':sum(r['preserves_actual_weights']for r in rows),'stabilizer_counts':{k:sum(r[k]for r in rows)for k in rows[0]if k.startswith('fixes')},'wall':str(wall),'new_valid_interval':new['global_interval'],'derivative_jump':list(map(str,jump)),'nonzero_derivative_coordinates':sum(q!=0 for q in jump),'weighted_jump_norm_squared':str(sum((jump[i]/w[i])**2 for i in range(324))),'guard':'Point/affineface stabilizers on this actualslice are not the old centralBooleanfiber orbit distribution or a fullmultiparameter fan. A translation failing actualweights is not counted as symmetry of the optimization.','automatic_promotions':0}
(D/'work2-adjacent-stabilizers-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out['weight_preserving_group_order'],out['stabilizer_counts'],'jump',out['nonzero_derivative_coordinates'])
