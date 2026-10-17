from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
P=PolynomialRing(QQ,'v');v=P.gen();Q=v**4+6*v**2-3
assert (v*v+1)**3*(v*v+9)-64*v*v==Q**2
assert gcd(Q,Q.derivative())==1 and gcd(Q,v*(v*v+1)*(v*v+9))==1
# Multiplicities count places of E0, not unramified v-line points.
places=[dict(place='four-t-zeros',count=4,t=2,two_t_plus_one=0),dict(place='v-plus-minus-i',count=2,t=0,two_t_plus_one=3),dict(place='v-plus-minus-3i',count=2,t=0,two_t_plus_one=1),dict(place='two-points-over-zero',count=2,t=-1,two_t_plus_one=-1),dict(place='two-infinities',count=2,t=-3,two_t_plus_one=-3)]
assert sum(r['count']*r['t'] for r in places)==0
assert sum(r['count']*r['two_t_plus_one'] for r in places)==0
out=[]
for power in [1,2]:
 rows=[dict(r,radicand_valuation=r['two_t_plus_one']-power*r['t'])for r in places]
 count=sum(r['count']for r in rows if r['radicand_valuation']%3)
 out.append(dict(t_denominator_power=power,places=rows,fully_ramified_places=count,genus=1+count))
d=json.loads((R/'campaign-code/theory424/root/ns-ribbon-homology-output-v2.json').read_bytes())
h,s,p=[matrix(QQ,x['matrix'])for x in d['deck_generators']];I=identity_matrix(QQ,98)
a7=(I+h)*(I+s+s*s)/6;z=s*p*p;a9=(I+h)*(I+z+z*z)/6
e0=sum((h**a*s**b*p**c for a in range(2)for b in range(3)for c in range(3)),zero_matrix(QQ,98))/18
assert a7*a9==e0 and a7.rank()==14 and a9.rank()==18
E=matrix(QQ,json.loads((D/'c49-projector-envelope-output-v1.json').read_bytes())['projector_matrix'])
assert a7+a9-e0==E
result=dict(schema='Theory428ActualC49QuotientCurves-v1',status='PASS-PENDING-REVIEW',quotients=out,actual_quotient_degrees=[6,6],cubic_degrees_over_E0=[3,3],rational_image_ranks=[14,18],common_rank=int(e0.rank()),sum_rank=int(E.rank()),prym_dimensions=[6,8],affine_equations_require_normalization=True,integral_product_claim=False,original_marking_identified=False,automatic_promotions=0,root_adjudicated=False)
(D/'c49-quotient-curves-output-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
