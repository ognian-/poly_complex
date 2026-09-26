"""Exact finite companions to theory277-solid.md, not a native evaluator.

All coefficients are exact, all sample bounds explicit. Whole receipts form
one mathematical family, not independent all-index or category proofs.
"""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
import json
from math import comb, gcd

from theory276_solid import (
    add, bezout, exact_int, multiply, parameters, poly, power, prime, scale,
    substitute,
)


def multiplicity(r):
    exact_int(r)
    if r < 1:
        raise ValueError("Multiplicity must be positive")


def qpoly(p):
    for value in p:
        if type(value) not in (int, Fraction):
            raise TypeError("Only exact rational polynomial coefficients are allowed")
    result = [Fraction(x) for x in p]
    while result and result[-1] == 0:
        result.pop()
    return tuple(result)


def qadd(p, q):
    p, q = qpoly(p), qpoly(q)
    return qpoly(tuple((p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
                       for i in range(max(len(p), len(q)))))


def qscale(p, x):
    qpoly((x,))
    return qpoly(tuple(x * c for c in qpoly(p)))


def qmul(p, q):
    p, q = qpoly(p), qpoly(q)
    if not p or not q:
        return ()
    result = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            result[i + j] += x * y
    return qpoly(tuple(result))


def qdivide(numerator, denominator):
    numerator, denominator = qpoly(numerator), qpoly(denominator)
    if not denominator:
        raise ValueError("Polynomial divisor must be nonzero")
    quotient = [Fraction(0)] * max(0, len(numerator) - len(denominator) + 1)
    remainder = numerator
    while remainder and len(remainder) >= len(denominator):
        degree = len(remainder) - len(denominator)
        c = remainder[-1] / denominator[-1]
        quotient[degree] += c
        remainder = qadd(remainder, (Fraction(0),) * degree + qscale(denominator, -c))
    return qpoly(tuple(quotient)), remainder


def integral_divide(numerator, denominator):
    poly(numerator)
    poly(denominator)
    quotient, remainder = qdivide(numerator, denominator)
    if remainder or any(x.denominator != 1 for x in quotient):
        raise ValueError("Required divisibility does not hold in Z[z]")
    return tuple(int(x) for x in quotient)


def inverse_denominator(a, b, r):
    """Return integral v with 1-bv = alpha^r (a-bz)^r."""
    parameters(a, b)
    multiplicity(r)
    alpha, beta = bezout(a, b)
    total = ()
    for k in range(r):
        total = add(total, scale(power((a, -b), k), alpha ** k))
    return multiply((beta, alpha), total)


def jet_to_polynomial(a, b, r, vector):
    parameters(a, b)
    multiplicity(r)
    if len(vector) != r:
        raise ValueError("Need exactly r coefficient polynomials")
    v = inverse_denominator(a, b, r)
    answer = ()
    for j, g in enumerate(vector):
        answer = add(answer, multiply(power((a, -b), j), substitute(poly(g), v)))
    return answer


def polynomial_to_jet(a, b, r, f):
    parameters(a, b)
    multiplicity(r)
    f = poly(f)
    return tuple(poly(tuple(c * (-1) ** j * comb(n, j) * a ** (n - j)
                            if n >= j else 0 for n, c in enumerate(f)))
                 for j in range(r))


def resolution_certificate(a, b, r, sample, vector):
    """Check both chain maps and both homotopy degrees on supplied samples."""
    parameters(a, b)
    multiplicity(r)
    sample = poly(sample)
    if len(vector) != r:
        raise ValueError("Need exactly r coefficient polynomials")
    vector = tuple(poly(g) for g in vector)
    alpha, _ = bezout(a, b)
    p_r, d = power((a, -b), r), (1, -b)
    f0 = lambda x: jet_to_polynomial(a, b, r, x)
    fm = lambda x: scale(f0(x), alpha ** r)
    g0 = lambda x: polynomial_to_jet(a, b, r, x)
    gm = lambda x: tuple(integral_divide(g, d) for g in g0(multiply(p_r, x)))
    sub = lambda x, y: add(x, scale(y, -1))
    h = lambda x: integral_divide(sub(f0(g0(x)), x), p_r)
    k = lambda x: tuple(integral_divide(sub(g, original), d)
                        for g, original in zip(g0(f0(x)), x))
    kv, dv = k(vector), tuple(multiply(d, g) for g in vector)
    v = inverse_denominator(a, b, r)
    return {
        "nilpotent_inverse": sub((1,), scale(v, b)) == scale(p_r, alpha ** r),
        "forward_chain": f0(dv) == multiply(p_r, fm(vector)),
        "reverse_chain": tuple(multiply(d, g) for g in gm(sample)) == g0(multiply(p_r, sample)),
        "first_homotopy_degree_zero": multiply(p_r, h(sample)) == sub(f0(g0(sample)), sample),
        "first_homotopy_degree_minus_one": h(multiply(p_r, sample)) == sub(fm(gm(sample)), sample),
        "second_homotopy_degree_zero": tuple(multiply(d, g) for g in kv)
            == tuple(sub(g, original) for g, original in zip(g0(f0(vector)), vector)),
        "second_homotopy_degree_minus_one": k(dv)
            == tuple(sub(g, original) for g, original in zip(gm(fm(vector)), vector)),
    }


def zeros(rows, columns):
    return tuple(tuple(Fraction(0) for _ in range(columns)) for _ in range(rows))


def identity(n):
    return tuple(tuple(Fraction(i == j) for j in range(n)) for i in range(n))


def matrix_add(a, b):
    return tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def matrix_scale(a, scalar):
    return tuple(tuple(scalar * x for x in row) for row in a)


def matrix_mul(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), Fraction(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def matrix_power(a, exponent):
    answer = identity(len(a))
    for _ in range(exponent):
        answer = matrix_mul(answer, a)
    return answer


def rank(a):
    rows = [list(row) for row in a]
    pivot_row = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(pivot_row, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scalar = rows[pivot_row][column]
        rows[pivot_row] = [x / scalar for x in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row:
                scalar = rows[i][column]
                rows[i] = [x - scalar * y for x, y in zip(rows[i], rows[pivot_row])]
        pivot_row += 1
    return pivot_row


def jordan(r):
    multiplicity(r)
    return tuple(tuple(Fraction(j == i + 1) for j in range(r)) for i in range(r))


def jet_certificate(a, b, r):
    parameters(a, b)
    multiplicity(r)
    j = jordan(r)
    action = matrix_scale(matrix_add(matrix_scale(identity(r), a), matrix_scale(j, -1)), Fraction(1, b))
    p_action = matrix_add(matrix_scale(identity(r), a), matrix_scale(action, -b))
    return {
        "action_orientation": p_action == j,
        "nilpotent": matrix_power(j, r) == zeros(r, r),
        "exact_index": matrix_power(j, r - 1)[0][r - 1] == 1,
        "nonsemisimple_if_repeated": r == 1 or action != matrix_scale(identity(r), Fraction(a, b)),
    }


def sylvester(a, b, r, c, d, s):
    """Matrix of target-action f minus f source-action, row-major inputs."""
    parameters(a, b)
    parameters(c, d)
    multiplicity(r)
    multiplicity(s)
    delta = Fraction(c, d) - Fraction(a, b)
    size = r * s
    result = [list(row) for row in matrix_scale(identity(size), delta)]
    # Coordinate (i,j) of f is indexed i*r+j; this is row-major.
    for i in range(s):
        for j in range(r):
            output = i * r + j
            if j > 0:
                result[output][i * r + j - 1] += Fraction(1, b)
            if i + 1 < s:
                result[output][(i + 1) * r + j] -= Fraction(1, d)
    return tuple(tuple(row) for row in result)


def sylvester_certificate(a, b, r, c, d, s):
    operator = sylvester(a, b, r, c, d, s)
    size, delta = r * s, Fraction(c, d) - Fraction(a, b)
    nilpotent = matrix_add(operator, matrix_scale(identity(size), -delta))
    checks = {"nilpotence_bound": matrix_power(nilpotent, r + s - 1) == zeros(size, size)}
    if delta:
        inverse = zeros(size, size)
        term = identity(size)
        for _ in range(r + s - 1):
            inverse = matrix_add(inverse, matrix_scale(term, 1 / delta))
            term = matrix_mul(term, matrix_scale(nilpotent, -1 / delta))
        checks.update({"left_inverse": matrix_mul(inverse, operator) == identity(size),
                       "right_inverse": matrix_mul(operator, inverse) == identity(size)})
    else:
        checks["kernel_and_cokernel_dimension"] = size - rank(operator) == min(r, s)
    return checks


def content(coefficients):
    coefficients = poly(coefficients)
    if not coefficients:
        raise ValueError("The theorem input polynomial must be nonzero")
    return reduce(gcd, map(abs, coefficients))


def prime_recurrence(coefficients, ell, forcing, initial):
    """Finite monic recurrence shadow, allowing genuine degree drop mod ell."""
    content(coefficients)
    prime(ell)
    for value in (*forcing, *initial):
        exact_int(value)
    reduced = poly(tuple(x % ell for x in coefficients))
    if not reduced:
        if initial:
            raise ValueError("Zero-operator branch has no finite initial-state dimension")
        return {"branch": "zero_operator", "expected_W_reduction": "H/ell plus (H/ell)[1]",
                "degree": None, "finite_identity": True}
    degree = len(reduced) - 1
    if len(initial) != degree:
        raise ValueError("Initial data must match actual reduced degree")
    lead_inverse = pow(reduced[-1], -1, ell)
    values = [x % ell for x in initial]
    for n, y in enumerate(forcing):
        values.append((y - sum(reduced[j] * values[n + j] for j in range(degree))) * lead_inverse % ell)
    return {"branch": "nonzero_polynomial", "degree": degree,
            "expected_W_reduction": "0",
            "finite_identity": all(sum(reduced[j] * values[n + j] for j in range(degree + 1)) % ell
                                   == y % ell for n, y in enumerate(forcing))}


def qbezout(p, q):
    old_r, current_r = qpoly(p), qpoly(q)
    old_s, current_s, old_t, current_t = (Fraction(1),), (), (), (Fraction(1),)
    while current_r:
        quotient, remainder = qdivide(old_r, current_r)
        old_r, current_r = current_r, remainder
        old_s, current_s = current_s, qadd(old_s, qscale(qmul(quotient, current_s), -1))
        old_t, current_t = current_t, qadd(old_t, qscale(qmul(quotient, current_t), -1))
    if len(old_r) != 1:
        raise ValueError("Rational factors must be comaximal")
    return qscale(old_s, 1 / old_r[0]), qscale(old_t, 1 / old_r[0])


def crt_certificate(factors):
    if len(factors) < 2:
        raise ValueError("At least two distinct slope factors are required")
    polynomials = []
    for a, b, r in factors:
        parameters(a, b)
        multiplicity(r)
        polynomials.append(qpoly(power((a, -b), r)))
    if len({Fraction(a, b) for a, b, _ in factors}) != len(factors):
        raise ValueError("Group repeated slopes into one jet first")
    product = (Fraction(1),)
    for p in polynomials:
        product = qmul(product, p)
    projectors = []
    for p in polynomials:
        other, remainder = qdivide(product, p)
        assert not remainder
        inverse, _ = qbezout(other, p)
        projectors.append(qdivide(qmul(inverse, other), product)[1])
    mod = lambda p: qdivide(p, product)[1]
    total = ()
    for e in projectors:
        total = qadd(total, e)
    return {
        "partition_of_one": mod(qadd(total, (-1,))) == (),
        "idempotents": all(mod(qadd(qmul(e, e), qscale(e, -1))) == () for e in projectors),
        "orthogonality": all(mod(qmul(e, f)) == () for i, e in enumerate(projectors)
                             for j, f in enumerate(projectors) if i != j),
        "component_recovery": all(qdivide(e, p)[1] == ((Fraction(1),) if i == j else ())
                                  for i, e in enumerate(projectors) for j, p in enumerate(polynomials)),
    }


def receipt():
    count = 0
    examples = ((1, 2), (3, 2), (-1, 3), (5, 6), (-5, 18))
    for a, b in examples:
        for r in range(1, 5):
            vector = tuple((j + 1, -2, 1) for j in range(r))
            for sample in ((), (1,), (0, 1), (3, -2, 0, 1)):
                check = resolution_certificate(a, b, r, sample, vector)
                assert all(check.values()), check
                count += len(check)
            check = jet_certificate(a, b, r)
            assert all(check.values()), check
            count += len(check)
    for r in range(1, 5):
        for s in range(1, 5):
            for target in ((1, 2), (4, 3)):
                check = sylvester_certificate(1, 2, r, *target, s)
                assert all(check.values()), check
                count += len(check)
    for factors in (((1, 2, 2), (4, 3, 3)), ((1, 2, 3), (3, 2, 2), (-1, 3, 1))):
        check = crt_certificate(factors)
        assert all(check.values()), check
        count += len(check)
    for p in ((1,), (-1,), (1, -4, 4), (4, -11, 6), (2, -4), (3, 2, 6), (0, 0, 1)):
        for ell in (2, 3, 5, 7):
            degree = len(poly(tuple(x % ell for x in p))) - 1
            initial = tuple(range(max(0, degree)))
            check = prime_recurrence(p, ell, (4, -7, 0, 12, 3), initial)
            assert check["finite_identity"], check
            count += 1
    return {"schema": "Theory277SolidFiniteJets-v1", "identities_checked": count,
            "resolution_samples": len(examples) * 4 * 4, "jet_samples": len(examples) * 4,
            "Sylvester_samples": 32, "CRT_samples": 2, "prime_reduction_samples": 28,
            "authority": "exact finite arithmetic companions only", "automatic_promotions": 0,
            "native_solid_category_evaluator": False, "formal_series_solver": False,
            "finite_checks_prove_infinite_claims": False, "Lean_verified": False,
            "mathematical_family_count": 1, "all_index_proof": "theory277-solid.md"}


if __name__ == "__main__":
    print(json.dumps(receipt(), sort_keys=True, indent=2))
