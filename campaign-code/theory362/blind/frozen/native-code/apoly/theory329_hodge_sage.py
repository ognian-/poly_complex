"""Independent symbolic verification, no local mathematical imports.

Run through this installation's CLI with
sage -c "import runpy; runpy.run_path('/absolute/path/to/this.py', run_name='__main__')".
"""
from sage.all import PolynomialRing, QQ
import json


def symbolic_certificate():
    ring = PolynomialRing(QQ, names=("a", "x", "y", "s"))
    field = ring.fraction_field()
    a, x, y, s = map(field, ring.gens())
    r = a*(1-a)
    v = (2*a-1)/r

    def F(t):
        return t*(t-1)*(t-a)

    def f(t):
        return t*(t-1)/(2*(t-a))

    lhs2 = 3*r/(4*(x-a)**2)+(1-2*a)/(2*(x-a))-QQ(1)/4
    rhs2 = f(x).derivative(x)-f(x)*F(x).derivative(x)/(2*F(x))
    assert lhs2 == rhs2
    coeff = [a-QQ(1)/2, 1-7*a+7*a*a, 3*r*(1-2*a), r*r]
    log_derivative = 1/(2*(x-a))+1/(2*(y-a))
    derivative_coefficients = [field(1)]
    for _ in range(3):
        last = derivative_coefficients[-1]
        derivative_coefficients.append(last.derivative(a)+last*log_derivative)
    L3_over_Omega = sum(c*d for c, d in zip(coeff, derivative_coefficients))
    C = -v+QQ(3)/2*(1/(x-a)+1/(y-a))
    Bx, By = -r*C*f(y), r*C*f(x)
    dB_over_Omega = (By.derivative(x)-By*F(x).derivative(x)/(2*F(x))
                    -Bx.derivative(y)+Bx*F(y).derivative(y)/(2*F(y)))
    assert L3_over_Omega == dB_over_Omega
    actual_x = (a*s*s+1)/(s*s+a)
    actual_z_over_minus_i = s*(a*a-1)/(s*s+a)
    actual_C = C.subs({x: actual_x, y: 1/actual_x})
    actual_theta_over_i = ((1+a)*(actual_x-1)*actual_x.derivative(s)
                          /(2*r*actual_z_over_minus_i**3))
    pullback = r*r*actual_C*actual_theta_over_i
    explicit = (r*r*(1-s*s)/(a*(a-1)**2*(a+1)*s*s)
                *(-v+QQ(3)/2*(s*s+2*a+1/(s*s))/(1-a*a)))
    assert pullback == explicit
    leading = (pullback*s**4).subs({s: 0})
    assert leading == -3*a/(2*(a-1)*(a+1)**2)
    return {"schema": "Theory329IndependentSymbolicPF-v1",
            "generic_L2_rational_residual": "0",
            "generic_L3_native_dB_residual": "0",
            "generic_actual_D_cut_pullback_residual": "0",
            "leading_pole_over_i": str(leading), "pole_order": 4,
            "imports_campaign_implementation": False,
            "evaluated_regulator_forcing": False, "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(symbolic_certificate(), sort_keys=True))
