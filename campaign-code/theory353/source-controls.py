#!/usr/bin/env python3
"""Bounded exact companions for the fresh Theory353 source reading.

These checks prove only the algebra named below. They neither prove analytic
limits nor promote sources, forms, probability laws, or integral chain fillers.
Mirrored sources are read and hashed, never changed. No numerical Gamma service.
"""
from hashlib import sha256
import json
from pathlib import Path
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[2]
MIRROR_PINS = [
    {"path": "../poly-assist/sources/arxiv/2610.05948/source/DP26-4th-finall-comparison_local_potentials_applications.tex",
     "sha256": "63734840c55d357502ca4c9c83e153e6c4b92ac8cb3afec4bb5ff8dd2402432f"},
    {"path": "../poly-assist/sources/arxiv/2609.22952v1/source/Stable_rv_Products_2026.tex",
     "sha256": "23f7445f353d8dd5228d9e5e82b48f03c63dc101a02ae3d27d5de18d122fde37"},
    {"path": "../poly-assist/sources/arxiv/2609.24892v1/source/paper.tex",
     "sha256": "b01c9fc7c5c8c12569ad7270d5403db417e51738777118fed8639913d78d5a7c"},
]

# Selected original web-tool-rendered payloads. Raw .tex fetches were rejected
# by the web tool as unsupported application/x-tex. These are local captures,
# not a downloaded TeX archive. Official DLMF version 1.2.8, release 2026-09-15.
DLMF_PAYLOADS = [
    {"url": "https://dlmf.nist.gov/8.4", "equation": "8.4.6",
     "retrieved_date": "2026-10-07", "tool_rendered_line": 85,
     "payload": r"L85: 8.4.6  |  | $$\mathrm{\Gamma }(\frac{1}{2},{z}^{2})=2{\int }_{z}^{\mathrm{\infty }}{\mathrm{e}}^{-{t}^{2}}dt=\sqrt{\pi }\mathrm{erfc}\left(z\right).$$  |"},
    {"url": "https://dlmf.nist.gov/8.2", "equation": "8.2.2",
     "retrieved_date": "2026-10-07", "tool_rendered_line": 59,
     "payload": r"L59: 8.2.2  |  | $\mathrm{\Gamma }(a,z)$  | $={\displaystyle {\int }_{z}^{\mathrm{\infty }}}{t}^{a-1}{\mathrm{e}}^{-t}dt,$  |"},
    {"url": "https://dlmf.nist.gov/8.2", "anchor": "principal-values",
     "retrieved_date": "2026-10-07", "tool_rendered_line": 75,
     "payload": "L75 excerpt: when the integration paths do not cross the negative real axis; exclude the origin",
     "capture_kind": "two exact selected substrings joined by semicolon"},
]


VARS = "q a lam u t r v w m n X Y A B alpha beta s pi U h c z".split()
DIM = len(VARS)


class P:
    """Exact Laurent polynomials over Q; exponent tuples name all variables."""
    def __init__(self, terms=None):
        self.terms = {k: Fraction(v) for k, v in (terms or {}).items() if v}

    @staticmethod
    def coerce(value):
        return value if isinstance(value, P) else P({(0,)*DIM: Fraction(value)})

    def __add__(self, other):
        terms = dict(self.terms)
        for k, v in self.coerce(other).terms.items():
            terms[k] = terms.get(k, 0) + v
        return P(terms)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) + -self

    def __mul__(self, other):
        terms = {}
        for k, v in self.terms.items():
            for j, c in self.coerce(other).terms.items():
                e = tuple(x+y for x, y in zip(k, j))
                terms[e] = terms.get(e, 0) + v*c
        return P(terms)

    __rmul__ = __mul__

    def __pow__(self, n):
        if n < 0:
            assert len(self.terms) == 1
            (k, v), = self.terms.items()
            return P({tuple(n*x for x in k): v**n})
        result = self.coerce(1)
        for _ in range(n):
            result = result*self
        return result

    def derivative(self, name):
        i = VARS.index(name)
        terms = {}
        for k, v in self.terms.items():
            if k[i]:
                e = list(k); e[i] -= 1
                terms[tuple(e)] = v*k[i]
        return P(terms)


def variable(name):
    exponents = [0]*DIM
    exponents[VARS.index(name)] = 1
    return P({tuple(exponents): 1})


def zero(expr):
    assert not P.coerce(expr).terms, expr.terms


def exact_controls():
    for source in MIRROR_PINS:
        actual = sha256((ROOT / source["path"]).read_bytes()).hexdigest()
        assert actual == source["sha256"], (source["path"], actual)
    pins = [{**p, "sha256": sha256(p["payload"].encode()).hexdigest()}
            for p in DLMF_PAYLOADS]

    # Unit-period FS normalization against the source's dd^c=i/pi*d*dbar:
    # eta=(1/2)dd^c log(1+q), phi_m=(1/2)log((1+q^m)/(1+q)^m).
    q, a, lam, u, t, r = map(variable, "q a lam u t r".split())
    geometric = []
    for m in range(1, 6):
        # Reciprocal-chart rational identity after clearing denominators.
        zero((1+q**(-m))*(1+q)**m - (1+q**m)*(1+q**(-1))**m)
        # Derivative of the two log arguments is checked independently.
        zero((1+q**m).derivative("q")-m*q**(m-1))
        zero(((1+q)**m).derivative("q")-m*(1+q)**(m-1))
        for n in range(1, 6):
            # Exact positive log-argument identity for composition; no complex
            # log branch replacement is used.
            # Compare numerator/denominator products for the composed ratios.
            left_num, left_den = 1+q**(m*n), (1+q)**(m*n)
            right_num = (1+q**(m*n))*(1+q**n)**m
            right_den = (1+q**n)**m*((1+q)**n)**m
            zero(left_num*right_den-right_num*left_den)
            geometric.append([m, n])

    # Graded differential companion. alpha,beta degree1; d(alpha beta) has
    # the minus sign. S,T degree2 and dS=dT=0. Scalar indeterminates here are
    # coefficient checks for the written exterior-algebra proof, not forms.
    m, n, X, Y, A, B = map(variable, "m n X Y A B".split())
    P, Q = m*X+A, n*Y+B
    zero((A*Q+m*X*B) - (P*Q-m*n*X*Y))
    zero((P*B+n*A*Y) - (A*Q+m*X*B))
    # The order residual is d(alpha beta)=dalpha beta-alpha dbeta; its
    # differential vanishes because degree(dalpha)=2.
    alpha, beta = map(variable, "alpha beta".split())
    zero((P*beta+n*alpha*Y)-(alpha*Q+m*X*beta)-(A*beta-alpha*B))
    plus_sign_hostile = A*B + A*B
    assert plus_sign_hostile.terms

    # Thorin change of variables: rho(lam)=r/(4 sqrt(lam))*exp(-r sqrt(lam)).
    zero(Fraction(1,4)*r*u**(-1)*2*u - Fraction(1,2)*r)
    # The remaining positive-real exponential integral is 1/r, as proved in
    # the reading. Code checks its coefficient and the chain-rule coefficient.
    mass = Fraction(1,2)
    zero(Fraction(1,2)*r*r**(-1)-mass)
    zero(Fraction(1,2)*r*Fraction(1,2)*u**(-1)-Fraction(1,4)*r*u**(-1))

    # Complete-square coefficient for the Laplace kernel k(t)=t nu(t).
    # v=sqrt(t)*u+r/(2sqrt(t)); z=r^2/(4t). For r=sqrt(3)/2,
    # nu(t)=sqrt(3)/(8*t^(3/2))*exp(3/(16t))*Gamma(1/2,3/(16t)).
    v, w = map(variable, "v w".split())  # w=sqrt(t)>0
    replacement = (v-Fraction(1,2)*r*w**(-1))*w**(-1)
    zero(-w**2*replacement**2-r*replacement-(-v**2+Fraction(1,4)*r**2*w**(-2)))
    # r=sqrt(3)/2; nu coefficient is r/4, Gamma argument coefficient r^2/4.
    assert Fraction(1,2)*Fraction(1,4) == Fraction(1,8)
    assert Fraction(3,4)*Fraction(1,4) == Fraction(3,16)

    # Resolvent log kernel and source prefactor 1/pi: mu(ds)=pi U(s)/s ds.
    s, pi, U = map(variable, "s pi U".split())
    zero(a-((a+s)-s))  # common denominator s(a+s)
    zero(s*(a+s)-a*s-s**2)  # derivative common denominator s^2(a+s)^2
    zero(pi**(-1)*pi*U-U)
    missing_pi_hostile = (pi**(-1)-1)*U
    assert missing_pi_hostile.terms

    # Each finite Poisson mixture is normalized, without normalizing the
    # Thorin measure to mass1. The continuum limit needs the written tightness,
    # integrability and uniqueness arguments; these are not asserted by code.
    h, c, z = map(variable, "h c z".split())
    zero(-h*c+h*c)  # normalized Poisson exponential product exponent
    zero(-h*c+h*c*z-(-h*c*(1-z)))
    original_mass = mass
    doubled_mass = 2*mass
    assert original_mass == Fraction(1,2) and doubled_mass == 1
    # The doubled Thorin input is a different valid exponent/law, not a
    # missing probability normalizer for the original exponent.

    return {
        "schema": "Theory353SourceControls-v1", "automatic_promotions": 0,
        "mirror_pins_checked": MIRROR_PINS, "DLMF_payload_pins": pins,
        "geometric_chart_controls": 5, "geometric_composition_controls": len(geometric),
        "form_product_and_order_algebra": "passed; odd-degree minus-sign hostile has defect 2*A*B",
        "Thorin_mass": "1/2", "doubled_Thorin_mass_hostile": "1; different exponent, unnecessary for probability normalization",
        "Thorin_Jacobian_and_CBF_cumulative_derivative": "passed",
        "Gamma_half_completion_and_coefficients": "passed",
        "CBF_resolvent_kernel_and_pi_normalization": "passed; missing-pi hostile nonzero",
        "finite_Poisson_normalization_and_Laplace_algebra": "passed",
        "continuum_limits": "written proofs required; not machine checked",
        "integral_chain_and_RDIC_producers": "not supplied by these controls",
    }


if __name__ == "__main__":
    print(json.dumps(exact_controls(), sort_keys=True, indent=2))
