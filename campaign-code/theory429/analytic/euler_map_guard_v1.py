from math import gcd
from pathlib import Path
import json
rows=[]
for k in[1,2]:
 vals=[k,5,-1,-k-4];g=1+(-16+sum(8-gcd(8,v)for v in vals))//2;qg=3 if k==1 else 5
 rows.append(dict(sector=k,Euler_cover='Y^8=u^k*(1-u)^5/(1+t*u)',Euler_branch_valuations=vals,Euler_genus=g,actual_Cs_quotient_genus=qg,maximum_possible_finite_map_degree=(2*g-2)//(2*qg-2),direct_Euler_to_quotient_nonconstant_map_excluded=(k==2),guard='For k2 genus6->genus5, Riemann-Hurwitz forces degree<=1; degree1 finite maps of smooth projective curves are isomorphisms and would preserve genus. Thus no such nonconstant morphism exists. This does not exclude correspondences, a common higher cover, maps in the reverse direction or a shared Jacobian factor.'))
assert rows[0]['Euler_genus']==7 and rows[1]['Euler_genus']==6
Path('campaign-code/theory429/analytic/euler-map-guard-output-v1.json').write_text(json.dumps(dict(schema='Theory429EulerActualQuotientDirectionGuard-v1',status='PASS',rows=rows,automatic_promotions=0),indent=2)+'\n')
