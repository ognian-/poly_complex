"""Exact finite companions for the repeated mixed arithmetic-place proof.

These checks do not evaluate native solid objects or prove an infinite claim.
The polynomial/dg companions are a single mathematical family.
"""

from __future__ import annotations

import json
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

u, eta, w = sp.symbols("u eta w")


def positive_integer(value):
    if type(value) is not int:
        raise TypeError("A literal Python integer is required")
    if value < 1:
        raise ValueError("A positive integer is required")
    return value


def nonnegative_integer(value):
    if type(value) is not int:
        raise TypeError("A literal Python integer is required")
    if value < 0:
        raise ValueError("A nonnegative integer is required")
    return value


def jordan(r):
    positive_integer(r)
    return sp.zeros(r) if r == 1 else sp.Matrix(
        r, r, lambda i, j: int(j == i + 1))


def lattice_actions(r):
    """Coefficient basis eta^j, omega eta^j, in that order for each j."""
    positive_integer(r)
    omega = sp.zeros(2*r)
    epsilon = sp.zeros(2*r)
    for j in range(r):
        omega[2*j+1, 2*j] = 1
        omega[2*j, 2*j+1] = -4
        omega[2*j+1, 2*j+1] = 1
        if j + 1 < r:
            omega[2*j+2, 2*j+1] = 2
            epsilon[2*j+2, 2*j] = 1
            epsilon[2*j+3, 2*j+1] = 1
    return omega, epsilon


def _integer_matrix(matrix):
    if any(not entry.is_Integer for entry in matrix):
        raise ValueError("An integral matrix was required")
    return matrix.applyfunc(lambda value: sp.ZZ(int(value)))


def lattice_certificate(r, n):
    positive_integer(r)
    nonnegative_integer(n)
    omega, epsilon = lattice_actions(r)
    ident = sp.eye(2*r)
    z = omega/2
    generators = sp.Matrix.hstack(*[
        _integer_matrix(2**n * z**k) for k in range(n+1)])
    h = hermite_normal_form(generators)
    inclusion = _integer_matrix(h.inv() * (2**n * ident))
    smith = smith_normal_form(inclusion, domain=sp.ZZ)
    invariants = sorted(abs(int(smith[j, j])) for j in range(2*r))
    expected = sorted([1]*r + [2**n]*r)
    old_basis = sp.Matrix.hstack(*[(omega**k)[:, 0] for k in range(2*r)])
    return {
        "r": r, "level": n,
        "coefficient_relation": omega**2-omega+4*ident == 2*epsilon,
        "original_polynomial": 2*z**2-z+2*ident == epsilon,
        "nilpotence": epsilon**r == sp.zeros(2*r),
        "quotient_invariants": invariants,
        "expected_invariants": expected,
        "quotient_match": invariants == expected,
        "omega_stable": all(x.is_Integer for x in h.inv()*omega*h),
        "eta_stable": all(x.is_Integer for x in h.inv()*epsilon*h),
        "old_lattice_index": abs(int(old_basis.det())),
        "old_lattice_index_match": abs(int(old_basis.det())) == 2**(r*(r-1)),
    }


def alpha_residue(precision):
    positive_integer(precision)
    root = 0
    for n in range(1, precision):
        candidates = [root, root+2**n]
        roots = [x for x in candidates if (2*x*x-x+2) % 2**(n+1) == 0]
        if len(roots) != 1:
            raise ArithmeticError("The simple-root lift was not unique")
        root = roots[0]
    return root


def _truncate(expression, r, modulus=None):
    poly = sp.Poly(sp.expand(expression), eta, domain=sp.ZZ)
    values = [int(poly.nth(j)) for j in range(r)]
    if modulus is not None:
        values = [x % modulus for x in values]
    return sum(value*eta**j for j, value in enumerate(values))


def branch_certificate(r, precision):
    positive_integer(r)
    positive_integer(precision)
    modulus = 2**precision
    alpha = alpha_residue(precision)
    derivative = (4*alpha-1) % modulus
    inv_derivative = pow(derivative, -1, modulus)
    coefficients = [alpha]
    if r > 1:
        coefficients.append(inv_derivative)
    for degree in range(2, r):
        coefficients.append((-2*inv_derivative * sum(
            coefficients[i]*coefficients[degree-i]
            for i in range(1, degree))) % modulus)
    a = sum(c*eta**i for i, c in enumerate(coefficients))
    v = _truncate(-(a-alpha), r, modulus)
    d = (1-4*alpha) % modulus
    difference = sp.Poly(sp.expand(
        (w-2*a)*(w-(1-2*a))-(w*w-w+4-2*eta)), w)
    factor_ok = all(_truncate(c, r, modulus) == 0 for c in difference.all_coeffs())
    j = jordan(r)
    positive_action = alpha*sp.eye(r)+j
    p_action = 2*positive_action**2-positive_action+2*sp.eye(r)
    nilpotent = (p_action**r).applyfunc(lambda x: int(x) % modulus)
    top = (p_action**(r-1))[0, r-1] % 2
    return {
        "r": r, "precision": precision,
        "simple_root": (2*alpha*alpha-alpha+2) % modulus == 0,
        "compatible_root": precision == 1 or alpha % 2**(precision-1) == alpha_residue(precision-1),
        "truncated_hensel_root": _truncate(2*a*a-a+2-eta, r, modulus) == 0,
        "integral_factorization": factor_ok,
        "jordan_coordinate_inverse": _truncate(d*v+2*v*v-eta, r, modulus) == 0,
        "unit_branch_difference": (1-4*alpha) % 2 == 1,
        "positive_completion_nilpotence": nilpotent == sp.zeros(r),
        "positive_completion_exact_index": top == 1,
    }


def _operator_matrix(rows, columns, operation):
    vectors = []
    for i in range(rows):
        for j in range(columns):
            elementary = sp.zeros(rows, columns)
            elementary[i, j] = 1
            vectors.append(sp.Matrix(list(operation(elementary))))
    return sp.Matrix.hstack(*vectors)


def separability_certificate(r, s):
    positive_integer(r)
    positive_integer(s)
    # Multiplication by beta on the rational basis (1,beta).
    beta = sp.Matrix([[0, -1], [1, sp.Rational(1, 2)]])
    delta = _operator_matrix(2, 2, lambda f: beta*f-f*beta)
    diagonal = sp.eye(4)+sp.Rational(4, 15)*delta**2
    conjugate = -sp.Rational(4, 15)*delta**2
    source = sp.kronecker_product(sp.eye(r), beta) + sp.kronecker_product(jordan(r), sp.eye(2))
    target = sp.kronecker_product(sp.eye(s), beta) + sp.kronecker_product(jordan(s), sp.eye(2))
    sylvester = _operator_matrix(2*s, 2*r, lambda f: target*f-f*source)
    dimension = 4*r*s
    return {
        "r": r, "s": s,
        "field_relation": 2*beta**2-beta+2*sp.eye(2) == sp.zeros(2),
        "commutator_cubic": delta**3 == -sp.Rational(15, 4)*delta,
        "diagonal_idempotent": diagonal**2 == diagonal,
        "conjugate_idempotent": conjugate**2 == conjugate,
        "orthogonal_idempotents": diagonal*conjugate == sp.zeros(4),
        "diagonal_rank": diagonal.rank() == 2,
        "off_diagonal_inverse": (-sp.Rational(4, 15)*delta)*delta == conjugate,
        "kernel_dimension": dimension-sylvester.rank(),
        "kernel_match": dimension-sylvester.rank() == 2*min(r, s),
    }


def differential_matrix(length):
    positive_integer(length)
    return sp.Matrix([[0, 0], [u**length, 0]])


def dg_differential(matrix, degree, source, target):
    return (differential_matrix(target)*matrix -
            (-1 if degree % 2 else 1)*matrix*differential_matrix(source)).applyfunc(sp.expand)


def dg_certificate(r, s, t):
    positive_integer(r)
    positive_integer(s)
    positive_integer(t)
    representatives = {
        -1: sp.Matrix([[0, 1+u], [0, 0]]),
        0: sp.diag(1+u**2, 2-u),
        1: sp.Matrix([[0, 0], [1-u+u**3, 0]]),
    }
    differential_square = all(
        dg_differential(dg_differential(f, degree, r, s), degree+1, r, s) == sp.zeros(2)
        for degree, f in representatives.items())
    leibniz = True
    for degree_f, f in representatives.items():
        for degree_g, g in representatives.items():
            left = dg_differential(g*f, degree_f+degree_g, r, t)
            right = dg_differential(g, degree_g, s, t)*f + (-1 if degree_g % 2 else 1)*g*dg_differential(f, degree_f, r, s)
            leibniz &= (left-right).applyfunc(sp.expand) == sp.zeros(2)
    epsilon = sp.Matrix([[0, 0], [1, 0]])
    return {
        "r": r, "s": s, "t": t,
        "differential_square_zero": differential_square,
        "composition_leibniz": leibniz,
        "degree_one_square_zero": epsilon**2 == sp.zeros(2),
        "r_one_exterior_cycle": dg_differential(epsilon, 1, 1, 1) == sp.zeros(2),
        "ext_ideal_gcd": sp.gcd(u**r, u**s) == u**min(r, s),
    }


def receipt():
    lattice = [lattice_certificate(r, n) for r in range(1, 5) for n in range(5)]
    branches = [branch_certificate(r, n) for r in range(1, 7) for n in range(1, 9)]
    maps = [separability_certificate(r, s) for r in range(1, 4) for s in range(1, 4)]
    dg = [dg_certificate(r, s, t) for r, s, t in [(1, 1, 1), (1, 2, 3), (3, 2, 1), (3, 3, 3)]]
    families = lattice+branches+maps+dg
    checks = [value for case in families for value in case.values() if type(value) is bool]
    return {
        "schema": "theory279-solid-finite-companion/v1",
        "automatic_promotions": 0,
        "lattices": lattice, "branches": branches,
        "separability": maps, "dg_composition": dg,
        "boolean_checks": len(checks), "all_pass": all(checks),
        "native_category_evaluated": False,
        "infinite_claims_proved_by_finite_checks": False,
        "Lean_verified": False,
        "mathematical_family_count": 1,
        "scalar_dg_example_is_full_native_endomorphism_algebra": False,
    }


if __name__ == "__main__":
    print(json.dumps(receipt(), sort_keys=True, indent=2))
