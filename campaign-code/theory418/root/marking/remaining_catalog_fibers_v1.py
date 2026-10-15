"""Actual three additional two-component fibers in the fixed K3 pencil."""
from sage.all import *
from sage.rings.qqbar import number_field_elements_from_algebraics
from pathlib import Path
from hashlib import sha256
import json,time

P=Path(__file__).parent;start=time.time()
cp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
cat=json.loads(Path(cp).read_text())['generators']
R=PolynomialRing(QQbar,names=('t','u','z','V'));t,u,z,V=R.gens()
PR=PolynomialRing(QQ,'w');w=PR.gen()
root_cache={}
def curve(i):
    d=cat[i]['coefficient_field'];pol=d['g_polynomial']
    if pol not in root_cache:
        roots=PR(pol).roots(QQbar,multiplicities=False)
        root_cache[pol]=sorted(roots,key=lambda a:(a.real(),a.imag()))
    g=root_cache[pol][d['g_root_index']]
    assert d['c_equation']=='c³-g²'
    c=(g*g).nth_root(3)
    env=dict(g=g,c=c,ii=QQbar.zeta(4),i=QQbar.zeta(4),zz3=QQbar.zeta(3),zeta3=QQbar.zeta(3),rt2=QQbar(2).sqrt(),t=t,u=u,z=z,V=V)
    q=R(sage_eval(cat[i]['ideal_generators'][0],locals=env))
    B=V-R(sage_eval(cat[i]['ideal_generators'][1],locals=env))
    return q,B
rows=[]
for left,right in [(49,65),(54,72),(69,80)]:
    q,B=curve(left);r,C=curve(right)
    pols=[q,r,B,C];coeffs=[a for p in pols for a in p.coefficients()]
    print('constructing exact common field',left,right,'coefficients',len(coeffs),'elapsed',time.time()-start,flush=True)
    K,vals,embedding=number_field_elements_from_algebraics(coeffs,minimal=True)
    RR=PolynomialRing(K,names=('t','u','z','V'));tt,uu,zz,VV=RR.gens();offset=0;new=[]
    for p in pols:
        terms=list(p.dict().items());n=len(terms)
        # Use the same coefficient order explicitly, independent of dict order.
        mapping={a:vals[offset+j]for j,a in enumerate(p.coefficients())}
        new.append(RR({ex:mapping[a]for ex,a in terms}));offset+=n
    q,r,B,C=new
    A=PolynomialRing(K,names=('T','U'),order='lex');T,U=A.gens()
    dehom=RR.hom([T,U,A(1),A(0)],A)
    pols2=[dehom(q),dehom(r),dehom(B-C)];I=A.ideal(pols2)
    gb=I.groebner_basis();length=I.vector_space_dimension()
    jac=pols2[0].derivative(T)*pols2[1].derivative(U)-pols2[0].derivative(U)*pols2[1].derivative(T)
    transverse=(I+A.ideal(jac)).is_one()
    away=(I+A.ideal(dehom(B))).is_one()
    Z=PolynomialRing(K,'v');v=Z.gen();inf=RR.hom([Z(1),v,Z(0),Z(0)],Z)
    infg=gcd([inf(p)for p in [q,r,B-C]])
    missing=[p(t=0,u=1,z=0,V=0)for p in [q,r,B-C]]
    assert length==2 and transverse and away and infg.degree()==0 and any(a!=0 for a in missing)
    rows.append(dict(curves=[left,right],common_field_degree=int(K.degree()),
        field_polynomial=str(K.polynomial()),affine_intersection_length=int(length),
        jacobian_unit=True,branch_value_unit=True,infinity_excluded=True,
        fiber_type='I2',multiplicities=[1,1],retained_complex_embedding=True))
    print('PASS actual I2',left,right,'fielddegree',K.degree(),'elapsed',time.time()-start,flush=True)
def pin(p):
    b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory418RemainingCatalogPencilFibers-v1',status='PASS',automatic_promotions=0,
    inputs=[pin(cp),pin('campaign-code/theory416/root/marking/genus-one-pencil-output-v2.json')],
    results=rows,total_now_identified_I2_fibers=5,
    residual_euler_characteristic=14,
    guard='Five distinct primitive fibers in the same named index2 pencil; remaining Euler14 is not a count or classification of the other singular fibers. Exact fiber parameters and Jacobian/torsor equations remain.',
    elapsed_seconds=time.time()-start)
(P/'remaining-catalog-fibers-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
