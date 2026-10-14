from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent
old=json.load(open('campaign-code/theory407/integral-history/invariant-volume-v1.json'));out=[]
for row in old['rows']:
 d=matrix(QQ,row['quotient_coboundary1']);R=matrix(QQ,row['integral_H2_representatives']);cols=d.pivots();d=d.matrix_from_columns(cols);vv=[]
 for signs in product([-1,1],repeat=6):
  a=R*vector(QQ,[QQ(s)/2 for s in signs]);lp=MixedIntegerLinearProgram(maximization=False,solver='PPL');z=lp.new_variable(nonnegative=False);n=d.ncols();lp.add_constraint(z[n]>=0)
  for i in range(d.nrows()):
   v=a[i]+sum(d[i,j]*z[j]for j in range(n));lp.add_constraint(v<=z[n]);lp.add_constraint(v>=-z[n])
  lp.set_objective(z[n]);lp.solve();sol=lp.get_values(z);h=vector(QQ,[sol.get(j,0)for j in range(n)]);b=a+d*h;bound=QQ(sol[n]);assert max(map(abs,b))==bound
  vv.append({'signs':signs,'coboundary_coordinates':list(map(str,h)),'min_supnorm':str(bound),'corrected_cocycle':list(map(str,b))})
 bound=max(QQ(v['min_supnorm'])for v in vv);out.append({'group_order':row['group_order'],'retained_d1_column_indices':list(map(int,cols)),'cube_vertices':vv,'basis_row_sum_upper_bound':str(max(sum(map(abs,r))for r in R.rows())/2),'lifting_volume_upper_bound':str(bound),'source_filling_bound_plus_epsilon':str(bound+QQ(row['boundary_l1_operator_norm'])/2),'authority':'Exact rational LP certificate for upper bound; optimization duals not retained so no global optimality claim.'});print(row['group_order'],bound,flush=True)
(D/'lifting-volume-v1.json').write_text(json.dumps({'schema':'Theory408ActualInvariantLiftingVolume-v1','rows':out,'proof':'Every point of centered integral H2 fundamental cube is a convex combination of64vertices. Interpolate displayed integral-image real coboundary corrections. Each corrected cocycle represents the requested class and sup norm is bounded by maximum vertex norm. Source filling lemma now applies with this explicit bound. This is an upper bound on cohomological torus covering radius, not a claim that this fundamental cube or LP dual is globally optimal.','automatic_promotions':0},indent=2)+'\n')
