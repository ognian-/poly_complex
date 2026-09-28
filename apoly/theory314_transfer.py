"""Independent rational path/cone transfer and audited Bernoulli indexing.

This is the scalar interval shadow of the source's DB path contraction,
not an MHS structure on Theory313's noncommutative native algebra.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial
import json


def parity(n):
    return -1 if n % 2 else 1


def trim(poly):
    p = list(poly)
    if any(type(q) not in (int, Q) for q in p):
        raise ValueError("exact rational polynomial coefficients required")
    while p and not p[-1]:
        p.pop()
    return tuple(Q(q) for q in p)


def add(a, b):
    return trim(tuple((a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0)
                      for i in range(max(len(a), len(b)))))


def scaled(q, p):
    if type(q) not in (int, Q):
        raise ValueError("exact rational scale required")
    return trim(tuple(q*x for x in p))


def mul(a, b):
    if not a or not b:
        return ()
    out = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def primitive(p):
    return trim((Q(0),)+tuple(q/Q(j+1) for j, q in enumerate(p)))


def integral(p):
    return sum((q/Q(j+1) for j, q in enumerate(p)), Q(0))


def eta_poly(p):
    """Source eta on p(t)dt: t integral_0^1 p - integral_0^t p."""
    return add((0, integral(p)), scaled(-1, primitive(p)))


@dataclass(frozen=True)
class Form:
    degree: int
    coefficients: tuple

    def __post_init__(self):
        if type(self.degree) is not int or type(self.coefficients) is not tuple:
            raise ValueError("literal form grading/polynomial")
        object.__setattr__(self, "coefficients", trim(self.coefficients))
        if self.coefficients and self.degree not in (0, 1):
            raise ValueError("interval forms only have degree zero or one")

    def plus(self, other):
        if self.degree != other.degree:
            raise ValueError("form addition degree")
        return Form(self.degree, add(self.coefficients, other.coefficients))

    def times(self, other):
        return Form(self.degree+other.degree,
                    mul(self.coefficients, other.coefficients) if self.degree+other.degree <= 1 else ())

    def scale(self, q):
        return Form(self.degree, scaled(q, self.coefficients))

    def d(self):
        return Form(self.degree+1, trim(tuple(j*q for j, q in enumerate(self.coefficients) if j))
                    if self.degree == 0 else ())

    def eta(self):
        return Form(self.degree-1, eta_poly(self.coefficients) if self.degree == 1 else ())


DEGREES = (0, 0, 1)
SHIFTED = (-1, -1, 0)
LIFTS = (Form(0, (1, -1)), Form(0, (0, 1)), Form(1, (1,)))


def project(form):
    if form.degree == 0:
        return (form.coefficients[0] if form.coefficients else Q(0), sum(form.coefficients), Q(0))
    if form.degree == 1:
        return (Q(0), Q(0), integral(form.coefficients))
    return (Q(0),)*3


def lift_vector(vector, degree):
    out = Form(degree, ())
    for j, q in enumerate(vector):
        if q:
            if DEGREES[j] != degree:
                raise ValueError("inhomogeneous cone cochain")
            out = out.plus(LIFTS[j].scale(q))
    return out


@lru_cache(None)
def shifted_lift(word):
    if len(word) == 1:
        return LIFTS[word[0]]
    # h=-eta is the unshifted homotopy with dh+hd=1-ip.
    return shifted_vertex(word).eta().scale(-1)


@lru_cache(None)
def shifted_vertex(word):
    degree = sum(DEGREES[x] for x in word)-len(word)+2
    out = Form(degree, ())
    for j in range(1, len(word)):
        left, right = shifted_lift(word[:j]), shifted_lift(word[j:])
        out = out.plus(left.times(right).scale(parity(left.degree)))
    return out


def b(word):
    if type(word) is not tuple or not 1 <= len(word) <= 5 or any(type(x) is not int or not 0 <= x < 3 for x in word):
        raise ValueError("literal interval basis word, arity one through five")
    return _basis_b(word)


@lru_cache(None)
def _basis_b(word):
    if len(word) == 1:
        return project(LIFTS[word[0]].d().scale(-1))
    return project(shifted_vertex(word))


@lru_cache(None)
def source_lift(word):
    if len(word) == 1:
        return LIFTS[word[0]]
    return source_vertex(word).eta()


@lru_cache(None)
def source_vertex(word):
    """Literal Markl-style p-kernel recursion with all tensor signs.

    eta p_r has map degree 1-r; the right tensor factor crosses the
    ordinary degrees of all inputs in the left block.
    """
    degree = sum(DEGREES[x] for x in word)-len(word)+2
    out = Form(degree, ())
    for j in range(1, len(word)):
        right_arity = len(word)-j
        sign = parity(j+1+(1-right_arity)*sum(DEGREES[x] for x in word[:j]))
        out = out.plus(source_lift(word[:j]).times(source_lift(word[j:])).scale(sign))
    return out


def sign_conversion(word):
    n = len(word)
    return parity(n+sum((n-1-j)*DEGREES[x] for j, x in enumerate(word)))


def epsilon(word, m):
    """Source epsilon_(k,m), using one-based m and its printed recurrence."""
    k = len(word)
    if k < m:
        return 0
    if k == m:
        return sum((s+1)*DEGREES[word[k-s-1]] for s in range(2, k))
    return epsilon(word[:-1], m)+sum(DEGREES[x] for x in word[:-1])


def source_e(word):
    total = 0
    for j, x in enumerate(word):
        if x == 2 or any(y != 2 for i, y in enumerate(word) if i != j):
            continue
        delta = 1 if x == 0 else -1
        total += (-1)**epsilon(word, j+1)*comb(len(word)-1, j)*delta
    return Q(total)


@lru_cache(None)
def bernoulli(n):
    if type(n) is not int or n < 0:
        raise ValueError("nonnegative Bernoulli index")
    if n == 0:
        return Q(1)
    return -sum((Q(comb(n+1, k))*bernoulli(k) for k in range(n)), Q(0))/Q(n+1)


@lru_cache(None)
def source_b_poly(k):
    if type(k) is not int or k < 2:
        raise ValueError("source b-polynomial index at least two")
    if k == 2:
        return (Q(0), Q(-1, 2), Q(1, 2))
    return eta_poly(source_b_poly(k-1))


def bernoulli_b_poly(k):
    out = [Q(0)]*(k+1)
    for s in range(k):
        out[k-s] = Q((-1)**k, factorial(k))*comb(k, s)*bernoulli(s)
    return trim(out)


def coderivation_residual(word):
    out = [Q(0)]*3
    for arity in range(1, len(word)+1):
        for j in range(len(word)-arity+1):
            sign = parity(sum(SHIFTED[x] for x in word[:j]))
            for mid, coefficient in enumerate(b(word[j:j+arity])):
                if coefficient:
                    value = b(word[:j]+(mid,)+word[j+arity:])
                    for dest, q in enumerate(value):
                        out[dest] += sign*coefficient*q
    return tuple(out)


def shuffle_residual(word, p):
    out = [Q(0)]*3
    for slots in combinations(range(len(word)), p):
        first, second, order = iter(range(p)), iter(range(p, len(word))), []
        for j in range(len(word)):
            order.append(next(first) if j in slots else next(second))
        sign = (-1)**sum(SHIFTED[word[order[i]]]*SHIFTED[word[order[j]]]
                         for i in range(len(word)) for j in range(i+1, len(word)) if order[i] > order[j])
        for dest, q in enumerate(b(tuple(word[j] for j in order))):
            out[dest] += sign*q
    return tuple(out)


def receipt():
    zero = (Q(0),)*3
    contraction_checks = 0
    for degree in (0, 1):
        for power in range(9):
            f = Form(degree, (Q(0),)*power+(Q(1),))
            lhs = f.d().eta().plus(f.eta().d())
            rhs = lift_vector(project(f), degree).plus(f.scale(-1))
            assert lhs == rhs
            assert not f.eta().eta().coefficients
            assert project(f.eta()) == zero
            contraction_checks += 1
    checks, shuffles, source_checks, conversion_checks = 0, 0, 0, 0
    for n in range(1, 6):
        for word in product(range(3), repeat=n):
            assert coderivation_residual(word) == zero, word
            checks += 1
            if n >= 2:
                for p in range(1, n):
                    assert shuffle_residual(word, p) == zero, (word, p)
                    shuffles += 1
                converted = tuple(sign_conversion(word)*q for q in project(source_vertex(word)))
                assert converted == b(word), (word, converted, b(word))
                conversion_checks += 1
            if n >= 3:
                value = project(source_vertex(word))
                expected = (Q(0), Q(0), integral(source_b_poly(n-1))*source_e(word))
                assert value == expected, (word, value, expected)
                source_checks += 1
    for k in range(2, 10):
        assert source_b_poly(k) == bernoulli_b_poly(k)
        assert integral(source_b_poly(k)) == Q((-1)**(k+1), factorial(k))*bernoulli(k)
    return {
        "schema": "Theory314DBPathConeTransfer-v1", "automatic_promotions": 0,
        "receiver": "rational scalar interval path/cone; not the noncommutative14D S,T",
        "source": {"path": "../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex",
                   "sha256": "a368975a6001ae521380c9bb2813280d2116621dfe54e86220a1f04a6ec3103c",
                   "anchors": ["639-654 explicit contraction", "663 printed transferred coefficient",
                               "678-703 p-kernel recursion", "729-740 recurrence and printed integral"]},
        "independent_contraction_checks": contraction_checks,
        "corrected_recurrence": "b2=(t^2-t)/2; bk=t integral(b(k-1))-integral_0^t b(k-1)",
        "corrected_integral": "integral_0^1 bk = (-1)^(k+1) B_k^-/k!",
        "corrected_source_operation_coefficient": "integral b(k-1)=(-1)^k B_(k-1)^-/(k-1)! for k>=3",
        "source_indexing_counterexample": {"integral_b2": "-1/12", "printed_line740_at_k2": "0",
                                            "printed_m3_scalar_factor": "-1/180", "correct_scalar_factor": "-1/12"},
        "Bernoulli_polynomial_checks": list(range(2, 10)),
        "full_interval_coderivation_checks_arities1to5": checks,
        "full_shifted_shuffle_checks_arities2to5": shuffles,
        "source_operation_reconstruction_checks_arities3to5": source_checks,
        "explicit_source_to_native_sign_conversion_checks": conversion_checks,
        "sign_conversion": "b_n=(-1)^(n+sum_j(n-j)|x_j|)m_n_source, n>=2; b1=-d",
        "native_interval_values": {"b3_e0_u_u": str(b((0, 2, 2))[2]),
                                    "b4_e0_u_u_u": str(b((0, 2, 2, 2))[2]),
                                    "b5_e0_u_u_u_u": str(b((0, 2, 2, 2, 2))[2])},
        "nonclaims": ["not a filtered MHS splitting", "not a DB-to-relative-cyclic comparison",
                      "not a full source erratum", "not integral transfer", "no geometric cycle producer"],
        "authority": "independent scalar contraction/recurrence proof and complete finite-basis identities through arity5",
    }


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
