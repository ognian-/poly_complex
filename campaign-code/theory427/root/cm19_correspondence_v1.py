"""Actual quotient differentials and real-cyclotomic correspondence; Sage."""
from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent
def dickson(R,x,m):
    a,b=R(2),x
    if m==0:return a
    for k in range(2,m+1):a,b=b,x*b-a
    return b
def probe(m):
    assert m in [3,5,7,11,19], 'Only specified odd prime receivers are supported'
    g=(m-1)//2
    E=CyclotomicField(m);zeta=E.gen();alpha=zeta+1/zeta
    Q=PolynomialRing(QQ,'x');psi=Q(alpha.minpoly())
    F=NumberField(psi,'a');a=F.gen()
    R=PolynomialRing(F,names=('Z','V'));Z,V=R.gens()
    P=V**2-a*Z*V+Z**2+a*a-4
    diff=dickson(R,V,m)-dickson(R,Z,m)
    assert R.ideal(P).reduce(diff)==0
    L=LaurentPolynomialRing(E,'z');z=L.gen()
    ZZ=z+1/z
    # Exact model change and smooth quotient: w^2=z^(2m)+6z^m+1,
    # pi=(Z=z+z^-1, W=(z-1)w/z^(g+1)).
    H=(ZZ-2)*(dickson(L,ZZ,m)+6)
    assert (z-1)**2*(z**(2*m)+6*z**m+1)/z**(2*g+2)==H
    # Pullbacks of actual quotient basis Z^i dZ/W, not an abstract eigenbasis.
    polynomials=[ZZ**i*(z+1)*z**(g-1) for i in range(g)]
    B=matrix(E,[[p[j] for j in range(2*g)] for p in polynomials])
    assert B.rank()==g
    I=matrix(E,2*g,2*g,lambda i,j:1 if i+j==2*g-1 else 0)
    Rho=diagonal_matrix(E,[zeta**(j+1) for j in range(2*g)])
    assert B*I==B and I*Rho*I==Rho.inverse()
    assert B*Rho*(1-I)!=0 # deck alone does not descend
    # Pullback of T=norm_pi rho pull_pi is (1+iota)rho on invariant forms.
    image=B*Rho*(1+I)
    assert image==B*(Rho+Rho.inverse())
    T=B.transpose().solve_right(image.transpose()).transpose()
    assert T*B==image and T.charpoly()==psi and T.minpoly()==psi
    assert T.det()!=0
    assert psi[0] in [-1,1]
    inverse_polynomial=-(psi-psi[0])//Q.gen()/psi[0]
    assert inverse_polynomial(T)*T==1
    # Field membership of every literal differential-matrix coefficient.
    emb=F.hom([alpha],E)
    power_columns=matrix(QQ,[list((alpha**k).vector()) for k in range(g)]).transpose()
    coeffs=[]
    for u in T.list():
        scalars=power_columns.solve_right(vector(QQ,u.vector()))
        v=sum(F(scalars[k])*a**k for k in range(g))
        assert emb(v)==u;coeffs.append(str(v))
    # Swapped correspondence gives rho^-1 and exactly the same endomorphism.
    assert B*Rho.inverse()*(1+I)==image
    # 1/2 averaging is the wrong normalization of the actual norm.
    assert (T/2).charpoly()!=psi
    return dict(m=m,genus=g,real_field_polynomial=str(psi),
        actual_quotient_differential_basis=[f'Z^{i} dZ/W' for i in range(g)],
        pullback_polynomials=[str(p) for p in polynomials],
        action_matrix_over_real_field=[coeffs[i*g:(i+1)*g] for i in range(g)],
        rank=int(T.rank()),determinant=str(T.det()),
        inverse_endomorphism_polynomial=str(inverse_polynomial),
        correspondence_quadratic=str(P),exact_factor_identity=True,
        exact_pull_push_identity=True,rosati_dual_same_action=True,
        wrong_half_norm_rejected=True,deck_alone_fails_descent=True)
if __name__=='__main__':
    if len(sys.argv)>2 or (len(sys.argv)==2 and sys.argv[1] not in ['3','5','7','11','19']):
        print(json.dumps(dict(status='GUARDED-REFUSAL',reason='Supported odd prime literal required',automatic_promotions=0)));sys.exit(2)
    ms=[int(sys.argv[1])] if len(sys.argv)==2 else [5,7,19]
    rows=[probe(m) for m in ms]
    out=dict(schema='Theory427CM19RealCorrespondence-v1',status='PASS',rows=rows,
        authority='Exact algebraic map/differential identities plus separate written Jacobian argument.',
        coefficient_guard='Correspondence is defined over Q(zeta_m+zeta_m^-1); no Q-descent asserted.',
        remaining='Full imaginary CM/type, original markedH1/CH2, and integral lattice/polarization matrices remain.',
        native_composable=False,automatic_promotions=0)
    print(json.dumps(out,indent=2))
