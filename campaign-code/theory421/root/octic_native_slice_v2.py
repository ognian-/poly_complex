"""Branch-sensitive actual octic native-surface/elliptic comparison.

Exact rational maps and degree/phase arithmetic. The accompanying proof
justifies compact boundary removal and the interpretation as intersections.
"""
from sage.all import CyclotomicField, PolynomialRing, FunctionField, matrix, QQ
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
K0=CyclotomicField(8); zeta0=K0.gen(); I0=zeta0**2; omega0=zeta0+zeta0**3
lambda0=omega0-2
assert lambda0*lambda0.conjugate()==6
branches=[]
for tau in [1,-1]:
    P=PolynomialRing(K0,'d'); d=P.gen()
    R=K0.extension(d*d-(1+tau*I0),'d'); d=R.gen()
    K=R.absolute_field('q'); toK=K.structure()[1]
    d=toK(d); I=toK(R(I0)); omega=toK(R(omega0)); zeta=toK(R(zeta0))
    F=FunctionField(K,'x'); x=F.gen()
    P=PolynomialRing(F,'y'); y=P.gen()
    C=F.extension(y**8+x**8-1,'y'); y=C.gen(); x=C(x); der=C.derivation()
    X=x**4; Y=y**4; H=X+I*Y
    fx=2*x*x*(2*X+d**4*Y)/(d*d*y*y)
    fy=4*x*(1+d*d*x*x*y*y)*(2*X+d**4*Y)/(d**3*y**3)
    assert fy*fy==fx**3+8*fx*fx+8*fx
    assert y**7*der(fx)/fy==d-d**3*x*x*y*y
    for sigma in [1,-1]:
        rows=[]
        for h in range(4):
            k=1/(sigma*omega*zeta**(2*h))
            gx=I*(2-I*d**4*H**2)/(2*d*d*k*k*x*x*y*y*H**2)
            gy=I*(1+d*d*k*k/(x*x*y*y))*(2-I*d**4*H**2)/(d**3*k**3*x*y*H**2)
            assert gy*gy==gx**3+8*gx*gx+8*gx
            differential=y**7*der(gx)/gy
            a=K(differential.list()[0]); b=K(differential.list()[2]/F.gen()**2)
            assert differential==a+b*x*x*y*y
            phases=[(u,v) for u in range(8) for v in range(8)
                    if a==d*zeta**u and b==-d**3*zeta**v]
            assert len(phases)==1
            u,v=phases[0]
            degree=8*sum((lambda0-zeta0**n)*(lambda0.conjugate()-zeta0**(-n)) for n in (u,v))
            assert degree in QQ and degree>0
            degree=int(degree)
            mixed=8*degree-8*(96+16)
            rows.append(dict(h=h,phase_v1=u,phase_v3=v,degree_alpha_f_minus_g=degree,
                             R_projection_degree=8,D_mixed_pairing=mixed))
        ca=(rows[0]['D_mixed_pairing']-rows[2]['D_mixed_pairing'])//2
        c1a=(rows[1]['D_mixed_pairing']-rows[3]['D_mixed_pairing'])//2
        assert ca in [-256,256] and c1a in [-256,256]
        eps=ca//256; eta=-c1a//256
        M=8*matrix(QQ,[[eps,-eta],[eta,eps]])
        assert M.transpose()*M==128*matrix.identity(QQ,2)
        assert M*matrix(QQ,[[eps,eta],[-eta,eps]])/16==matrix.identity(QQ,2)
        branches.append(dict(a_squared=f'{sigma}*(zeta8+zeta8^3)',d_squared=f'1+({tau})*i',
            sigma=sigma,tau=tau,rows=rows,pairing_C0_A=ca,pairing_C1_A=c1a,
            epsilon=eps,eta=eta,comparison_M=[list(map(int,row)) for row in M.rows()],
            inverse_M=[list(map(str,row)) for row in M.inverse().rows()],
            v0_coefficients=[str(QQ(eps)/16),str(-QQ(eta)/16)],
            v1_coefficients=[str(QQ(eta)/16),str(QQ(eps)/16)]))

# Exact native-slice equations, independent of the elliptic degree argument.
P=PolynomialRing(K0,['X','Y','U','V']); X,Y,U,V=P.gens()
ideal=P.ideal([X*X+Y*Y-1,U*U+V*V-1,4*X*Y*U*V-1,
              U+I0*V-2*X*U*(X+I0*Y)])
assert ideal.reduce(V+I0*(X+I0*Y)**2*U)==0
assert ideal.reduce(4*X*Y*(X+I0*Y)**2*U**2-I0)==0

def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory421OcticOrientedNativeComparison-v2',automatic_promotions=0,
    status='EXACT-BRANCH-SENSITIVE-NATIVE-MAPS-AND-PAIRING-ARITHMETIC',branches=branches,
    actual_receiver='Original Fermat octic, original projected nativeA/B and actual418-420 signed equation cycles C0/C1 on the k1 branch.',
    branch_boundary='Both a^2 signs and both d^2=1+/-i choices retained; d->-d does not change the graph divisor. A particular marked branch must be declared.',
    inputs=[pin(__file__),pin('campaign-code/theory420/root/octic-gram-marking-derivation-v2.md'),
        pin('campaign-code/theory419/root/octic/exceptional-transfer-derivation-v1.md'),
        pin('campaign-code/theory418/root/octic/exact-moving-cycle-derivation-v1.md')],
    proof_required='Compact correspondence restriction and vertical/horizontal boundary exclusion in the accompanying derivation; finite arithmetic alone is not a geometric intersection proof.',
    hostile_controls=['Omitting the degree8 covering changes both marked intersections by a factor8.',
        'Dropping a^2 or d^2 branch changes a chosen matrix; unsigned Gram cannot select it.',
        'Raw effective D has bidegrees96,16; use its mixed component before discarding vertical boundary corrections.',
        'Intersection coefficients are cohomological, not a Chow relation or an integral saturation theorem.'],
    remaining=['Independent proof review of compact boundary argument.',
        'Original24 integral/Pham marking, denominator saturation, bad fibers and Chow/family descent remain separate.'])
path=D/'octic-native-slice-output-v2.json';assert not path.exists()
path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=out['status'],branches=[{k:r[k] for k in ['sigma','tau','comparison_M']}for r in branches])))
