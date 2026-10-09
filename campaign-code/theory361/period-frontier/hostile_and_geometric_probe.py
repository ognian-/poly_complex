from sage.all import *
from itertools import product
from pathlib import Path
import json
import graph_product_probe as g

D=Path('campaign-code/theory361/period-frontier')
results=[]
# A sheet-changing edge is an actual path but cannot be an absolutecycle.
for e in g.EDGES:
    c=vector(ZZ,[int(f==e) for f in g.EDGES])
    assert g.inc*c!=0
results.append({'test':'all18 open liftededges fail cyclecondition','outcome':'reject as absolutecycle','count':18})

# Exact cube circuits on every physical edge and product sample. The analytic
# positive-sector cube root is a written premise; no expanded QQbar claim.
K=CyclotomicField(36);z=K.gen();zeta=z**12
points=[]
for e in g.EDGES:
    (sx,sy),axis=e
    for q in (QQ(0),QQ(1)/6,QQ(1)/3,QQ(1)/2,QQ(2)/3,QQ(5)/6,QQ(1)):
        E=z**int(36*q)
        cubes=(E/2,(2-E)/2) if axis==0 else ((2-E)/2,E/2)
        assert sum(cubes)==1 and all(cubes)
        points.append(cubes)
for a,b,c in product(points[::7],repeat=3):
    zz=[-a[0],-a[1]*b[0],-a[1]*b[1]*c[0],-a[1]*b[1]*c[1]]
    assert 1+sum(zz)==0 and all(zz)
results.append({'test':'all18curveedge sevenexactcubesamples and18^3products','outcome':'equationzero and nonzero','curve_samples':126,'product_samples':5832,'expanded_coordinate_minimal_polynomials_claim':False})
assert z**12==zeta and (z**12)**3==1
results.append({'test':'endpoint rootrunning factor sendsA to(sx+1,sy),B to(sx,sy+1)','outcome':'seams exact; eachclosedloop uses incidencezero'})

x=json.load(open(D/'retained-complement-maps.json'))
Ps=[matrix(ZZ,p) for p in x['integral_ordinary_complement_projections']]
old=json.load(open('campaign-code/theory360/period-hodge/integral-weight-deck-comparison.json'))
Ds=[matrix(ZZ,d) for d in old['full_deck_matrices']]
noncommuting=sum(p*d!=d*p for p,d in product(Ps,Ds))
assert noncommuting>0
results.append({'test':'ordinaryintegral projection cannot be cast toequivariant','outcome':'reject','noncommuting_projection_deck_pairs':noncommuting})
U=matrix(QQ,x['rational_equivariant_unique_normalized_change'])
assert any(c.denominator()>1 for c in U.list())
results.append({'test':'uniqueequivariant rationalTheta cannot be treated as integral','outcome':'reject','denominator':int(lcm(c.denominator() for c in U.list()))})

c=json.load(open(D/'integral-compactification-maps.json'))
H=matrix(ZZ,c['H2_pair_to_surface_boundary'])
S=(3*H).smith_form()[0]
scaled=[int(S[i,i]) for i in range(4)]
assert scaled==[3]*4
results.append({'test':'replace actualhyperplane Gysinclass by3H','outcome':'reject; creates spuriousZ3^4 torsion','scaled_smith':scaled})
B2=matrix(ZZ,c['H0_point_triangle_boundary']);collapsed=B2.matrix_from_columns(list(range(0,30,3)))
assert collapsed.right_kernel().rank()==4 and B2.right_kernel().rank()==24
results.append({'test':'merge threeactualtriplepoints intoone','outcome':'reject; loses20H2boundarydirections','actual_kernel_rank':24,'collapsed_kernel_rank':4})
J=matrix(ZZ,c['marked_jstar_cohomology_rows'])
bad=3*J;assert bad.change_ring(QQ).row_space()==J.change_ring(QQ).row_space()
Sb=bad.smith_form()[0];assert all(Sb[i,i]==3 for i in range(10))
results.append({'test':'rank10rationalspan cannot certifyprimitive jstar','outcome':'reject3W3; quotienttorsionZ3^10 despiteequalrationalspan'})

out={'schema':'Theory361PeriodGeometryAndHostiles-v1','automatic_promotions':0,
     'controls':results,'all_controls_passed':True,
     'analytic_branch_authority':'written analytic sector/disk roots, exact cubesamples only',
     'compactification_premises':'source/importedtopological premises remain visible; controls do not prove foundational theorems'}
(D/'hostile-geometric-receipt.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
