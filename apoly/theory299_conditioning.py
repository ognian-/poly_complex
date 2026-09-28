"""Bounded, fixed-target conditioning probe; exact guards, numerical responses.

The formulas are independently transcribed from Shipman, September2026,
page9, Theorem6. This does not implement universal parameter selection.
"""
from fractions import Fraction
from functools import lru_cache
import json

import mpmath as mp
import sympy as s

SOURCE_SHA256 = "0123d0bd13a9901edb68bde738e314bb5432e50d82225eef87b449f4362e378a"
MUS = (1, 2, 4, 8, 16)
J_TARGET, K_TARGET = s.Rational(1, 4), -s.Rational(5, 2)
P_TARGET, Q_TARGET, S_TARGET = -s.Rational(1, 2), s.Rational(1, 16), s.sqrt(5)/8


def exact_formulas(mu):
    if type(mu) is not int or mu <= 0:
        raise ValueError("positive exact integer mu required by this bounded lane")
    t = s.Symbol("tau", real=True)
    m = s.Integer(mu)
    A, B = 3*m+2+J_TARGET/m, 2*m+1
    c = K_TARGET+4*m**3*A*B
    d = -2*K_TARGET+4*m**3*(A*A+B*B)
    delta = (J_TARGET*t**4+m*(t**5+2*t**4-t**3+t)
             +m*m*(2*t**5+2*t**4-2*t**3+2*t*t+2*t-1))
    R2 = -t*t*(t+1)**2*(J_TARGET+2*m*m*t+3*m*m+m*t+2*m)/(4*delta)
    W2 = 4*t*(J_TARGET*t+3*m*m*t+2*m*m+2*m*t+m)/((t-1)**2*delta)
    return {"variable": t, "quadratic": s.Poly(c*t*t+d*t+c, t),
            "c": c, "d": d, "D": 2*t/(t-1), "R_squared": R2, "W_squared": W2}


def _fraction(value):
    value = s.Rational(value)
    return Fraction(int(value.p), int(value.q))


def _add(a, b):
    return a[0]+b[0], a[1]+b[1]


def _multiply(a, b):
    values = [x*y for x in a for y in b]
    return min(values), max(values)


def _divide(a, b):
    if b[0] <= 0 <= b[1]:
        raise ValueError("interval denominator may vanish")
    return _multiply(a, (1/b[1], 1/b[0]))


def _polynomial_interval(expression, variable, interval):
    answer = (Fraction(0), Fraction(0))
    for coefficient in s.Poly(expression, variable).all_coeffs():
        q = _fraction(coefficient)
        answer = _add(_multiply(answer, interval), (q, q))
    return answer


def rational_function_interval(expression, variable, interval):
    numerator, denominator = s.cancel(expression).as_numer_denom()
    return _divide(_polynomial_interval(numerator, variable, interval),
                   _polynomial_interval(denominator, variable, interval))


def _outer_decimal_interval(interval, places=24):
    scale = 10**places
    lo, hi = interval
    floor = lambda q: q.numerator//q.denominator
    low = Fraction(floor(lo*scale), scale)
    high = Fraction(-floor(-hi*scale), scale)
    return [str(low), str(high)]


@lru_cache(maxsize=None)
def exact_validity(mu):
    row = exact_formulas(mu)
    intervals = row["quadratic"].intervals(eps=s.Rational(1, 10**65))
    selected = [tuple(map(_fraction, interval)) for interval, multiplicity in intervals
                if -1 < interval[0] <= interval[1] < 0 and multiplicity == 1]
    if len(selected) != 1:
        raise ValueError("unique small negative real tau branch not certified")
    interval = selected[0]
    bounds = {name: rational_function_interval(row[name], row["variable"], interval)
              for name in ("D", "R_squared", "W_squared")}
    if not (bounds["D"][0] > 0 and bounds["D"][1] < 2
            and bounds["R_squared"][0] > 0 and bounds["W_squared"][0] > 0):
        raise ValueError("exact realization chamber not certified")
    return {"mu": mu, "tau_quadratic": [str(c) for c in row["quadratic"].all_coeffs()],
            "tau_branch": "the unique root in (-1,0)",
            "certified_tau_interval": _outer_decimal_interval(interval),
            "certified_rational_bounds": {name: _outer_decimal_interval(bound) for name, bound in bounds.items()},
            "strict_positive_R_squared_W_squared_and_0_lt_D_lt_2": True}


@lru_cache(maxsize=1)
def elimination_coefficients():
    """Derive a degree-six polynomial from the actual two circle equations.

    If h=N/L and q=1+z^2, G=q*L^2*F1. No Taylor fit is used.
    """
    D, W, R, z = s.symbols("D W R z")
    X = (3*D-4)*W/(2*(D-2)**2)-s.Rational(1, 2)
    U, V = (D+W)/2, (W-D)/2
    c1, c2 = X+U, X+1+V
    q, L = 1+z*z, D+(2-D)*z*z
    A = 1+c2*c2-V*V-c1*c1+U*U
    N = -(q*A-2*c2*(1-z*z)+4*R*(2-D)*z)/2
    G = s.Poly(s.expand(q*N*N-2*N*L*(c1*(1-z*z)-2*R*z)
                       +L*L*(q*(c1*c1-U*U)-4*R*R*z*z+4*R*c1*z)), z)
    coefficients = tuple(s.factor(G.nth(i)) for i in range(7))
    assert coefficients[0] == coefficients[3] == coefficients[5] == 0
    return (D, W, R), coefficients


def exact_anchor():
    formulas = exact_formulas(1)
    t = formulas["variable"]
    assert formulas["quadratic"].eval(-s.Rational(1, 2)) == 0
    values = {name: s.simplify(formulas[name].subs(t, -s.Rational(1, 2)))
              for name in ("D", "R_squared", "W_squared")}
    assert values == {"D": s.Rational(2, 3), "R_squared": s.Rational(5, 124),
                      "W_squared": s.Rational(64, 279)}
    variables, coefficients = elimination_coefficients()
    substitution = dict(zip(variables, (values["D"], s.sqrt(values["W_squared"]), s.sqrt(values["R_squared"]))))
    raw = [s.simplify(c.subs(substitution)) for c in coefficients]
    family = [s.simplify(raw[i]/raw[6]) for i in (4, 2, 1)]
    assert family == [P_TARGET, Q_TARGET, S_TARGET]
    return {"mu": 1, "tau": "-1/2", **{name: str(value) for name, value in values.items()},
            "family_coefficients_P_Q_S": list(map(str, family)), "signed_scale": "1",
            "exact_target_polynomial": "x^5-x^3/2+x/16+sqrt(5)/8",
            "authority": "exact substitution and polynomial elimination, not numerics"}


def numeric_parameters(mu):
    m = mp.mpf(mu)
    J, K = mp.mpf(1)/4, -mp.mpf(5)/2
    A, B = 3*m+2+J/m, 2*m+1
    c, d = K+4*m**3*A*B, -2*K+4*m**3*(A*A+B*B)
    # Stable quadratic formula for the root in (-1,0).
    tau = -2*c/(d+mp.sqrt(d*d-4*c*c))
    D = 2*tau/(tau-1)
    delta = J*tau**4+m*(tau**5+2*tau**4-tau**3+tau)+m*m*(2*tau**5+2*tau**4-2*tau**3+2*tau*tau+2*tau-1)
    R2 = -tau*tau*(tau+1)**2*(J+2*m*m*tau+3*m*m+m*tau+2*m)/(4*delta)
    W2 = 4*tau*(J*tau+3*m*m*tau+2*m*m+2*m*tau+m)/((tau-1)**2*delta)
    if not (0 < D < 2 and R2 > 0 and W2 > 0):
        raise ValueError("numerical parameter guard failed")
    R, W = mp.sqrt(R2), mp.sqrt(W2)
    U, V = (D+W)/2, (W-D)/2
    X = ((tau*tau+tau-2)*W-2)/4
    return {"tau": tau, "D": D, "R": R, "W": W, "U": U, "V": V, "X": X}


def fixed_target_root():
    f = lambda x: x*(x*x-mp.mpf(1)/4)**2+mp.sqrt(5)/8
    # All four critical values are positive; the unique real root is in(-1,-1/2).
    return mp.findroot(f, (-mp.mpf(1), -mp.mpf(1)/2), solver="bisect",
                       maxsteps=4*mp.mp.dps, tol=mp.mpf(10)**(-mp.mp.dps+8))


def numerical_probe(mu, dps=80):
    if type(dps) is not int or dps < 60:
        raise ValueError("at least sixty decimal digits required")
    exact_validity(mu)
    with mp.workdps(dps):
        row = numeric_parameters(mu)
        variables, coefficients = elimination_coefficients()
        evaluate = s.lambdify(variables, coefficients, "mpmath")
        raw = evaluate(row["D"], row["W"], row["R"])
        if raw[6] == 0:
            raise ValueError("degenerate residual polynomial")
        pf, qf, sf = [raw[i]/raw[6] for i in (4, 2, 1)]
        P, Q, S = -mp.mpf(1)/2, mp.mpf(1)/16, mp.sqrt(5)/8
        if P/pf <= 0:
            raise ValueError("no real scaling")
        magnitude = mp.sqrt(P/pf)
        scale = magnitude if magnitude**5*sf*S > 0 else -magnitude
        scale_errors = [scale**2*pf-P, scale**4*qf-Q, scale**5*sf-S]
        target_root = fixed_target_root()
        z = target_root/scale
        D, W, R, U, V, X = [row[key] for key in ("D", "W", "R", "U", "V", "X")]
        q, L = 1+z*z, D+(2-D)*z*z
        c1, c2 = X+U, X+1+V
        A = 1+c2*c2-V*V-c1*c1+U*U
        N = -(q*A-2*c2*(1-z*z)+4*R*(2-D)*z)/2
        h = N/L
        direction, normal = mp.matrix([(1-z*z)/q, 2*z/q]), mp.matrix([-2*z/q, (1-z*z)/q])
        marks = [R*normal+h*direction, R*normal+(h+1)*direction]
        centers = [mp.matrix([c1, -R]), mp.matrix([c2, -R])]
        radii2 = [U*U+4*R*R, V*V+4*R*R]
        circle_residuals = [mp.fdot(p-c, p-c)-r for p, c, r in zip(marks, centers, radii2)]
        # Variables(theta,h), actual unrescaled squared-circle equations.
        jacobian = mp.matrix([[2*mp.fdot(p-c, -R*direction+(h+i)*normal),
                               2*mp.fdot(p-c, direction)]
                              for i, (p, c) in enumerate(zip(marks, centers))])
        singular = mp.svd(jacobian, compute_uv=False)
        if singular[1] <= 0:
            raise ValueError("rank-deficient numerical placement")
        condition = singular[0]/singular[1]
        norm_errors = [mp.fdot(marks[1]-marks[0], marks[1]-marks[0])-1,
                       mp.fdot(direction, direction)-1]
        residual = max(abs(v) for v in scale_errors+circle_residuals+norm_errors)
        if residual >= mp.mpf(10)**(-dps+20):
            raise ValueError("numerical verification residual exceeds declared threshold")
        return {"mu": mu, "working_decimal_digits": dps, **row,
                "family_coefficients_P_Q_S": [pf, qf, sf], "signed_Lambda": scale,
                "target_root": target_root, "half_angle_root_z": z,
                "angle_theta_radians": 2*mp.atan(z), "mark_coordinate_h": h,
                "marks": [list(mark) for mark in marks], "centers": [list(c) for c in centers],
                "circle_radii_squared": radii2, "jacobian_theta_h": [list(jacobian[i, :]) for i in range(2)],
                "singular_values": list(singular), "spectral_condition_number": condition,
                "jacobian_determinant": mp.det(jacobian),
                "maximum_scale_and_geometric_residual": residual,
                "target_polynomial_residual": abs(target_root*(target_root*target_root-mp.mpf(1)/4)**2+S),
                "signed_scale_residuals": scale_errors, "circle_residuals": circle_residuals}


def _serialize(value):
    if isinstance(value, mp.mpf):
        return mp.nstr(value, 32)
    if isinstance(value, dict):
        return {key: _serialize(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_serialize(item) for item in value]
    return value


def receipt():
    rows = []
    for mu in MUS:
        first, second = numerical_probe(mu, 80), numerical_probe(mu, 120)
        with mp.workdps(120):
            selected = ("spectral_condition_number", "signed_Lambda", "mark_coordinate_h", "half_angle_root_z")
            change = max(abs(first[key]-second[key])/max(1, abs(second[key])) for key in selected)
            if change >= mp.mpf("1e-60"):
                raise ValueError("precision cross-check failed")
            first["relative_or_unit_scaled_change_at_120_digits"] = change
        first["exact_realization_guard"] = exact_validity(mu)
        rows.append(first)
    best = min(rows, key=lambda row: row["spectral_condition_number"])
    return {"schema": "Theory299BoundedConditioning-v1", "source_sha256": SOURCE_SHA256,
            "source_anchor": "page9 Theorem6, reread from the supplied17-page PDF",
            "automatic_promotions": 0, "target": "x^5-x^3/2+x/16+sqrt(5)/8",
            "target_invariants": {"J": "1/4", "K": "-5/2"}, "exact_anchor": exact_anchor(),
            "fixed_branch": "tau in(-1,0), positive R and W, signed Lambda checked",
            "metric_convention": "Euclidean2-norm for variables(theta radians,h in unit mark spacings), two unrescaled squared-distance circle residuals",
            "numerical_precision": {"primary_decimal_digits": 80, "crosscheck_decimal_digits": 120,
                                    "reported_significant_digits": 32, "crosscheck_tolerance": "1e-60"},
            "unique_target_real_root_proof": "f'=5(x^2-1/4)(x^2-1/20); all four critical values positive; one root in(-1,-1/2)",
            "rows": _serialize(rows), "smallest_condition_number_among_tested_mu": best["mu"],
            "bounded_conclusion": "exact chamber guards and a fixed-target numerical conditioning comparison on five mu values only",
            "not_claimed": ["global optimum", "monotonicity outside this finite list", "universal Theorem6 inversion",
                            "certified error interval for singular values", "coordinate-independent conditioning",
                            "complete physical ruler motion or root-selection procedure"]}


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
