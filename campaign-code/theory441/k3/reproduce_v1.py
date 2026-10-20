"""Exact finite and symbolic checks accompanying the K3 paper.

Run with Sage's Python. This checks identities, not Torelli, good reduction,
analytic theta functions, novelty, or algebraicity from numerical periods.
No repository mutation occurs; the receipt is written to stdout.
"""
import json
from itertools import permutations
from sage.all import QQ, ZZ, PolynomialRing, matrix, vector, prod


def finite_case(p, a):
    if p != 5 or a != 2:
        raise ValueError("This paper check is the stated a=2,p=5 case only.")
    D = (a*a-1) % p
    invD = pow(D, -1, p)
    e1 = lambda x: (x**3+9*x*x-24*x*invD+16*invD**2) % p
    e2 = lambda x: (1-x**3) % p
    def points(f):
        return 1+sum(y*y % p == f(x) for x in range(p) for y in range(p))
    n1, n2 = points(e1), points(e2)
    two = (1+sum(e1(x) == 0 for x in range(p))) * (1+sum(e2(x) == 0 for x in range(p)))
    # Rybakov's formula; with both traces zero the twist product also has36.
    assert n1 == n2 == p+1
    kummer = (n1*n2+n1*n2)//2+p*two
    nonsingular = []
    singular = []
    for u in range(p):
        if (u*u-4*a*a)*(u-1-a*a) % p:
            f = lambda x: (x**3-(u*u-4*a*a)**3*(u-1-a*a)**2) % p
            nonsingular.append(points(f))
        else:
            singular.append(u)
    # The classification and good-reduction proof in the paper is essential
    # to these component corrections. No model is inferred from a point sum.
    d4 = []
    for r in (2*a % p, -2*a % p):
        b3 = -(2*r)**3*(r-1-a*a)**2 % p
        roots = sum((x**3+b3) % p == 0 for x in range(p))
        d4.append(1+p*(2+roots))
    assert pow(p-1, (p-1)//2, p) == 1  # split IV/IV* leading unit -1
    iv, ivstar = 3*(p+1)-2, 7*(p+1)-6
    y = sum(nonsingular)+sum(d4)+iv+ivstar
    assert (kummer, y) == (56, 96)
    return dict(p=p, a=a, elliptic_points=[n1,n2], rational_two_torsion=two,
                I0star=d4, IV=iv, IVstar=ivstar, smooth_fibres=nonsingular,
                Kummer_points=kummer, Y_points=y, Ytw_points=y)


def symbolic():
    R = PolynomialRing(QQ, names=("r","s","t","v","W"))
    r,s,t,v,W = R.gens()
    first, second = (r,s,-r-s), (t,v,-t-v)
    b = sum(first[i]*first[j] for i in range(3) for j in range(i+1,3))
    c = -prod(first)
    B = sum(second[i]*second[j] for i in range(3) for j in range(i+1,3))
    C = -prod(second)
    actual = prod(W-sum(first[i]*second[j] for i,j in enumerate(p))
                  for p in permutations(range(3)))
    formula = (W**3-3*b*B*W-QQ(27)/2*c*C)**2-(-4*b**3-27*c**2)*(-4*B**3-27*C**2)/4
    assert actual == formula
    assert actual != (W**3+3*b*B*W-QQ(27)/2*c*C)**2-(-4*b**3-27*c**2)*(-4*B**3-27*C**2)/4

    R = PolynomialRing(QQ, names=("a","z","xi","w","eta"))
    a,z,xi,w,eta = R.gens()
    F = R.fraction_field()
    D = a*a-1
    ideal = R.ideal(D*w*w-D*(z**6+1)-2*(1+a*a)*z**3, eta*eta-1+xi**3)
    u = D*z**3+1+a*a
    d = u*u-4*a*a
    xp, yp = -d*z*z*xi, -d*D*z**3*w*eta
    residual = F(yp*yp-xp**3-d**3*(u-1-a*a)**2/D**2)
    assert ideal.reduce(residual.numerator()) == 0
    hostile = F(yp*yp-xp**3+d**3*(u-1-a*a)**2/D**2)
    assert ideal.reduce(hostile.numerator()) != 0
    division = F((z-4)**3+12*(z-4)**2-48*(z-4)/D+64/D**2)
    depressed = F(z**3-48*a*a*z/D+64*a*a*(2*a*a-1)/D**2)
    assert division == depressed

    tau = matrix(ZZ, [[0,-1],[1,-1]])
    kappa = matrix(ZZ, [[0,1],[1,0]])
    pp, pm = vector(ZZ,[1,1]), vector(ZZ,[1,-1])
    assert kappa*tau*kappa == tau.inverse()
    assert tau*tau+tau+matrix.identity(ZZ,2) == 0
    assert pp*tau*pp == -1
    phi, adjoint = pm*tau*pp, pp*tau.inverse()*pm
    assert phi*adjoint == 3
    return dict(universal_sextic=True, wrong_resolvent_sign_rejected=True,
                actual_twist_map=True, wrong_twist_sign_rejected=True,
                depressed_division_cubic=True,
                dihedral_elliptic_isogeny_norm=int(phi*adjoint))


def main():
    output = dict(schema="Theory441K3PaperReproduction-v1",
                  symbolic=symbolic(), finite=finite_case(5,2),
                  automatic_promotions=0,
                  authority="Exact identities and the specified finite count; geometric arguments remain written.")
    print(json.dumps(output,indent=2))


if __name__ == "__main__":
    main()
