"""Exact finite controls for Theory272; not a native solid-category evaluator."""

from fractions import Fraction
from math import comb, isqrt


def require_prime(p):
    if type(p) is not int or p < 2 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        raise ValueError("a positive rational prime is required")


def require_nonnegative(n):
    if type(n) is not int or n < 0:
        raise ValueError("a nonnegative integer is required")


def multiply(a, b, precision):
    require_nonnegative(precision)
    out = [Fraction(0)] * precision
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < precision:
                out[i + j] += Fraction(x) * Fraction(y)
    return tuple(out)


def polynomial_power(a, exponent, precision):
    require_nonnegative(exponent)
    require_nonnegative(precision)
    out = (Fraction(1),) + (Fraction(0),) * max(0, precision - 1) if precision else ()
    for _ in range(exponent):
        out = multiply(out, a, precision)
    return out


def t_shift(a):
    return (Fraction(0),) + tuple(a[:-1]) if a else ()


def prime_valuation(n, p):
    require_prime(p)
    if type(n) is not int or n == 0:
        raise ValueError("valuation needs a nonzero integer")
    n = abs(n)
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def koszul_square(n, precision):
    """Check t^n times the first bond t equals the second bond 1 times t^(n+1)."""
    require_nonnegative(n)
    require_nonnegative(precision)
    lhs = multiply((0,) * n + (1,), (0, 1), precision)
    rhs = tuple(Fraction(i == n + 1) for i in range(precision))
    return lhs == rhs


def truncated_roos_solution(p, stage, precision):
    """Solve x_n - t x_(n+1) = p^(-n) only modulo t^precision."""
    require_prime(p)
    require_nonnegative(stage)
    require_nonnegative(precision)
    return tuple(Fraction(1, p ** (stage + j)) for j in range(precision))


def check_truncated_roos(p, stage, precision):
    x = truncated_roos_solution(p, stage, precision)
    nxt = t_shift(truncated_roos_solution(p, stage + 1, precision))
    actual = tuple(a - b for a, b in zip(x, nxt))
    target = tuple(Fraction(1, p**stage) if j == 0 else Fraction(0) for j in range(precision))
    return actual == target


def linear_growth_hostile(p, exponent):
    """Exact coordinate excluding sum p^-k t^(2k) from A[(p-t)^-1]."""
    require_prime(p)
    require_nonnegative(exponent)
    numerator = sum(comb(exponent, 2 * ell) * p ** (exponent - ell)
                    for ell in range(exponent // 2 + 1))
    valuation = prime_valuation(numerator, p)
    k = max((exponent + 1) // 2, valuation + 1)
    precision = 2 * k + 1
    f = tuple(Fraction(1, p ** (j // 2)) if j % 2 == 0 else Fraction(0)
              for j in range(precision))
    q_power = polynomial_power((p, -1), exponent, precision)
    actual = multiply(q_power, f, precision)[2 * k]
    predicted = Fraction(numerator, p**k)
    return {
        "prime": p,
        "proposed_denominator_power": exponent,
        "witness_degree": 2 * k,
        "positive_numerator": numerator,
        "numerator_p_valuation": valuation,
        "actual_coefficient": str(actual),
        "predicted_coefficient": str(predicted),
        "formula_exact": actual == predicted,
        "nonintegral": actual.denominator != 1,
        "infinite_nonmembership_authority": "Theory272 Section 6 all-exponent proof",
    }


def superlinear_witness(constant_valuation):
    require_nonnegative(constant_valuation)
    j = constant_valuation + 1
    return {
        "constant_p_valuation": constant_valuation,
        "degree": j,
        "section_denominator_exponent": j * j,
        "finite_polynomial_denominator_bound": constant_valuation * (1 + j),
        "strict_gap": j * j - constant_valuation * (1 + j),
    }


def finite_nilpotent_roos_inverse(values, t_action):
    """Verify geometric Roos inverse in a finite t-nilpotent coefficient ring.

    t_action is an actual supplied square matrix. This bounded routine does not
    infer infinite nilpotence, completeness, or a solid presentation from data.
    """
    rank = len(t_action)
    if any(len(row) != rank for row in t_action):
        raise ValueError("square coefficient action required")
    if any(len(v) != rank for v in values):
        raise ValueError("coefficient dimensions disagree")

    def action(v):
        return tuple(sum(a * b for a, b in zip(row, v)) for row in t_action)

    for coordinate in range(rank):
        vector = tuple(int(i == coordinate) for i in range(rank))
        for _ in range(rank):
            vector = action(vector)
        if any(vector):
            raise ValueError("the supplied action is not nilpotent within its rank")

    def shift(vs):
        return tuple(action(vs[i + 1]) if i + 1 < len(vs) else (0,) * rank
                     for i in range(len(vs)))

    y = tuple(tuple(v) for v in values)
    answer = y
    term = y
    for _ in range(1, rank):
        term = shift(term)
        answer = tuple(tuple(a + b for a, b in zip(v, w)) for v, w in zip(answer, term))
    shifted = shift(answer)
    return tuple(tuple(a - b for a, b in zip(v, w)) for v, w in zip(answer, shifted)) == y


def receipt():
    return {
        "schema": "Theory272SolidFiniteShadows-v1",
        "automatic_promotions": 0,
        "native_solid_category_evaluator": False,
        "finite_checks_prove_infinite_claims": False,
        "koszul_bonds": "(t,1), not (1,1)",
        "koszul_squares": all(koszul_square(n, precision)
                              for n in range(9) for precision in range(13)),
        "finite_precision_roos_controls": [
            {"p": p, "stage": n, "precision": a, "equation_holds": check_truncated_roos(p, n, a)}
            for p, n, a in [(2, 0, 1), (2, 4, 7), (3, 2, 9), (5, 0, 12)]
        ],
        "linear_growth_insufficient": [linear_growth_hostile(p, e)
                                       for p, e in [(2, 0), (2, 5), (3, 8), (5, 13)]],
        "arbitrary_polynomial_denominator_witnesses": [superlinear_witness(a) for a in [0, 1, 2, 9]],
        "outer_defect_search": "not run; inherited all-object theorem fixes O=0",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), indent=2, sort_keys=True))
