"""Exact, guarded local metric constraints from the pinned Shipman source.

This is not an arbitrary-polynomial solver or an implementation of the source's
global constructibility/Galois claims. No approximate equality accepts a stop.
"""
from functools import lru_cache
import sympy as s

SOURCE_SHA256 = "0123d0bd13a9901edb68bde738e314bb5432e50d82225eef87b449f4362e378a"
BASELINE = "f6fd138c5"
HALF = s.Rational(1, 2)


def exact_real(value):
    value = s.sympify(value)
    if value.has(s.Float) or value.is_real is not True or value.is_finite is not True:
        raise ValueError("finite certified exact real input required")
    return value


def require_positive(value, label):
    if s.simplify(value).is_positive is not True:
        raise ValueError(label + " must be certified strictly positive")


def require_zero(value, label):
    if s.simplify(value) != 0:
        raise ValueError(label + " is not exactly zero")


def circle_parameters(R, rho, a, b):
    R, rho, a, b = map(exact_real, (R, rho, a, b))
    if R.is_nonnegative is not True:
        raise ValueError("nonnegative tangent radius required")
    require_positive(rho, "rho")
    require_positive(rho**2-a, "first squared radius")
    require_positive(rho**2-b, "second squared radius")
    return R, rho, a, b


def stop_polynomial(R, rho, a, b, variable=None):
    """Polynomial identity, also callable on symbolic parameters; no validity cast."""
    t = s.Symbol("s", real=True) if variable is None else variable
    R, rho, a, b = map(s.sympify, (R, rho, a, b))
    u, v = t-HALF, t+HALF
    A, B, q = u*u+R*R+a, v*v+R*R+b, u*v+R*R
    return s.Poly(s.expand((A*A*(v*v+R*R)+B*B*(u*u+R*R)
                           +2*R*A*B-4*rho*rho*q*q)/2), t)


def inverse_stop(R, rho, a, b, midpoint):
    """Unique lift on rho>0, positive-circle, q!=0 chart only."""
    R, rho, a, b = circle_parameters(R, rho, a, b)
    t = exact_real(midpoint)
    u, v, q = t-HALF, t+HALF, t*t-HALF**2+R*R
    if q.is_zero is not False:
        raise ValueError("singular or uncertified inverse chart q=0")
    require_zero(stop_polynomial(R, rho, a, b).eval(t), "stop polynomial")
    A, B = u*u+R*R+a, v*v+R*R+b
    X, Y = map(s.simplify, ((v*A+R*B)/(2*rho*q), (-R*A+u*B)/(2*rho*q)))
    require_zero(X*X+Y*Y-1, "unit direction")
    p = s.Matrix([u*X-R*Y, u*Y+R*X])
    p2 = s.Matrix([v*X-R*Y, v*Y+R*X])
    c1, c2 = s.Matrix([rho, 0]), s.Matrix([0, rho])
    require_zero((p-c1).dot(p-c1)-(rho*rho-a), "first circle")
    require_zero((p2-c2).dot(p2-c2)-(rho*rho-b), "second circle")
    require_zero((p2-p).dot(p2-p)-1, "mark spacing")
    return {"midpoint": t, "direction": s.Matrix([X, Y]), "marks": [p, p2],
            "q": q, "radii_squared": [rho*rho-a, rho*rho-b]}


@lru_cache(maxsize=1)
def symbolic_identities():
    """Independent symbolic reconstruction, including the off-stop derivative term."""
    t, R, rho, a, b, X, Y = s.symbols("s R rho a b X Y", real=True)
    u, v, q = t-HALF, t+HALF, t*t-HALF**2+R*R
    A, B = u*u+R*R+a, v*v+R*R+b
    phi = stop_polynomial(R, rho, a, b, t).as_expr()
    xi, yi = (v*A+R*B)/(2*rho*q), (-R*A+u*B)/(2*rho*q)
    F = s.Matrix([A-2*rho*(u*X-R*Y), B-2*rho*(R*X+v*Y), X*X+Y*Y-1])
    J = F.jacobian([X, Y, t])
    determinant = s.factor(J.det().subs({X: xi, Y: yi}))
    expected = 2*s.diff(phi, t)/q-4*phi*s.diff(q, t)/(q*q)
    norm_identity = s.factor(xi*xi+yi*yi-1-phi/(2*rho*rho*q*q))
    require_zero(norm_identity, "norm-elimination identity")
    require_zero(determinant-expected, "Jacobian identity")
    half = s.Poly(phi.subs(R, HALF), t)
    P, Q, S, T = [half.nth(i) for i in (4, 2, 1, 0)]
    require_zero(S*S-4*T*(Q-T), "half-radius coefficient relation")
    return {"norm_identity": norm_identity, "jacobian_identity": s.factor(determinant-expected),
            "jacobian_after_elimination": s.factor(expected),
            "half_radius_relation": s.factor(S*S-4*T*(Q-T)),
            "missing_degree_five": s.Poly(phi, t).nth(5),
            "missing_degree_three": s.Poly(phi, t).nth(3)}


def collision_packet(R, rho, a, b, midpoint, weights=(1, 1, 1)):
    lift = inverse_stop(R, rho, a, b, midpoint)
    R, rho, a, b = map(exact_real, (R, rho, a, b))
    t, X, Y = s.symbols("s X Y", real=True)
    u, v = t-HALF, t+HALF
    F = s.Matrix([u*u+R*R+a-2*rho*(u*X-R*Y),
                  v*v+R*R+b-2*rho*(R*X+v*Y), X*X+Y*Y-1])
    point = {t: lift["midpoint"], X: lift["direction"][0], Y: lift["direction"][1]}
    J = F.jacobian([X, Y, t]).subs(point).applyfunc(s.simplify)
    weights = tuple(map(exact_real, weights))
    if len(weights) != 3:
        raise ValueError("three constraint weights required")
    for w in weights:
        require_positive(w, "constraint weight")
    H = (J.T*s.diag(*weights)*J).applyfunc(s.simplify)
    derivative = s.simplify(stop_polynomial(R, rho, a, b, t).diff().eval(midpoint))
    require_zero(J.det()-2*derivative/lift["q"], "on-stop Jacobian")
    return {**lift, "jacobian": J, "weighted_energy_hessian": H,
            "jacobian_rank": J.rank(), "hessian_rank": H.rank(),
            "stop_derivative": derivative, "repeated_root": derivative == 0,
            "nonlinear_flex_claimed": False}


def half_radius_inverse(A, B, C, D, overall_sign=1):
    """Guarded inverse for an already-principal sextic; no global transport."""
    A, B, C, D = map(exact_real, (A, B, C, D))
    if overall_sign not in (-1, 1):
        raise ValueError("overall sign must be +1 or -1")
    require_positive(D, "constant coefficient D")
    require_positive(4*B*D-C*C, "scale denominator")
    k = s.simplify(4*D*D/(4*B*D-C*C))
    P, Q, S, T = A/k, B/k**2, C/k**s.Rational(5, 2), D/k**3
    plus, minus = s.simplify(Q+S), s.simplify(Q-S)
    if plus.is_nonnegative is not True or minus.is_nonnegative is not True:
        raise ValueError("real square-root branches not certified")
    product = s.simplify(2*T-Q)
    sign = s.sign(product)
    if sign not in (-1, 0, 1):
        raise ValueError("coefficient sign not certified")
    # If product vanishes one radicand vanishes; its sign is irrelevant.
    second_sign = 1 if sign == 0 else sign
    a = s.simplify(overall_sign*s.sqrt(plus)-HALF)
    b = s.simplify(overall_sign*second_sign*s.sqrt(minus)-HALF)
    rho2 = s.simplify((a+b+1-P)/2)
    require_positive(rho2, "rho squared")
    rho = s.sqrt(rho2)
    circle_parameters(HALF, rho, a, b)
    t = s.Symbol("s", real=True)
    desired = t**6+P*t**4+Q*t*t+S*t+T
    require_zero(stop_polynomial(HALF, rho, a, b, t).as_expr()-desired, "scaled sextic")
    return {"R": HALF, "rho": rho, "a": a, "b": b, "scale_squared": k,
            "scaled_coefficients": [s.simplify(c) for c in (P, Q, S, T)]}


def prepare_quintic(expression, variable, sigma=None):
    """Identity skip or supplied, verified quadratic Tschirnhaus branch.

    The branch selector is intentionally not automated. Distinct roots and
    invertibility in the quotient algebra are required, not inferred.
    """
    f = s.Poly(expression, variable)
    if f.degree() != 5 or f.LC() != 1:
        raise ValueError("monic quintic required")
    for c in f.all_coeffs():
        exact_real(c)
    if s.gcd(f, f.diff()).degree() != 0:
        raise ValueError("squarefree input required")
    t, y, sig = s.symbols("t Y sigma", real=True)
    center = f.nth(4)/5
    depressed = s.Poly(f.as_expr().subs(variable, t-center), t)
    p, q, r, c = [depressed.nth(i) for i in (3, 2, 1, 0)]
    cubic = 25*q*sig**3+(100*r-30*p*p)*sig**2+(125*c-65*p*q)*sig+2*p**3-10*p*r-25*q*q
    if q == 0:
        return {"mode": "already-principal-skip", "polynomial": depressed.as_expr().subs(t, y),
                "output_variable": y, "forward": variable+center, "recovery": y-center,
                "preparation_polynomial_not_required": cubic}
    if sigma is None:
        raise ValueError("a certified real preparation branch must be supplied")
    sigma = exact_real(sigma)
    require_zero(cubic.subs(sig, sigma), "preparation cubic")
    transform = t*t+sigma*t+2*p/5
    output = s.Poly(s.resultant(depressed.as_expr(), y-transform, t), y)
    require_zero(output.nth(4), "fourth coefficient")
    require_zero(output.nth(2), "second coefficient")
    if s.gcd(output, output.diff()).degree() != 0:
        raise ValueError("Tschirnhaus map not injective on the roots")
    columns = [s.Poly(s.rem(transform**i, depressed.as_expr(), t), t) for i in range(5)]
    matrix = s.Matrix([[col.nth(j) for col in columns] for j in range(5)])
    coefficients = matrix.inv()*s.Matrix([0, 1, 0, 0, 0])
    recovery = sum(coefficients[i]*y**i for i in range(5))-center
    return {"mode": "supplied-quadratic-branch", "polynomial": output.as_expr(),
            "output_variable": y, "forward": transform.subs(t, variable+center),
            "recovery": s.factor(recovery), "preparation_polynomial_not_required": None}


def signed_scale(target_coefficients, family_coefficients, scale):
    """Squared invariants forget S's sign: check all three actual coefficients."""
    P, Q, S = map(exact_real, target_coefficients)
    p, q, c = map(exact_real, family_coefficients)
    scale = exact_real(scale)
    if scale.is_zero is not False:
        raise ValueError("nonzero signed scale required")
    for residual, label in ((scale**2*p-P, "P scale"), (scale**4*q-Q, "Q scale"),
                            (scale**5*c-S, "signed S scale")):
        require_zero(residual, label)
    return scale


def quintic_family(U, V, R):
    """Finite real half-angle chart in the controlled 0<U-V<2 chamber."""
    U, V, R = map(exact_real, (U, V, R))
    require_positive(R, "tangent radius")
    D, W = U-V, U+V
    require_positive(D, "D")
    require_positive(2-D, "2-D")
    tau = D/(D-2)
    X = s.simplify(((tau*tau+tau-2)*W-2)/4)
    z, h = s.symbols("z h", real=True)
    q = 1+z*z
    normal, direction = s.Matrix([-2*z, 1-z*z])/q, s.Matrix([1-z*z, 2*z])/q
    marks = [R*normal+h*direction, R*normal+(h+1)*direction]
    centers = [s.Matrix([X+U, -R]), s.Matrix([X+1+V, -R])]
    radii = [U*U+4*R*R, V*V+4*R*R]
    equations = [s.factor((p-c).dot(p-c)-r) for p, c, r in zip(marks, centers, radii)]
    difference = s.factor(equations[1]-equations[0])
    linear = s.factor(s.diff(difference, h))
    require_zero(linear-2*(D+(2-D)*z*z)/q, "h elimination coefficient")
    lift_h = s.factor(-difference.subs(h, 0)/linear)
    residual = s.factor(equations[0].subs(h, lift_h))
    numerator, denominator = s.fraction(residual)
    quotient, remainder = s.div(numerator, z, z)
    require_zero(remainder, "designed stop factor")
    polynomial = s.Poly(quotient, z)
    if polynomial.degree() != 5:
        raise ValueError("degenerate residual quintic")
    polynomial = polynomial.monic()
    require_zero(polynomial.nth(4), "quintic fourth coefficient")
    require_zero(polynomial.nth(2), "quintic second coefficient")
    return {"U": U, "V": V, "R": R, "D": D, "X": X, "variable": z,
            "h": lift_h, "polynomial": polynomial.as_expr(),
            "coefficients": [polynomial.nth(i) for i in (3, 1, 0)],
            "residual": residual, "residual_denominator": denominator,
            "finite_real_elimination_coefficient": 2*(D+(2-D)*z*z),
            "marks": [p.subs(h, lift_h) for p in marks], "centers": centers,
            "radii_squared": radii, "direction": direction}


def quintic_lift(family, root, allow_designed=False):
    root = exact_real(root)
    z = family["variable"]
    if root == 0 and allow_designed:
        pass
    else:
        require_zero(family["polynomial"].subs(z, root), "residual quintic")
    marks = [p.subs(z, root).applyfunc(s.simplify) for p in family["marks"]]
    for p, c, r in zip(marks, family["centers"], family["radii_squared"]):
        require_zero((p-c).dot(p-c)-r, "lifted quintic circle")
    require_zero((marks[1]-marks[0]).dot(marks[1]-marks[0])-1, "unit marks")
    return {"root": root, "marks": marks, "h": s.simplify(family["h"].subs(z, root)),
            "designed_stop": root == 0}


def evidence():
    identities = symbolic_identities()
    collision = collision_packet(HALF, 1, HALF, -3*HALF, 1)
    regular = collision_packet(HALF, 1, -s.Rational(7, 10), HALF, 1)
    x = s.Symbol("x", real=True)
    normal = prepare_quintic(x**5+x**3+x/4+s.Rational(1, 100), x)
    family = quintic_family(HALF, -s.Rational(1, 4), HALF)
    family_at_root_one = quintic_family(HALF, -s.Rational(1, 4), (3+4*s.sqrt(3458))/1175)
    return {"schema": "Theory299MetricConstraints-v1", "source_sha256": SOURCE_SHA256,
            "baseline": BASELINE, "automatic_promotions": 0,
            "symbolic_identities": identities, "regular_stop": regular,
            "isolated_collision": collision, "collision_polynomial": "s^2*(s^2-1)^2",
            "singular_real_control": {"R": "1/2", "rho": "1/2", "a": "0", "b": "-1",
                "midpoint": "0", "directions": [[-1, 0], [0, -1]], "inverse_chart_rejected": True},
            "singular_extraneous_control": {"R": "1/2", "rho": "1/2", "a": "6/25", "b": "-31/25",
                "midpoint": "0", "radii_squared": ["1/100", "149/100"],
                "direction_sum": "-37/25", "minimal_squared_norm": "1369/1250", "real_lift": False},
            "normal_form_skip": normal, "normal_form_raw_discriminant": "-135/16",
            "quintic_rational_family": {k: family[k] for k in ("U", "V", "R", "D", "X", "polynomial", "coefficients", "h")},
            "quintic_exact_nontrivial_lift": quintic_lift(family_at_root_one, 1),
            "authority": "written local proofs and exact symbolic reconstruction; not global source claims",
            "deferred": ["universal quintic parameter selection", "global sextic transport", "Galois characterization",
                         "geometric cell metric gluing", "free-parameter condition-number optimization"]}


def jsonable(value):
    if isinstance(value, s.MatrixBase):
        return [[str(v) for v in row] for row in value.tolist()]
    if isinstance(value, s.Basic):
        return str(value)
    if isinstance(value, dict):
        return {str(k): jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [jsonable(v) for v in value]
    return value


if __name__ == "__main__":
    import json
    print(json.dumps(jsonable(evidence()), indent=2, sort_keys=True))
