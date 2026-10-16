"""Independent original Work2 certificate and actual C49 coset controls."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
src=(ROOT/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text()
ns={'__file__':str(D/'work2_kkt_and_braid_v1.py')};exec(src[:src.index('out=[]')],ns)
A,Ar,ids=[ns[x] for x in ['A','Ar','rows']]
z=json.loads((ROOT/'campaign-code/theory423/integral-history/work2-next-dual-v1.json').read_text())
P=PolynomialRing(QQ,'s');s=P.gen();u=vector(P,z['scaled324']);period=vector(P,z['full85_periods']);n=vector(ZZ,z['integer_periods']);radius=P(z['radius']);lo,hi=map(QQ,z['globally_certified_interval'])
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);mult=vector(P,z['multipliers']);grad=2*u+B.T*mult
assert A*diagonal_matrix(w)*u==period-n
active=dict(z['active_bounds']);free=[i for i in range(324) if i not in active]
assert all(grad[i]==0 for i in free)
assert all(sg*grad[i](p)<=0 for i,sg in active.items() for p in [lo,hi])
# Affinity extends endpoint signs to the whole interval.
assert all(g.degree()<=1 for g in grad)
for row in z['all_sector_duals']:
    y=vector(QQ,row['dual']);nn=vector(ZZ,row['integer_periods'])
    assert sum(abs(v)*w[i] for i,v in enumerate(A.T*y))<=1
    gap=y*(period-nn)-radius
    assert gap==P(row['gap']) and gap(lo)>=0 and gap(hi)>=0
norms=[sum(abs(A[i,j])*w[j] for j in range(324)) for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*radius)(lo),(period[i]-norms[i]*radius)(hi))),floor(max((period[i]+norms[i]*radius)(lo),(period[i]+norms[i]*radius)(hi)))+1) for i in range(85)]
sectors={tuple(x) for x in product(*boxes) if sum(x[:81])==0}
assert sectors=={tuple(row['integer_periods']) for row in z['all_sector_duals']} and len(sectors)==81
G=list(product(range(2),range(3),range(3)))
add=lambda x,y:tuple((x[i]+y[i])%[2,3,3][i] for i in range(3))
a=(1,1,0);H=[];x=(0,0,0)
while x not in H:H.append(x);x=add(x,a)
assert len(H)==6
cosets=[{add(x,(0,0,k)) for x in H} for k in range(3)]
assert len(set.union(*cosets))==18 and all(cosets[i].isdisjoint(cosets[j]) for i in range(3) for j in range(i))
assert (0,1,0) in H and (0,0,1) not in H
out=dict(schema='Theory423OriginalWork2BraidIndependent-v1',status='PASS',work2=dict(original_matrix_shape=list(A.dimensions()),all_85_period_constraints=True,all_affine_KKT_gradients=True,integer_sector_count=len(sectors),complete_integer_boxes=True,all_radius_supports=True),braid=dict(deck_group_order=18,actual_monodromy_order=6,three_disjoint_components=True,s_translate_not_disjoint=True,p_translate_disjoint=True,geometric_authority='Conditional on independently reviewed root actual unramified loop closure; product of disjoint embedded circles defines collision-free square. No original98-generator marking.'),automatic_promotions=0,root_adjudicated=False)
(D/'work2-braid-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS all85 Work2 equations, complete81-sector exact KKT and actual C49 cosets')
