"""Independent exact finite companions to Theory279's solid review.

No author code is imported. Polynomial power-basis reconstruction is used
instead of the author's interleaved lattice action matrices. These finite
checks are not a solid evaluator or a proof of the all-index assertions.
"""

import json
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

z, u = s.symbols("z u")
P = 2*z*z-z+2


def integral(matrix):
    assert all(x.is_Integer for x in matrix)
    return matrix.applyfunc(lambda x: s.ZZ(int(x)))


def power_basis_lattice(r, n):
    modulus = s.Poly(P**r, z, domain=s.QQ)

    def vector(poly):
        reduced = s.rem(s.Poly(poly, z, domain=s.QQ), modulus)
        return s.Matrix([reduced.nth(i) for i in range(2*r)])

    lattice = s.Matrix.hstack(*[
        vector(P**j*(2*z)**e) for j in range(r) for e in (0, 1)])
    inverse = lattice.inv()
    generators = s.Matrix.hstack(*[
        inverse*vector(z**k*P**j*(2*z)**e)
        for k in range(n+1) for j in range(r) for e in (0, 1)])
    basis = hermite_normal_form(integral(2**n*generators))
    quotient = smith_normal_form(integral(basis.inv()*2**n*s.eye(2*r)), domain=s.ZZ)
    invariants = sorted(abs(int(quotient[i, i])) for i in range(2*r))
    assert invariants == [1]*r+[2**n]*r
    original_omega_lattice = s.Matrix.hstack(*[vector((2*z)**k) for k in range(2*r)])
    naive_index = abs(int((inverse*original_omega_lattice).det()))
    assert naive_index == 2**(r*(r-1))
    return {"r": r, "n": n, "smith_invariants": invariants, "naive_index": naive_index}


def operator(rows, columns, action):
    vectors = []
    for i in range(rows):
        for j in range(columns):
            unit = s.zeros(rows, columns)
            unit[i, j] = 1
            vectors.append(s.Matrix(list(action(unit))))
    return s.Matrix.hstack(*vectors)


def separability_and_jets(r, t):
    # A conjugate power basis: multiplication by omega=2 beta, not beta.
    omega = s.Matrix([[0, -4], [1, 1]])
    beta = omega/2
    delta = operator(2, 2, lambda f: beta*f-f*beta)
    equal = s.eye(4)+s.Rational(4, 15)*delta**2
    other = s.eye(4)-equal
    assert delta**3+s.Rational(15, 4)*delta == s.zeros(4)
    assert equal**2 == equal and equal*other == s.zeros(4)
    assert -s.Rational(4, 15)*delta**2 == other
    conjugation = s.Matrix([[1, 1], [0, -1]])
    assert equal*s.Matrix(list(conjugation)) == s.zeros(4, 1)
    assert conjugation**2 == s.eye(2)
    assert equal*s.Matrix(list(conjugation**2)) == s.Matrix(list(s.eye(2)))
    jr = s.Matrix(r, r, lambda i, j: int(j == i+1))
    jt = s.Matrix(t, t, lambda i, j: int(j == i+1))
    nil = operator(t, r, lambda f: jt*f-f*jr)
    assert nil**(r+t-1) == s.zeros(r*t)
    assert r*t-nil.rank() == min(r, t)
    combined = s.kronecker_product(s.eye(r*t), delta)+s.kronecker_product(nil, s.eye(4))
    inverse_delta = -s.Rational(4, 15)*delta
    inverse_other = s.kronecker_product(s.eye(r*t), inverse_delta)
    nil_full = s.kronecker_product(nil, s.eye(4))
    inverse = s.zeros(4*r*t)
    for k in range(r+t-1):
        inverse += (-inverse_other*nil_full)**k*inverse_other
    projection = s.kronecker_product(s.eye(r*t), other)
    assert combined*inverse == projection == inverse*combined
    assert 4*r*t-combined.rank() == 2*min(r, t)
    return {"r": r, "s": t, "ordinary_rational_kernel": 2*min(r, t),
            "off_factor_inverse": True, "separability_projection_is_not_multiplicative": True}


def exterior_contraction():
    # C^-1=Q[u], C^0=Q[u]^2, C^1=Q[u]. The displayed h satisfies
    # d h+h d=id-i p. This tests a chain contraction, not only dimensions.
    def div_nonconstant(q):
        return s.cancel((q-q.subs(u, 0))/u)

    for j in range(8):
        q = u**j
        assert s.expand(u*div_nonconstant(q)) == q-q.subs(u, 0)
        assert div_nonconstant(u*q) == q
        for a, b in ((q, 0*q), (0*q, q)):
            dh = s.Matrix([u*div_nonconstant(b)]*2)
            hd = s.Matrix([div_nonconstant(u*(a-b)), 0])
            assert (dh+hd-s.Matrix([a-b.subs(u, 0), b-b.subs(u, 0)])).applyfunc(s.expand) == s.zeros(2, 1)
    return {"polynomial_degrees": [0, 7], "explicit_deformation_retract": True}


def graded_coefficients():
    # Noncommutative, genuinely graded dg coefficient companion A=End(V),
    # where V=(Q --1--> Q) occupies degrees 0,1. Its internal d is nonzero.
    dv = s.Matrix([[0, 0], [1, 0]])
    dp = s.Matrix([[0, 0], [u, 0]])
    parity = s.diag(1, -1)
    total_d = s.kronecker_product(dv, s.eye(2))+s.kronecker_product(parity, dp)
    assert total_d**2 == s.zeros(4)

    def embed(a, f, deg_f):
        return s.kronecker_product(a*parity**(deg_f % 2), f)

    def differential(f, degree):
        return total_d*f-(-1 if degree % 2 else 1)*f*total_d

    units = []
    for i in range(2):
        for j in range(2):
            a = s.zeros(2)
            a[i, j] = 1
            units.append((i-j, a))
    eps = s.Matrix([[0, 0], [1, 0]])
    epsilon = embed(s.eye(2), eps, 1)
    assert epsilon**2 == s.zeros(4)
    assert differential(epsilon, 1) == s.zeros(4)
    for degree, a in units:
        image_a = embed(a, s.eye(2), 0)
        da = dv*a-(-1 if degree % 2 else 1)*a*dv
        assert differential(image_a, degree) == embed(da, s.eye(2), 0)
        assert epsilon*image_a == (-1 if degree % 2 else 1)*image_a*epsilon
        for degree_b, b in units:
            image_b = embed(b, s.eye(2), 0)
            assert image_a*image_b == embed(a*b, s.eye(2), 0)
            product = image_a*image_b
            expected = differential(image_a, degree)*image_b+(-1 if degree % 2 else 1)*image_a*differential(image_b, degree_b)
            assert differential(product, degree+degree_b) == expected
    # A literal equal-entry diagonal in the shifted right-module basis is
    # not the interpretation for odd coefficients; Koszul totalization is.
    return {"coefficient_algebra": "End(Q --1--> Q)", "nonzero_internal_differential": True,
            "noncommutative_graded_coefficients": True, "exterior_koszul_relation": True,
            "composition_leibniz": True}


def receipt():
    return {"schema": "Theory279IndependentSolidFiniteReview-v1",
            "sympy": s.__version__, "author_code_imported": False,
            "lattices": [power_basis_lattice(r, n) for r in range(1, 5) for n in range(6)],
            "maps": [separability_and_jets(r, t) for r, t in ((1, 1), (1, 4), (2, 3), (4, 2))],
            "exterior": exterior_contraction(), "graded_dg": graded_coefficients(),
            "all_pass": True, "automatic_promotions": 0,
            "native_category_evaluated": False, "finite_samples_prove_all_index_claims": False}


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
