"""Literal projected central octic cycle equations and full tangent control."""
from sage.all import *
from pathlib import Path
from itertools import product
import ast,json

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
src=ROOT/'campaign-code/theory426/root/octic_full_tangent_v1.py'
nodes=[]
for node in ast.parse(src.read_text()).body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name)and t.id=='results'for t in node.targets):
        break
    nodes.append(node)
ns={'__file__':str(src)}
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(src),'exec'),ns)
for name in ['E','K','a','z','P','x','A','B','C','DD','columns','factors','F','reduce','project','poly_matrix','encode','qs','qt']:
    globals()[name]=ns[name]

def pull_all(poly,exponents,volume=False):
    return P({e:c*z**sum(exponents[i]*(e[i]+int(volume))for i in range(6))for e,c in poly.dict().items()})

# K=ker[-B-D+2Q+2H], H=ker twice that character. The actual projector
# is average_K-average_H; both groups act on the two-parameter family.
groups={0:[],4:[]}
for bb,dd,qq,hh in product(range(8),repeat=4):
    c=(2*(qq+hh)-bb-dd)%8
    if c in groups:
        assert (bb+dd)%2==0
        groups[c].append((bb,dd,qq,hh))
assert len(groups[0])==len(groups[4])==512
fibers={}
for c,els in groups.items():
    for bb,dd,qq,hh in els:
        key=((bb-2*qq)%8,(dd-2*hh)%8)
        fibers.setdefault((c,key),0)
        fibers[c,key]+=1
assert len(fibers)==16 and set(fibers.values())=={64}

orbit=[]
projected=[]
for label,extra,original in [('A',[0]*6,A),('B',[0,0,1,0,0,0],B),
                             ('C',[1,0,0,0,0,0],C),('D',[1,0,1,0,0,0],DD)]:
    total=P(0)
    local=[]
    for (c,(l1,l2)),multiplicity in sorted(fibers.items()):
        exp=list(extra)
        exp[3]+=l1;exp[4]+=l2
        transformed=[pull_all(f,exp)for f in factors]
        assert sum(transformed[2*i]*transformed[2*i+1]for i in range(3))==F
        ideal_generators=[transformed[0],transformed[2],transformed[4]]
        # Monic in x2², x5² and x0^4 respectively fixes a literal key.
        ideals=[ideal_generators[0]/ideal_generators[0].monomial_coefficient(x[2]**2),
                ideal_generators[1]/ideal_generators[1].monomial_coefficient(x[5]**2),
                ideal_generators[2]/ideal_generators[2].monomial_coefficient(x[0]**4)]
        weight=QQ(1 if c==0 else -1)/16
        cls=pull_all(A,exp,volume=True)
        assert cls==reduce(matrix(P,[[f.derivative(v)for v in x]for f in transformed]).determinant())
        total+=weight*cls
        local.append(dict(label=label,l1=l1,l2=l2,weight=str(weight),
                          ideal=[str(f)for f in ideals],full_primitive_polynomial=encode(cls),
                          group_multiplicity=multiplicity,complete_intersection_degrees=[2,2,4],
                          surface_degree=16,containment_verified=True))
    assert len(local)==16 and sum(QQ(r['weight'])for r in local)==0
    assert total==project(original)
    projected.append(total)
    orbit.extend(local)
print('all64 actual ideal/class transforms and four projector identities passed',flush=True)

polys=[P({tuple(e):E(c)for e,c in r['full_primitive_polynomial']})for r in orbit]
rows,M=poly_matrix(polys)

def rational_restrict(mat):
    # Fixed relative field basis 1,a,a²,a³,z,az,a²z,a³z.
    def coords(c):
        cc=list(E(c).list())+[K(0)]*2
        out=[]
        for b in cc[:2]:out.extend((list(K(b).list())+[QQ(0)]*4)[:4])
        return out
    return matrix(QQ,[[coords(mat[i,j])[k]for j in range(mat.ncols())]
                      for i in range(mat.nrows())for k in range(8)])

results=[]
for k in [QQ(1),QQ(2),QQ(-1),QQ(1)/2]:
    slope=-(1+a*a*k)/(1-a*a*k)
    terms,T=poly_matrix([reduce((qs+slope*qt)*p)for p in polys])
    Qmat=rational_restrict(T)
    coeff0=vector(QQ,[QQ(r['weight'])*({'A':1,'B':0,'C':k,'D':-k}[r['label']])for r in orbit])
    coeff1=vector(QQ,[QQ(r['weight'])*({'A':0,'B':1,'C':k,'D':k}[r['label']])for r in orbit])
    assert T*coeff0==0 and T*coeff1==0
    actual0=sum(c*p for c,p in zip(coeff0,polys))
    actual1=sum(c*p for c,p in zip(coeff1,polys))
    assert actual0==projected[0]+k*projected[2]-k*projected[3]
    assert actual1==projected[1]+k*projected[2]+k*projected[3]
    assert poly_matrix([actual0,actual1])[1].rank()==2
    # Without the actual projector, the inherited four-cycle candidate fails.
    assert reduce((qs+slope*qt)*(A+k*C-k*DD))!=0
    results.append(dict(k=str(k),full_orbit_rational_tangent_rank=int(Qmat.rank()),
                        full_orbit_rational_kernel_dimension=int(Qmat.right_kernel().dimension()),
                        two_actual_projected_cycle_columns_independent=True,
                        v0_weights=list(map(str,coeff0)),v1_weights=list(map(str,coeff1))))
wrong=P(0)
for (c,(l1,l2)),mult in sorted(fibers.items()):
    ex=[0,0,0,l1,l2,0]
    wrong+=QQ(1 if c==0 else -1)/16*pull_all(A,ex,volume=False)
assert wrong!=project(A)
out=dict(schema='Theory427ExplicitProjectedOcticIdeals-v1',status='PASS-PENDING-REVIEW',
    receiver='Fermat fiber of the native two-parameter octic; four literal projected central classes',
    field='Q(a,z)/(a^4+2,z^2-a^2*z-1), fixed compatible embedding',
    projector='average_K-average_H=(1-rho_q^2)/2*average_K',
    K_order=512,H_order=1024,actual_distinct_orbit_representatives_per_seed=16,
    weights='eight +1/16 and eight -1/16 per projected seed',
    cycle_equations=orbit,full_orbit_complex_class_rank=int(M.rank()),
    full_orbit_rational_class_rank=int(rational_restrict(M).rank()),
    tangent_checks=results,missing_volume_factor_hostile_rejected=True,
    scheme_dimension=2,pure_complete_intersection=True,
    multiplicity_authority='Fundamental cycles of the actual diagonal transforms of the original complete intersection. No replacement by reduced supports or altered multiplicities.',
    guards=['Explicit equations and rational cycle coefficients at the central fiber only; no effective equations on the curved branch.',
            'Two full marked projected classes lie in the full tangent kernel; tangent membership alone is not an all-orders theorem.',
            'Theory296 separately supplies relative cycle existence; Theory295 obstructs componentwise deformation of these retained supports.',
            'No full fourfold integral Smith, original24/Pham comparison, rationality or general Hodge statement.'],
    root_adjudicated=False,automatic_promotions=0)
(D/'octic-projected-ideals-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],class_rank=out['full_orbit_complex_class_rank'],rational_rank=out['full_orbit_rational_class_rank'],tangents=results)),flush=True)
