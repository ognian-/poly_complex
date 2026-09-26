"""Independent exact finite companions; imports no author or repository code.

SymPy is used for integer polynomial division and rational matrix reduction.
These checks do not execute the native category or prove all-index assertions.
"""

import json
from math import gcd
from functools import reduce
import sympy as sp


z, u, eps = sp.symbols("z u eps")


def quotient(numerator, denominator, variable):
    q, remainder = sp.div(sp.Poly(numerator, variable, domain=sp.ZZ),
                          sp.Poly(denominator, variable, domain=sp.ZZ))
    assert remainder.is_zero
    return q.as_expr()


def same(a, b):
    assert sp.expand(a - b) == 0


def run():
    p_samples = t_samples = 0
    for a, b in ((1, 2), (5, 6), (-7, 12), (11, 30)):
        alpha = int(sp.invert(a, b))
        beta = (1 - alpha * a) // b
        assert alpha * a + beta * b == 1
        for r in (1, 2, 3):
            p, d = a - b*z, 1 - b*u
            v = sp.expand((alpha*z + beta)*sum((alpha*p)**j for j in range(r)))
            same(1-b*v, alpha**r*p**r)

            def f0(vector):
                return sp.expand(sum(p**j*g.subs(u, v) for j, g in enumerate(vector)))

            def f1(vector):
                return sp.expand(alpha**r*f0(vector))

            def g0(poly):
                expansion = sp.Poly(sp.expand(poly.subs(z, (a-eps)*u)), eps)
                return [expansion.nth(j) for j in range(r)]

            def g1(poly):
                return [quotient(entry, d, u) for entry in g0(sp.expand(p**r*poly))]

            def hp(poly):
                return quotient(f0(g0(poly))-poly, p**r, z)

            def ht(vector):
                return [quotient(x-y, d, u) for x, y in zip(g0(f0(vector)), vector)]

            for n in (0, 1, 3):
                poly = z**n
                for left, right in zip(g0(sp.expand(p**r*poly)), g1(poly)):
                    same(left, d*right)
                same(p**r*hp(poly), f0(g0(poly))-poly)
                same(hp(sp.expand(p**r*poly)), f1(g1(poly))-poly)
                p_samples += 1
                for j in range(r):
                    vector = [sp.Integer(0) for _ in range(r)]
                    vector[j] = u**n
                    same(f0([sp.expand(d*x) for x in vector]), p**r*f1(vector))
                    for left, right, original in zip(ht(vector), g0(f0(vector)), vector):
                        same(d*left, right-original)
                    for left, right, original in zip(ht([sp.expand(d*x) for x in vector]),
                                                     g1(f1(vector)), vector):
                        same(left, right-original)
                    t_samples += 1

    sylvester_samples = 0
    for r in range(1, 6):
        jr = sp.zeros(r)
        for j in range(r-1):
            jr[j, j+1] = 1
        assert jr**r == sp.zeros(r)
        assert (jr**(r-1))[0, r-1] == 1
        for s in range(1, 6):
            js = sp.zeros(s)
            for j in range(s-1):
                js[j, j+1] = 1
            size = r*s
            commutator = sp.kronecker_product(sp.eye(r), js)-sp.kronecker_product(jr.T, sp.eye(s))
            assert commutator.rank() == size-min(r,s)
            assert commutator**(r+s-1) == sp.zeros(size)
            nil = (sp.kronecker_product(jr.T, sp.eye(s))/2
                   -sp.kronecker_product(sp.eye(r), js)/3)
            delta = sp.Rational(4,3)-sp.Rational(1,2)
            inv = sp.zeros(size)
            for j in range(r+s-1):
                inv += (-nil/delta)**j/delta
            assert (delta*sp.eye(size)+nil)*inv == sp.eye(size)
            sylvester_samples += 1

    prime_samples = zero_branches = 0
    polynomials = [(1,), (-1,), (2,), (1,-2), (1,-4,4), (1,-6,12,-8),
                   (2,0,3), (6,12,18), (3,-1), (1,0,0,1)]
    for coefficients in polynomials:
        content = reduce(gcd, (abs(x) for x in coefficients))
        for ell in (2,3,5,7):
            reduced = [x % ell for x in coefficients]
            while reduced and reduced[-1] == 0:
                reduced.pop()
            assert (not reduced) == (content % ell == 0)
            if not reduced:
                zero_branches += 1
            else:
                degree = len(reduced)-1
                forcing = [(n*n+2*n+1) % ell for n in range(8)]
                sequence = [(n+1) % ell for n in range(degree)]
                for n in range(8):
                    known = sum(reduced[j]*sequence[n+j] for j in range(degree))
                    sequence.append(((forcing[n]-known)*pow(reduced[-1],-1,ell)) % ell)
                for n in range(8):
                    assert sum(reduced[j]*sequence[n+j] for j in range(degree+1)) % ell == forcing[n]
            prime_samples += 1
    # Integral-CRT hostile: same root, nonzero off-diagonal action modulo5.
    assert [(4*x)%5 for x in (1,-2)] == [x%5 for x in (4,-3)]
    nonsemisimple = sp.Matrix([[0,3],[0,0]])
    assert nonsemisimple != sp.zeros(2) and nonsemisimple**2 == sp.zeros(2)
    return {
        "schema": "Theory277SolidIndependentExactReview-v1",
        "author_code_imports": False,
        "P_resolution_basis_samples": p_samples,
        "T_resolution_basis_samples": t_samples,
        "both_chain_and_both_degree_homotopies": True,
        "Sylvester_rank_nilpotence_inverse_samples": sylvester_samples,
        "prime_recurrence_samples": prime_samples,
        "zero_reduction_branches": zero_branches,
        "integral_CRT_collision_checked": True,
        "native_category_executed": False,
        "finite_samples_prove_infinite_claims": False,
        "new_independent_training_families": 0,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
