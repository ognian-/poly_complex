"""Independent algebra and explicit point enumeration; no root checker imports."""
from sage.all import QQ, PolynomialRing
from pathlib import Path
import itertools
import json

HERE = Path(__file__).resolve().parent


def algebra():
    ring = PolynomialRing(QQ, names=('A', 'B', 'x', 'y'))
    A, B, x, y = ring.gens()
    field = ring.fraction_field()
    ideal = ring.ideal(y*y + A*x*y + B*y - x*x*x)
    tau = lambda X, Y: (-B*Y/X**2, -B**2*Y/X**3)
    X, Y = field(x), field(y)
    for _ in range(3):
        X, Y = tau(X, Y)
    assert ideal.reduce((X-x).numerator()) == 0
    assert ideal.reduce((Y-y).numerator()) == 0
    X, Y = tau(field(x), field(y))
    assert ideal.reduce((Y*Y+A*X*Y+B*Y-X**3).numerator()) == 0
    triple = [field(y/x), field(B/x), field(-x*x/y)]
    assert ideal.reduce((sum(triple)+A).numerator()) == 0
    assert triple[0]*triple[1]*triple[2] == -B
    image = [Y/X, B/X, -X*X/Y]
    assert all(ideal.reduce((image[i]-triple[(i+1)%3]).numerator()) == 0 for i in range(3))
    inverse_y = -y-A*x-B
    assert ideal.reduce((field(inverse_y/x)-triple[2]).numerator()) == 0

    ring = PolynomialRing(QQ, names=('r', 's', 't', 'u', 'w'))
    r, s, t, u, w = ring.gens()
    left, right = [r,s,-r-s], [t,u,-t-u]
    b, c = -r*r-r*s-s*s, r*s*(r+s)
    v, d = -t*t-t*u-u*u, t*u*(t+u)
    actual = ring.one()
    for permutation in itertools.permutations(range(3)):
        actual *= w-sum(left[i]*right[permutation[i]] for i in range(3))
    expected = (w**3-3*b*v*w-QQ(27)/2*c*d)**2-(-4*b**3-27*c*c)*(-4*v**3-27*d*d)/4
    assert actual == expected
    wrong = (w**3-3*b*v*w+QQ(27)/2*c*d)**2-(-4*b**3-27*c*c)*(-4*v**3-27*d*d)/4
    assert actual != wrong

    ring = PolynomialRing(QQ, names=('a', 'z', 'xi', 'W', 'eta'))
    a,z,xi,W,eta = ring.gens()
    D = a*a-1
    u = D*z**3+1+a*a
    dd = u*u-4*a*a
    # Clear denominators before independent source-equation reduction.
    source = ring.ideal(D*W**2-D*z**6-2*(a*a+1)*z**3-D, eta**2-1+xi**3)
    xx, yy = -dd*z*z*xi, -dd*D*z**3*W*eta
    assert source.reduce(yy**2-xx**3-dd**3*z**6) == 0
    assert source.reduce(yy**2-xx**3+dd**3*z**6) != 0
    assert source.reduce(dd-D*D*W*W) == 0
    return dict(translation_order_three=True, translation_preserves_curve=True,
        ordered_triple_cycles=True, inversion_transposes_outer_entries=True,
        universal_six_pairing_resolvent=True, reversed_resolvent_sign_rejected=True,
        radical_free_twist_map=True, reversed_twist_sign_rejected=True,
        direct_differential_factor='3*z/W', quotient_generation='written argument; not asserted by polynomial identities')


def curve_points(p, polynomial):
    points = [(x,y) for x in range(p) for y in range(p) if (y*y-polynomial(x))%p == 0]
    return len(points)+1, 1+sum(polynomial(x)%p == 0 for x in range(p))


def finite_instance(p, a):
    D = (a*a-1)%p
    inverse = pow(D,-1,p)
    Eplus = lambda x: x**3+9*x*x-24*x*inverse+16*inverse**2
    Eminus = lambda x: 1-x**3
    plus, plus2 = curve_points(p,Eplus)
    minus, minus2 = curve_points(p,Eminus)
    # Count the quadratic twists directly instead of deriving their traces.
    nonsquare = next(n for n in range(1,p) if not any(y*y%p == n for y in range(p)))
    plus_tw, _ = curve_points(p,lambda x:nonsquare*Eplus(x))
    minus_tw, _ = curve_points(p,lambda x:nonsquare*Eminus(x))
    kummer = (plus*minus+plus_tw*minus_tw)//2+p*plus2*minus2
    result = dict(prime=p,parameter=a,Eplus_points=plus,Eminus_points=minus,
        Eplus_twist_points=plus_tw,Eminus_twist_points=minus_tw,
        rational_2torsion=plus2*minus2,Kummer_points=kummer)
    for name,c in [('Y',-1),('Ytw',inverse**2)]:
        singular = {(2*a)%p,(-2*a)%p,(1+a*a)%p}
        ordinary = []
        for u in range(p):
            if u not in singular:
                coefficient = c*(u*u-4*a*a)**3*(u-1-a*a)**2
                count,_ = curve_points(p,lambda x:x**3+coefficient)
                ordinary.append(dict(place=u,points=count))
        exceptional = []
        for origin in [(2*a)%p,(-2*a)%p]:
            leading = c*(2*origin)**3*(origin-1-a*a)**2
            roots = [x for x in range(p) if (x**3+leading)%p == 0]
            # Relative D4 resolution: central, proper transform, and each
            # rational A1 exceptional component; intersection graph is a tree.
            n = 2+len(roots)
            exceptional.append(dict(place=origin,type='I0*',roots=roots,points=n*(p+1)-(n-1)))
        split = any(y*y%p == c%p for y in range(p))
        exceptional.append(dict(place=(1+a*a)%p,type='IV',points=3*(p+1)-2 if split else p+1))
        exceptional.append(dict(place='infinity',type='IV*',points=7*(p+1)-6 if split else 3*(p+1)-2))
        result[name] = dict(ordinary_fibres=ordinary,exceptional_fibres=exceptional,
            total=sum(x['points'] for x in ordinary+exceptional))
    return result


if __name__ == '__main__':
    values = [finite_instance(p,a) for p,a in [(5,2),(5,3),(7,2),(7,3),(11,2),(13,2),(17,4)]]
    assert values[0]['Y']['total'] == values[0]['Ytw']['total'] == 96
    assert values[0]['Kummer_points'] == 56
    result = dict(schema='Theory440IndependentK3Reconstruction-v1',algebra=algebra(),
        finite_instances=values,root_checker_imported=False,
        finite_counts_prove_arithmetic_isomorphism=False,automatic_promotions=0)
    output = HERE/'independent-reconstruction-v1.json'
    raw = json.dumps(result,indent=2,sort_keys=True)+'\n'
    if output.exists() and output.read_text()!=raw:
        raise ValueError('Choose a new result version')
    output.write_text(raw)
    print(json.dumps(dict(symbolic_checks='PASS',finite_instances=len(values),p5=dict(Y=96,Ytw=96,Kummer=56))))
