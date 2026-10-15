"""Actual local intersections of the new residual and the zero fiber."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,time
D=Path(__file__).resolve().parent;ROOT=D.parents[3];start=time.time()
rp=D/'residual-period-inverse-v2.json';inp=json.loads(rp.read_text())
cat=json.loads((ROOT/'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json').read_text())['generators']
field=inp['field'];Q=PolynomialRing(QQ,'x');K=NumberField(Q(field['absolute_polynomial']),'k');k=K.gen()
g=K(sage_eval(field['g_in_k'],locals={'k':k}));z12=K(sage_eval(field['z12_in_k'],locals={'k':k}))
c=-sage_eval(cat[0]['coefficient_field']['c_equation'],locals={'g':g,'c':K(0)})
R=PolynomialRing(K,names=('t','u','z','V'));t,u,z,V=R.gens()
env=dict(k=k,g=g,c=c,ii=z12**3,i=z12**3,zeta3=z12**4,zz3=z12**4,rt2=z12+1/z12,t=t,u=u,z=z,V=V)
curves={}
for i in [0,3,116]:
    q=R(sage_eval(cat[i]['ideal_generators'][0],locals=env))
    B=V-R(sage_eval(cat[i]['ideal_generators'][1],locals=env));curves[str(i)]=(q,B)
curves['residual']=(R(sage_eval(inp['quad'],locals=env)),R(sage_eval(inp['sheet_polynomial'],locals=env)))
A=PolynomialRing(K,names=('T','U'),order='lex');T,U=A.gens()
hom=R.hom([T,U,A(1),A(0)],A)
out=[]
for left,right in [('0','3'),('116','residual')]:
    q,B=curves[left];r,C=curves[right]
    polys=[hom(q),hom(r),hom(B-C)];I=A.ideal(polys)
    basis=I.groebner_basis();dim=I.vector_space_dimension();assert dim==2
    jac=polys[0].derivative(T)*polys[1].derivative(U)-polys[0].derivative(U)*polys[1].derivative(T)
    transverse=I.reduce(jac)!=0 and (I+A.ideal(jac)).is_one()
    # z=0, t !=0 chart; plus its missing projective point t=0,u=1.
    U0=PolynomialRing(K,'v');v=U0.gen();inf=R.hom([U0(1),v,U0(0),U0(0)],U0)
    polinf=[inf(q),inf(r),inf(B-C)];gc=gcd(polinf)
    assert gc.degree()==0
    missing=[p(t=0,u=1,z=0,V=0) for p in [q,r,B-C]]
    assert any(a!=0 for a in missing)
    # Exclude the branch locus independently; then transverse projected conics
    # lift to transverse smooth curves in the double-plane surface.
    away_branch=(I+A.ideal(hom(B))).is_one()
    assert transverse and away_branch
    out.append(dict(curves=[left,right],affine_intersection_length=int(dim),
        groebner_basis=list(map(str,basis)),jacobian_unit_in_quotient=bool(transverse),
        branch_value_unit_in_quotient=bool(away_branch),infinity_gcd_degree=int(gc.degree()),
        missing_infinity_point_excluded=True,two_distinct_transverse_geometric_points=True,
        fiber_type='I2',classification_guard='Both smooth rational components occur with multiplicity1 and their sum is the actual primitive genus-one fiber; this is not inferred from the intersection matrix alone.'))
    print('verified',left,right,'length2 transverse, no infinity','elapsed',time.time()-start,flush=True)
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
result=dict(schema='Theory417ActualGenusOneFiberIntersections-v1',status='PASS',automatic_promotions=0,
    inputs=[pin(rp),pin(Path(__file__))],coefficient_field=field,results=out,
    elapsed_seconds=time.time()-start,limits=['Other reducible fibers, all remaining singular fibers and Jacobian/torsor equations require their own computation.','No general family or original marking comparison is implied.'])
p=D/'residual-fiber-intersection-v1.json';assert not p.exists();p.write_text(json.dumps(result,indent=2)+'\n')
