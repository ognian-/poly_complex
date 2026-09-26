"""Exact finite companions to Theory278's native arithmetic proof.

Not a solid-category evaluator, formal-series solver, or all-index proof.
SymPy is used only over explicit integer/rational polynomial domains.
"""

from __future__ import annotations

import json
from math import gcd
import sympy as sp

z, u = sp.symbols("z u")


def exact_integer(value):
    if type(value) is not int:
        raise TypeError("An exact Python integer is required")
    return value


def positive(value):
    exact_integer(value)
    if value < 1:
        raise ValueError("A positive integer is required")
    return value


def polynomial(coefficients, variable=z):
    coefficients = tuple(coefficients)
    for value in coefficients:
        exact_integer(value)
    return sp.Poly(sum(c * variable**i for i, c in enumerate(coefficients)),
                   variable, domain=sp.ZZ)


def pure_data(coefficients, r=1):
    """Reject every input outside the exact pure-denominator theorem."""
    positive(r)
    p = polynomial(coefficients)
    if p.is_zero or p.degree() < 1:
        raise ValueError("A positive-degree polynomial is required")
    b = abs(int(p.LC()))
    if b < 2:
        raise ValueError("Nonzero family requires absolute leading coefficient >= 2")
    for prime in sp.factorint(b):
        prime = int(prime)
        if int(p.nth(0)) % prime == 0 or any(
                int(p.nth(i)) % prime for i in range(1, p.degree() + 1)):
            raise ValueError("A bad-prime reduction is not a nonzero constant")
    return p, b, r


def integer_quotient(numerator, denominator, variable):
    numerator = sp.Poly(numerator, variable, domain=sp.ZZ)
    denominator = sp.Poly(denominator, variable, domain=sp.ZZ)
    try:
        return numerator.exquo(denominator, auto=False).as_expr()
    except sp.polys.polyerrors.ExactQuotientFailed as exc:
        raise ValueError("Required integral polynomial division failed") from exc


def unit_witness(coefficients, r=1):
    """Return integral v,K with 1-bv=K P^r, including both signs of LC."""
    p, b, r = pure_data(coefficients, r)
    p = p.as_expr()
    a0 = int(p.subs(z, 0))
    v = sp.Integer(1)
    for prime, exponent in sp.factorint(b).items():
        prime, exponent = int(prime), int(exponent)
        alpha = pow(a0, -1, prime)
        beta = (1 - alpha * a0) // prime
        q = sp.expand((p - a0) / prime)
        w = beta - alpha * q
        vp = sp.expand(w * sum((alpha * p)**k for k in range(r)))
        v *= vp**exponent
    v = sp.expand(v)
    k = integer_quotient(1 - b*v, p**r, z)
    return v, k


def resolution_certificate(coefficients, r, sample, vector):
    """Both chain maps and both homotopy degrees on finite supplied inputs."""
    p, b, r = pure_data(coefficients, r)
    n = p.degree() * r
    if len(vector) != n:
        raise ValueError("One polynomial for each of dr coefficient coordinates is required")
    f = polynomial(sample).as_expr()
    vector = tuple(polynomial(g, u).as_expr() for g in vector)
    c = int(p.LC())
    h = sp.expand(p.as_expr()**r)
    lower = sp.expand(h - c**r*z**n)
    q = z**n + (c // b)**r*u**r*lower
    v, kappa = unit_witness(coefficients, r)
    du = 1-b*u

    def rho(expr):
        remainder = sp.Poly(expr, z, domain=sp.ZZ[u]).rem(
            sp.Poly(q, z, domain=sp.ZZ[u]))
        return tuple(sp.expand(remainder.nth(i)) for i in range(n))

    def f0(gs):
        return sp.expand(sum(z**j * g.subs(u, v) for j, g in enumerate(gs)))

    def fm(gs):
        return sp.expand(kappa * f0(gs))

    def g0(expr):
        return rho(expr)

    def gm(expr):
        return tuple(integer_quotient(g, du, u) for g in rho(h*expr))

    def hom_h(expr):
        return integer_quotient(f0(g0(expr))-expr, h, z)

    def hom_k(gs):
        return tuple(integer_quotient(g-original, du, u)
                     for g, original in zip(g0(f0(gs)), gs))

    def zero(expr):
        return sp.expand(expr) == 0

    dv = tuple(sp.expand(du*g) for g in vector)
    hv, kv = hom_h(f), hom_k(vector)
    explicit_gm = tuple(sp.expand(sum((b*u)**j for j in range(r))*g)
                        for g in rho(lower*f))
    return {
        "integral_unit_witness": zero(1-b*v-kappa*h),
        "forward_chain": zero(f0(dv)-h*fm(vector)),
        "reverse_chain": all(zero(du*g-original)
                             for g, original in zip(gm(f), g0(h*f))),
        "explicit_integral_reverse_map": all(zero(a-bb)
                             for a, bb in zip(gm(f), explicit_gm)),
        "first_homotopy_degree_zero": zero(h*hv-f0(g0(f))+f),
        "first_homotopy_degree_minus_one": zero(hom_h(h*f)-fm(gm(f))+f),
        "second_homotopy_degree_zero": all(zero(du*k-g+original)
                          for k, g, original in zip(kv, g0(f0(vector)), vector)),
        "second_homotopy_degree_minus_one": all(zero(k-g+original)
                          for k, g, original in zip(hom_k(dv), gm(fm(vector)), vector)),
    }


def companion(coefficients, r=1):
    positive(r)
    p = polynomial(coefficients)
    if p.is_zero or p.degree() < 1:
        raise ValueError("A positive-degree polynomial is required")
    p = (p**r).monic()
    n = p.degree()
    result = sp.zeros(n)
    for j in range(n-1):
        result[j, j+1] = 1
    for j in range(n):
        result[n-1, j] = -p.nth(j)
    return result


def matrix_polynomial(coefficients, matrix):
    p = polynomial(coefficients)
    if matrix.rows != matrix.cols:
        raise ValueError("A square matrix is required")
    result = sp.zeros(matrix.rows)
    for j in range(p.degree() + 1):
        result += p.nth(j) * matrix**j
    return result


def binomial_action(a, b, d, r):
    for value in (a, b):
        exact_integer(value)
    positive(d)
    positive(r)
    if b < 2 or gcd(a, b) != 1:
        raise ValueError("Require b>=2 and gcd(a,b)=1")
    result = sp.zeros(d*r)
    for j in range(r):
        for i in range(d-1):
            result[j*d+i, j*d+i+1] = 1
        result[j*d+d-1, j*d] = sp.Rational(a, b)
        if j+1 < r:
            result[j*d+d-1, (j+1)*d] = -sp.Rational(1, b)
    return result


def binomial_certificate(a, b, d, r):
    action = binomial_action(a, b, d, r)
    nilpotent = a*sp.eye(d*r)-b*action**d
    expected = sp.zeros(d*r)
    for j in range(r-1):
        for i in range(d):
            expected[j*d+i, (j+1)*d+i] = 1
    return {
        "dual_block_orientation": nilpotent == expected,
        "annihilation": nilpotent**r == sp.zeros(d*r),
        "exact_nilpotence_index": (nilpotent**(r-1))[0, (r-1)*d] == 1,
    }


def sylvester_certificate(p, r, q, s):
    source, target = companion(p, r), companion(q, s)
    n, m = source.rows, target.rows
    operator = sp.zeros(n*m)
    for i in range(m):
        for j in range(n):
            basis = sp.zeros(m, n)
            basis[i, j] = 1
            out = target*basis-basis*source
            operator[:, i*n+j] = sp.Matrix(list(out))
    h = sp.gcd(polynomial(p)**r, polynomial(q)**s).degree()
    return {
        "gcd_degree": int(h),
        "kernel_dimension": n*m-operator.rank(),
        "cokernel_dimension": n*m-operator.rank(),
        "rank_matches_gcd": n*m-operator.rank() == h,
    }


def mixed_root(precision):
    positive(precision)
    root = 0
    for n in range(1, precision):
        bit = ((2*root*root-root+2) // (2**n)) % 2
        root += bit*2**n
    assert (2*root*root-root+2) % 2**precision == 0
    return root


def mixed_factor_certificate(precision):
    positive(precision)
    alpha, modulus = mixed_root(precision), 2**precision
    c = 2*alpha-1
    cinv = pow(c, -1, modulus)
    inverse = sp.expand(cinv * sum((-2*cinv*z)**j for j in range(precision)))

    def zero_mod(expr):
        return all(int(x) % modulus == 0 for x in sp.Poly(expr, z).all_coeffs())

    return {
        "root": (2*alpha*alpha-alpha+2) % modulus == 0,
        "compatible": precision == 1 or alpha % (modulus//2) == mixed_root(precision-1),
        "unit_factorization": zero_mod(2*z*z-z+2-(z-alpha)*(2*z+c)),
        "finite_polynomial_inverse": zero_mod((2*z+c)*inverse-1),
        "uniformizer": precision == 1 or alpha % 4 == 2,
    }


def mixed_telescoping(sequence, precision):
    """Finite shadow of (17), never a substitute for the all-index argument."""
    positive(precision)
    sequence = tuple(exact_integer(x) for x in sequence)
    if len(sequence) < 3:
        raise ValueError("Need at least three exact coordinates")
    alpha, modulus = mixed_root(precision), 2**precision
    n = len(sequence)-2
    forcing = tuple(2*sequence[j]-sequence[j+1]+2*sequence[j+2] for j in range(n))
    weighted = sum(pow(alpha, j, modulus)*y for j, y in enumerate(forcing))
    boundary = (2*sequence[0]+(2*alpha-1)*sequence[1]
                +2*pow(alpha, n-1, modulus)*(sequence[n+1]-alpha*sequence[n]))
    return (weighted-boundary) % modulus == 0


def mixed_recover(forcing, first, second):
    forcing = tuple(exact_integer(x) for x in forcing)
    answer = [exact_integer(first), exact_integer(second)]
    for y in forcing:
        numerator = y+answer[-1]-2*answer[-2]
        if numerator % 2:
            raise ValueError("Integral recurrence divisibility failed")
        answer.append(numerator//2)
    return tuple(answer)


def mixed_lattice_certificate(n):
    """Finite presentation of D_n/Z[2z], not a native category calculation."""
    positive(n)
    relations = sp.zeros(n)
    relations[0, 0] = 2
    for j in range(1, n):
        relations[j, j] = 2
        relations[j-1, j] = -1
        if j >= 2:
            relations[j-2, j] = 2
    from sympy.matrices.normalforms import smith_normal_form
    smith = smith_normal_form(relations, domain=sp.ZZ)
    diagonals = tuple(abs(int(smith[i, i])) for i in range(n))
    return {
        "order": abs(int(relations.det())),
        "smith_invariants": list(diagonals),
        "cyclic_order_2n": diagonals == (1,)*(n-1)+(2**n,),
    }


def receipt():
    resolutions = []
    for coefficients, r in (((1, 0, -2), 1), ((1, 0, -2), 2),
                            ((5, 6, 6), 1), ((5, 0, -6), 1),
                            ((-5, 2, -2), 2)):
        n = (len(coefficients)-1)*r
        sample = (3, -2)+(0,)*(n-1)+(1,)
        vector = tuple((j-1, 1) for j in range(n))
        checks = resolution_certificate(coefficients, r, sample, vector)
        resolutions.append({"coefficients": list(coefficients), "r": r, "checks": checks})
    bins = [binomial_certificate(a, b, d, r) for a, b in ((1, 2), (-5, 6))
            for d in (1, 2, 3) for r in (1, 2, 3)]
    sylvesters = [sylvester_certificate(p, r, q, s)
                  for p, r, q, s in (((1, 0, -2), 1, (1, 0, -2), 1),
                                    ((1, 0, -2), 2, (1, 0, -2), 3),
                                    ((1, 0, -2), 2, (3, -2), 2),
                                    ((1, 0, -2), 1, (2, -1, 2), 1))]
    factors = [mixed_factor_certificate(n) for n in range(1, 13)]
    telescopes = [mixed_telescoping(tuple((-1)**j*(j*j+3) for j in range(n+2)), 18)
                  for n in range(1, 16)]
    lattices = [mixed_lattice_certificate(n) for n in range(1, 13)]
    passed = (all(all(row["checks"].values()) for row in resolutions)
              and all(all(row.values()) for row in bins)
              and all(row["rank_matches_gcd"] for row in sylvesters)
              and all(all(row.values()) for row in factors) and all(telescopes)
              and all(row["cyclic_order_2n"] for row in lattices))
    return {
        "campaign": "Theory278", "automatic_promotions": 0,
        "authority": "exact finite computational companion",
        "mathematical_family_count": 1,
        "native_solid_category_evaluator": False,
        "formal_series_solver": False,
        "finite_checks_prove_infinite_claims": False,
        "Lean_verified": False,
        "resolutions": resolutions,
        "binomial_cases": len(bins), "binomial_checks": 3*len(bins),
        "sylvester_cases": sylvesters,
        "root_factor_cases": len(factors), "root_factor_checks": 5*len(factors),
        "telescoping_cases": len(telescopes), "lattice_cases": lattices,
        "boolean_checks": 8*len(resolutions)+3*len(bins)+len(sylvesters)
                          +5*len(factors)+len(telescopes)+len(lattices),
        "all_pass": passed,
    }


if __name__ == "__main__":
    print(json.dumps(receipt(), sort_keys=True, indent=2))
